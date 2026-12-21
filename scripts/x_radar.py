#!/usr/bin/env python3
"""엑스 급상승 감지기 (오늘의쓸모 소재 선점용).

같은 게시물의 조회수·좋아요를 10분 간격으로 다시 재서 '지금 시간당 얼마나 늘고 있는지'를 계산하고,
올린 지 얼마 안 됐는데 빠르게 오르는 글만 텔레그램으로 알린다.

후보를 모으는 길(설정 파일 drafts/x_radar.yaml):
  1) accounts: 지켜볼 계정 목록 → 계정의 최근 글을 공개 임베드 경로로 읽는다(로그인 없음, 막히면 건너뜀)
  2) inbox:    게시물 주소 목록 → 채팅에서 찾은 글·직접 넣은 글을 바로 추적
수치는 fxtwitter 공개 경로로 읽는다(scripts/x_video.py 와 같은 곳).

사용: python3 scripts/x_radar.py [--config drafts/x_radar.yaml] [--state <폴더>] [--dry]
상태: <폴더>/track.json(추적 중인 글과 측정 기록), <폴더>/board.md(지금 순위표), <폴더>/log.txt
"""
import argparse
import datetime as dt
import json
import os
import pathlib
import re
import sys
import time
import urllib.request

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
KST = dt.timezone(dt.timedelta(hours=9))
TW_EPOCH_MS = 1288834974657  # 게시물 번호 앞자리에 올린 시각이 들어 있다

DEFAULTS = {
    "max_age_h": 12,          # 이보다 오래된 글은 '선점'이 아니므로 알리지 않는다
    "drop_age_h": 30,         # 이보다 오래되면 추적에서 뺀다
    "min_views": 200000,      # 이 조회수 아래는 알리지 않는다(2026.11.16: 3만이던 때 잡글이 올라와 올림)
    "min_likes": 1500,        # 이 좋아요 아래는 알리지 않는다
    "big_views": 2000000,     # 이 조회수를 넘으면 주제가 안 맞아도 알림(초대형)
    "views_per_h": 100000,    # 지금 시간당 조회수 증가가 이 이상이면 알림
    "likes_per_h": 2000,      # 또는 시간당 좋아요 증가가 이 이상이면 알림
    "reach_ratio": 3.0,       # 또는 조회수가 팔로워 수의 몇 배 이상(작은 계정 글이 터지는 신호), 6시간 이내 글만
    "realert_x": 3.0,         # 알린 뒤 조회수가 이 배수로 더 커지면 한 번 더 알림
    "langs": [],              # 비우면 모든 언어. 예: [ko, en, ja]
    "video_only": False,      # true 면 영상 있는 글만 알림
    "max_track": 260,         # 한 번에 재는 글 수 상한
    "per_account": 6,         # 계정마다 최근 글 몇 개까지 후보로
    "per_run": 30,            # 한 번 실행에 읽는 계정 수 상한(지난번 멈춘 자리부터 이어 읽음)
    "board_age_h": 24,        # 순위표에는 올린 지 이 시간 안의 글만(1단계 기준 24시간)
    "board_ko": 60,           # 순위표 국내 표 줄 수
    "board_foreign": 20,      # 순위표 해외 표 줄 수
}


def now_ts():
    return time.time()


def created_from_id(tid):
    return ((int(tid) >> 22) + TW_EPOCH_MS) / 1000


def http_get(url, timeout=25):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def status_id(url):
    m = re.search(r"/status(?:es)?/(\d+)", url) or re.fullmatch(r"\s*(\d{15,20})\s*", url)
    return m.group(1) if m else None


# ---------- 후보 모으기 ----------
def parse_timeline_html(html):
    """임베드 타임라인 HTML 안 __NEXT_DATA__ 에서 (게시물 번호, 작성자) 목록을 뽑는다."""
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', html, re.S)
    if not m:
        return []
    try:
        data = json.loads(m.group(1))
    except ValueError:
        return []
    entries = (((data.get("props") or {}).get("pageProps") or {}).get("timeline") or {}).get("entries") or []
    out = []
    for e in entries:
        t = (e.get("content") or {}).get("tweet") or {}
        tid = t.get("id_str") or (e.get("entry_id") or "").replace("tweet-", "")
        if tid and tid.isdigit() and "retweeted_status" not in t:
            out.append((tid, ((t.get("user") or {}).get("screen_name"))))
    return out


# 계정의 최근 글을 읽을 수 있는 공개 경로들(로그인 없음). 위에서부터 시도하고, 된 경로를 기억해 다음엔 먼저 쓴다.
# 2026.11.16 깃허브에서 확인: fx 됨 / synd 429 / 니터 계열(nitter.net·xcancel·poast 등)은 전부 막혀서 뺌.
SOURCES = {
    "fx": "https://api.fxtwitter.com/2/profile/{name}/statuses",
    "synd": "https://syndication.twitter.com/srv/timeline-profile/screen-name/{name}",
}
SOURCE_STATE = {"order": list(SOURCES), "errors": {}}


def ids_from_body(body, name):
    """RSS·JSON·HTML 어디서든 그 계정의 게시물 번호를 뽑는다."""
    got = parse_timeline_html(body)
    if got:
        return got
    ids = re.findall(r"/%s/status/(\d{15,20})" % re.escape(name), body, re.I)
    if not ids and body.lstrip().startswith("{"):
        ids = re.findall(r'"(?:id|id_str|rest_id)"\s*:\s*"(\d{17,20})"', body)
    return [(i, name) for i in dict.fromkeys(ids)]


def discover_account(name):
    last = None
    # fx 경로는 같은 계정도 요청마다 404가 섞여 나온다(2026.11.16 확인) → 한 번 더 시도
    for key in [k for k in SOURCE_STATE["order"] for _ in range(2 if k == "fx" else 1)]:
        try:
            found = ids_from_body(http_get(SOURCES[key].format(name=name), timeout=15), name)
            if found:
                SOURCE_STATE["order"].sort(key=lambda k: k != key)
                return found
            last = f"{key}: 글 없음"
        except Exception as e:  # noqa: BLE001
            last = f"{key}: {e}"
        SOURCE_STATE["errors"][key] = last
    raise RuntimeError("모든 경로 실패 — " + " / ".join(SOURCE_STATE["errors"].values())[:600])


# ---------- 수치 재기 ----------
def parse_fx(d):
    t = d.get("tweet") or {}
    if not t:
        return None
    a = t.get("author") or {}
    media = t.get("media") or {}
    return {
        "author": a.get("screen_name"), "name": a.get("name"), "followers": a.get("followers"),
        "text": (t.get("text") or "").strip(), "lang": t.get("lang"),
        "views": t.get("views") or 0, "likes": t.get("likes") or 0,
        "rts": t.get("retweets") or 0, "replies": t.get("replies") or 0,
        "video": bool(media.get("videos")), "photo": bool(media.get("photos")),
        "url": t.get("url"),
    }


def measure(tid):
    return parse_fx(json.loads(http_get(f"https://api.fxtwitter.com/status/{tid}")))


# ---------- 판단 ----------
def judge(post, cfg, now):
    """측정 기록으로 속도를 계산하고 알릴지 정한다. 돌려주는 값: (알림 종류 또는 None, 계산값 dict)"""
    snaps = post["snaps"]
    cur = snaps[-1]
    age_h = max((now - post["created"]) / 3600, 0.05)
    calc = {"age_h": age_h, "views": cur["v"], "likes": cur["l"],
            "avg_vph": cur["v"] / age_h, "avg_lph": cur["l"] / age_h, "now_vph": None, "now_lph": None}
    prev = next((s for s in reversed(snaps[:-1]) if cur["t"] - s["t"] >= 300), None)
    if prev:
        hrs = (cur["t"] - prev["t"]) / 3600
        calc["now_vph"] = max(cur["v"] - prev["v"], 0) / hrs
        calc["now_lph"] = max(cur["l"] - prev["l"], 0) / hrs
    vph = calc["now_vph"] if calc["now_vph"] is not None else calc["avg_vph"]
    lph = calc["now_lph"] if calc["now_lph"] is not None else calc["avg_lph"]
    calc["vph"], calc["lph"] = vph, lph
    fol = post.get("followers") or 0
    calc["reach"] = cur["v"] / fol if fol >= 500 else None

    calc["tags"] = topic_tags(post, cfg)
    if any(w.lower() in (post.get("text") or "").lower() for w in cfg.get("exclude") or []):
        return None, calc
    if cfg.get("channels") and not calc["tags"]:
        if cur["v"] < cfg["big_views"]:
            return None, calc
        calc["tags"] = ["초대형"]
    if cur["l"] < cfg["min_likes"]:
        return None, calc
    if cfg["langs"] and post.get("lang") not in cfg["langs"]:
        return None, calc
    if cfg["video_only"] and not post.get("video"):
        return None, calc
    if age_h > cfg["max_age_h"] or cur["v"] < cfg["min_views"]:
        return None, calc
    if post.get("alerted"):
        if not post.get("realerted") and cur["v"] >= post["alerted_views"] * cfg["realert_x"]:
            return "more", calc
        return None, calc
    if vph >= cfg["views_per_h"] or lph >= cfg["likes_per_h"]:
        return "hot", calc
    if calc["reach"] and calc["reach"] >= cfg["reach_ratio"] and age_h <= 6:
        return "reach", calc
    return None, calc


def topic_tags(post, cfg):
    """글이 어느 채널 성격에 맞는지 낱말로 가려낸다(채널 이름 목록). 낱말 맞추기라 정확하진 않다."""
    text = (post.get("text") or "").lower()
    acc = (post.get("author") or "").lower()
    out = []
    for name, rule in (cfg.get("channels") or {}).items():
        rule = rule or {}
        hit = any(str(w).lower() in text for w in rule.get("words") or [])
        hit = hit or acc in [str(a).lower().lstrip("@") for a in rule.get("accounts") or []]
        hit = hit or (post.get("video") and post.get("lang") in (rule.get("video_langs") or []))
        if hit:
            out.append(name)
    return out


def man(n):
    n = float(n)
    if n >= 1e8:
        return f"{n / 1e8:.1f}억"
    if n >= 1e4:
        return f"{n / 1e4:.1f}만" if n < 1e5 else f"{n / 1e4:.0f}만"
    return f"{n:,.0f}"


def age_str(h):
    return f"{h * 60:.0f}분 전" if h < 1 else f"{h:.1f}시간 전"


def link(tid, post):
    return f"https://x.com/{post.get('author') or 'i'}/status/{tid}"


def alert_text(kind, tid, post, c):
    head = {"hot": "🚀 엑스 급상승", "reach": "🌱 작은 계정 글이 터지는 중", "more": "📈 계속 오르는 중"}[kind]
    kinds = "영상" if post.get("video") else "사진" if post.get("photo") else "글"
    lines = [
        (f"[{'·'.join(c['tags'])}] " if c.get("tags") else "") + f"{head} · {kinds} · {age_str(c['age_h'])} 게시",
        f"@{post.get('author')} (팔로워 {man(post.get('followers') or 0)})",
        f"조회 {man(c['views'])} · 좋아요 {man(c['likes'])}",
        f"지금 속도: 시간당 조회 +{man(c['vph'])} · 좋아요 +{man(c['lph'])}"
        + ("" if c["now_vph"] is not None else " (첫 측정, 게시 후 평균)"),
    ]
    if c.get("reach"):
        lines.append(f"조회수가 팔로워의 {c['reach']:.1f}배")
    txt = re.sub(r"\s+", " ", post.get("text") or "")
    if txt:
        lines.append("")
        lines.append(txt[:220] + ("…" if len(txt) > 220 else ""))
    lines.append("")
    lines.append(link(tid, post))
    return "\n".join(lines)


def is_korean(p):
    """한국어 글인지(언어 표시가 ko 이거나 본문에 한글이 있으면)."""
    return p.get("lang") == "ko" or bool(re.search(r"[가-힣]", p.get("text") or ""))


def board(track, cfg, now):
    # 2026.12.21 사용자 지적 "이상한 게시글이나 가져오고 핫한 이슈는 안 가져옴": 해외 영상 계정(조회 수십만)이
    #   표 위쪽을 다 차지해 국내 이슈가 묻혔다 → 국내(한국어) 글 표를 맨 위에 따로 두고, 해외 글은 아래에 줄여서 둔다.
    rows = []
    for tid, p in track.items():
        if not p.get("snaps"):
            continue
        _, c = judge(dict(p, alerted=False), cfg, now)
        if c["age_h"] > cfg.get("board_age_h", 24):
            continue
        rows.append((c["vph"], tid, p, c))
    rows.sort(key=lambda r: -r[0])
    head = ["| 시간당 조회 | 조회 | 좋아요 | 게시 | 종류 | 글 |", "|---|---|---|---|---|---|"]

    def line(tid, p, c, vph):
        txt = re.sub(r"[\s|]+", " ", p.get("text") or "")[:60]
        kind = "영상" if p.get("video") else "사진" if p.get("photo") else "글"
        return (f"| +{man(vph)} | {man(c['views'])} | {man(c['likes'])} | {age_str(c['age_h'])} | {kind} | "
                f"[@{p.get('author')}]({link(tid, p)}) {txt} |")

    ko = [r for r in rows if is_korean(r[2])]
    fo = [r for r in rows if not is_korean(r[2])]
    out = [f"# 엑스 급상승 순위표 ({dt.datetime.fromtimestamp(now, KST):%m-%d %H:%M} 기준)", "",
           f"## 국내 (한국어 글, {cfg.get('board_age_h', 24)}시간 이내)", ""] + head
    out += [line(tid, p, c, vph) for vph, tid, p, c in ko[: cfg.get("board_ko", 60)]]
    out += ["", "## 해외 (참고용, 한국에서 화제 될 것만 고를 것)", ""] + head
    out += [line(tid, p, c, vph) for vph, tid, p, c in fo[: cfg.get("board_foreign", 20)]]
    return "\n".join(out) + "\n"


def load_cfg(path):
    import yaml
    raw = yaml.safe_load(pathlib.Path(path).read_text(encoding="utf-8")) or {}
    cfg = dict(DEFAULTS)
    cfg.update(raw.get("rules") or {})
    cfg["accounts"] = [str(a).lstrip("@") for a in raw.get("accounts") or []]
    cfg["inbox"] = [str(u) for u in raw.get("inbox") or []]
    cfg["alerts"] = raw.get("alerts", True)
    cfg["channels"] = raw.get("channels") or {}
    cfg["exclude"] = [str(w) for w in raw.get("exclude") or []]
    return cfg


def run(cfg, state_dir, send, now=None, discover=discover_account, meter=measure, sleep=time.sleep):
    now = now or now_ts()
    state_dir = pathlib.Path(state_dir)
    state_dir.mkdir(parents=True, exist_ok=True)
    tf = state_dir / "track.json"
    track = json.loads(tf.read_text(encoding="utf-8")) if tf.exists() else {}
    log = []

    def add(tid, src):
        if tid in track:
            return
        created = created_from_id(tid)
        if (now - created) / 3600 > cfg["drop_age_h"]:
            return
        track[tid] = {"created": created, "src": src, "snaps": []}

    for u in cfg["inbox"]:
        tid = status_id(u)
        if tid:
            add(tid, "inbox")
    sf = state_dir / "sources.json"
    if discover is discover_account and sf.exists():
        saved = [k for k in json.loads(sf.read_text()) if k in SOURCES]
        SOURCE_STATE["order"] = saved + [k for k in SOURCES if k not in saved]
    misses = 0
    # 2026.12.21: 읽기 경로가 자주 막혀(fx 404·500, synd 429) '8번 연속 실패'로 목록 앞쪽에서 멈추는 일이 3번 중 2번꼴.
    #   예전엔 매번 목록 처음부터 읽어 뒤쪽 계정(새로 넣은 국내 계정)은 한 번도 못 읽었다(@chickensaelo 글 놓침).
    #   → 지난번에 멈춘 자리(cursor.json)부터 이어 읽는다. 한 번에 최대 per_run 개, 모든 계정이 돌아가며 읽힌다.
    accs = cfg["accounts"]
    cf = state_dir / "cursor.json"
    start = (json.loads(cf.read_text()).get("i", 0) if cf.exists() else 0) % max(len(accs), 1)
    turn = (accs[start:] + accs[:start])[: cfg["per_run"]]
    tried = 0
    for acc in turn:
        if misses >= 8:
            log.append("계정 읽기 8번 연속 실패 → 이번 실행은 계정 읽기 건너뜀(다음엔 이어서)")
            break
        tried += 1
        try:
            found = discover(acc)
            for tid, _ in sorted(found, key=lambda x: -int(x[0]))[: cfg["per_account"]]:
                add(tid, f"@{acc}")
            log.append(f"계정 @{acc}: 글 {len(found)}개")
            misses = 0
        except Exception as e:  # noqa: BLE001 — 한 계정이 막혀도 나머지는 계속
            log.append(f"계정 @{acc} 읽기 실패: {e}")
            misses += 1
        sleep(1.5)
    if accs:
        cf.write_text(json.dumps({"i": (start + tried) % len(accs)}))

    for tid in [t for t, p in track.items() if (now - p["created"]) / 3600 > cfg["drop_age_h"]]:
        del track[tid]
    # 목록에서 뺀 계정의 글은 순위표에서도 지운다(직접 넣은 inbox 글은 그대로)
    keep = {f"@{a}".lower() for a in cfg["accounts"]}
    for tid in [t for t, p in track.items() if p.get("src", "inbox") != "inbox" and p["src"].lower() not in keep]:
        del track[tid]

    # 6시간 지났는데 조회 5천도 안 되는 글은 더 재지 않는다(자리 비우기)
    for tid in [t for t, p in track.items() if p.get("snaps") and (now - p["created"]) / 3600 > 6 and p["snaps"][-1]["v"] < 5000]:
        track[tid]["dead"] = True

    def prio(t):
        p = track[t]
        if not p.get("snaps"):
            return (0, -p["created"])          # 아직 한 번도 안 잰 새 글 먼저
        return (1, -judge(p, cfg, now)[1]["vph"])  # 그다음 빠르게 오르는 글 순

    sent = 0
    order = sorted((t for t in track if not track[t].get("dead")), key=prio)[: cfg["max_track"]]
    for tid in order:
        p = track[tid]
        try:
            m = meter(tid)
        except Exception as e:  # noqa: BLE001
            p["fail"] = p.get("fail", 0) + 1
            log.append(f"측정 실패 {tid}: {e}")
            if p["fail"] >= 5 and not p["snaps"]:
                del track[tid]
            continue
        if not m:
            continue
        p.update({k: m[k] for k in ("author", "name", "followers", "text", "lang", "video", "photo")})
        p["snaps"] = (p["snaps"] + [{"t": int(now), "v": m["views"], "l": m["likes"], "r": m["rts"]}])[-24:]
        kind, c = judge(p, cfg, now)
        if kind and cfg.get("alerts", True):
            try:
                send(alert_text(kind, tid, p, c))
                sent += 1
                if kind == "more":
                    p["realerted"] = True
                else:
                    p["alerted"], p["alerted_views"] = int(now), m["views"]
            except Exception as e:  # noqa: BLE001
                log.append(f"알림 보내기 실패 {tid}: {e}")
        sleep(0.6)

    if discover is discover_account:
        sf.write_text(json.dumps(SOURCE_STATE["order"]))
    tf.write_text(json.dumps(track, ensure_ascii=False, indent=0), encoding="utf-8")
    (state_dir / "board.md").write_text(board(track, cfg, now), encoding="utf-8")
    stamp = f"{dt.datetime.fromtimestamp(now, KST):%m-%d %H:%M}"
    log.insert(0, f"[{stamp}] 추적 {len(track)}개 · 알림 {sent}건")
    lf = state_dir / "log.txt"
    old = lf.read_text(encoding="utf-8").splitlines() if lf.exists() else []
    lf.write_text("\n".join((log + old)[:400]) + "\n", encoding="utf-8")
    print("\n".join(log))
    return sent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="drafts/x_radar.yaml")
    ap.add_argument("--state", default="state/x_radar")
    ap.add_argument("--dry", action="store_true", help="텔레그램으로 보내지 않고 화면에만 출력")
    a = ap.parse_args()
    cfg = load_cfg(a.config)
    if a.dry or not os.environ.get("TELEGRAM_BOT_TOKEN"):
        send = lambda t: print("--- 알림 ---\n" + t)  # noqa: E731
    else:
        sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
        from cardnews.telegram_bot import send_text
        send = send_text
    run(cfg, a.state, send)


if __name__ == "__main__":
    main()
