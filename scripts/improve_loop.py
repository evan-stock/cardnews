"""초안 → 지적 → 규칙 개선 과정을 기억 대신 도구로 돌린다 (2026-12-26).
자료: /mnt/project-files/improve/loop.json (IMPROVE_DIR로 바꿀 수 있음)

지적을 받은 즉시(게시를 기다리지 않는다):
  python scripts/improve_loop.py add <게시물 id> <항목> <분야> "<초안 → 최종>" "<사용자 말>" [--앞으로]
    같은 항목이 두 게시물째면(--앞으로면 첫 번째) '규칙 후보', 이미 규칙인데 또 나오면 '도구로 막기 후보'가 된다.
승인받은 뒤:  python scripts/improve_loop.py rule <항목> "<점검 문장>"
미리보기 전:  python scripts/improve_loop.py check media/<id>
    media/<id>/check.json: {"cover":{"top","bottom","quote","no_quote"},"items":{"<항목>":"무엇을 보고 확인했는지"}}
    릴스처럼 잰 값이 안 맞는 형식이면 "skip":{"slides":"릴스라 장이 없음"}처럼 이유를 적는다(점검표에 그대로 보인다).
    표지 인용 상자는 skip이 아니라 "no_quote"에 뺀 이유를 적는다.
    하나라도 비면 멈추고 점검표를 안 만든다. 통과하면 check.jpg(미리보기에 붙인다)를 만든다.
현황:  python scripts/improve_loop.py status"""
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

R = Path(__file__).resolve().parent.parent
DB = Path(os.environ.get("IMPROVE_DIR", "/mnt/project-files/improve")) / "loop.json"


def load():
    return json.loads(DB.read_text(encoding="utf-8")) if DB.exists() else {"rules": {}, "log": []}


def save(db):
    tmp = DB.with_suffix(".tmp")
    tmp.write_text(json.dumps(db, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(DB)


def state(db, key):
    logs = [e for e in db["log"] if e["key"] == key]
    rule = db["rules"].get(key)
    if rule:
        again = {e["id"] for e in logs if e["at"] > rule["since"]}
        return ("도구로 막기 후보" if again and not rule.get("auto") else "규칙"), len(again)
    n = len({e["id"] for e in logs})
    return ("규칙 후보" if n >= 2 or any(e.get("always") for e in logs) else "기록"), n


def auto(d, meta):
    """기계가 직접 재는 항목 → {항목: (통과, 근거)}"""
    c = meta.get("cover", {})
    top, bot = (re.sub(r"['“”\"]", "", c.get(k, "")).strip() for k in ("top", "bottom"))
    yel = [len(re.findall(r"'[^']+'", c.get(k, ""))) for k in ("top", "bottom")]
    n = len([p for p in d.glob("[0-9][0-9].*") if p.suffix in (".jpg", ".mp4")])
    lens = [len(t.replace(" ", "")) for t in (top, bot)]
    out = {
        "quote": (bool(c.get("quote") or c.get("no_quote")), c.get("quote") or "뺀 이유: " + c.get("no_quote", "없음")),
        "title_len": (all(7 <= x <= 11 for x in lens) and abs(lens[0] - lens[1]) <= 3, f"{lens[0]}자 / {lens[1]}자"),
        "yellow": (yel == [1, 1], f"윗줄 {yel[0]}개, 아랫줄 {yel[1]}개"),
        "slides": (0 < n <= 10, f"{n}장"),
    }
    texts = [top, bot]
    react = None
    for f in ("spec.json", "react.json"):
        if (d / f).exists():
            for s in json.loads((d / f).read_text(encoding="utf-8")):
                texts.append(s.get("title", ""))
                if f == "react.json":
                    react = s.get("note", "")
    bad = [t for t in texts if re.search(r"어제|오늘(?!의쓸모)", t)]
    out["time_word"] = (not bad, "없음" if not bad else " / ".join(bad))
    out["react_src"] = (bool(react and re.search(r"\(\d{4}\.\d{2}\.\d{2}\)", react)), react or "반응 장 없음")
    return out


def check(path):
    d = Path(path)
    db = load()
    f = d / "check.json"
    if not f.exists():
        sys.exit(f"멈춤: {f}가 없습니다. 점검하지 않은 초안은 미리보기로 내지 않습니다.")
    meta = json.loads(f.read_text(encoding="utf-8"))
    au, rows = auto(d, meta), []
    for key, r in db["rules"].items():
        if r.get("auto"):
            ok, why = au.get(key, (False, "재는 방법 없음"))
            skip = str(meta.get("skip", {}).get(key, "")).strip()
            if not ok and len(skip) >= 5 and key != "quote":
                ok, why = True, "해당 없음, " + skip
        else:
            why = str(meta.get("items", {}).get(key, "")).strip()
            ok = len(why) >= 5
            why = why or "확인한 근거를 안 적음"
        rows.append((ok, r["text"], why, "잰 값" if r.get("auto") else "직접 확인", key))
    sheet = d / "check.jpg"
    sheet.unlink(missing_ok=True)
    for ok, t, why, how, key in rows:
        print("✓" if ok else "✗", f"[{key}] {t} · {how}: {why}")
    fail = [r for r in rows if not r[0]]
    if fail or not rows:
        sys.exit(f"멈춤: {len(fail)}개를 고치거나 확인한 뒤 다시 돌리세요." if rows else "멈춤: 점검 항목이 비어 있습니다.")
    draw(rows, sheet, d.name)
    print(f"통과 {len(rows)}개 → {sheet}")


def draw(rows, out, name):
    from PIL import Image, ImageDraw, ImageFont
    F = lambda w, s: ImageFont.truetype(str(R / f"assets/fonts/Pretendard-{w}.otf"), s)
    im = Image.new("RGB", (1080, 130 + 78 * len(rows)), (247, 246, 242))
    d = ImageDraw.Draw(im)
    d.text((50, 36), f"미리보기 전 점검 {len(rows)}개 · {name}", font=F("Black", 36), fill=(24, 24, 28))
    for i, (_, t, why, how, _k) in enumerate(rows):
        y = 110 + 78 * i
        d.text((50, y), "• " + t, font=F("SemiBold", 28), fill=(24, 24, 28))
        s, f = f"{how}: {why}", F("Medium", 23)
        while d.textlength(s, font=f) > 960:
            s = s[:-2] + "…"
        d.text((72, y + 36), s, font=f, fill=(110, 112, 118))
    im.save(out, quality=92)


def main():
    a = [x for x in sys.argv[1:] if x != "--앞으로"]
    if not a or (a[0] == "add" and len(a) != 6) or (a[0] == "rule" and len(a) != 3) or (a[0] == "check" and len(a) != 2):
        sys.exit(__doc__)
    db = load()
    now = datetime.now(timezone(timedelta(hours=9))).isoformat(timespec="seconds")
    if a[0] == "add":
        _, pid, key, area, change, said = a
        db["log"].append({"at": now, "id": pid, "key": key, "area": area, "change": change, "said": said,
                          "always": "--앞으로" in sys.argv})
        save(db)
        print(f"{key}: {state(db, key)[0]} ({state(db, key)[1]}번)")
    elif a[0] == "rule":
        db["rules"][a[1]] = {**db["rules"].get(a[1], {}), "text": a[2], "since": now}
        save(db)
    elif a[0] == "check":
        check(a[1])
    elif a[0] == "status":
        for key in dict.fromkeys([*db["rules"], *(e["key"] for e in db["log"])]):
            s, n = state(db, key)
            print(f"{s}\t{key}\t{n}번")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
