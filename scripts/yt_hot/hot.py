"""오쓸 소재용 유튜브 인기 영상 스크리닝(YouTube Data API, 읽기 전용, YT_API_KEY).
drafts/yt_hot.json {"hours":48,"exclude_cat":[...],"queries":[...]} → state/yt_hot/latest.txt·latest.json
- 한국 인기 급상승(chart=mostPopular, KR) 최대 200개
- 최근 hours 시간 안에 올라온 한국 영상 조회수순 검색(q 없이 + queries)
- 예능·오락(카테고리 24 엔터테인먼트, 23 코미디, 20 게임, 10 음악)은 뺀다(2026.11.30 사용자: "예능이랑 오락만 아니면")
- 언론사·방송사 채널은 뺀다(exclude_press, 기본 켬, 2026.12.01 사용자 "언론사 말고")
- 제목·채널에 한글이 없는 해외 영상은 뺀다(korean_only, 기본 켬)
- 시간당 조회수 순으로 정리"""
import datetime as dt, json, os, re, sys, requests
PRESS = re.compile(r"뉴스|news|NEWS|News|MBC|KBS|SBS|JTBC|YTN|연합|채널A|TV조선|MBN|한국경제TV|서울경제TV|매일경제|한경|조선일보|중앙일보|동아일보|한겨레|경향|KNN|OBS|엠뉴|머니투데이|이데일리|헤럴드|뉴시스|노컷|CBS|국민일보|세계일보|오마이|프레시안|아시아경제|파이낸셜|BBS|EBS|tbs|TBS|딴지|뉴스공장|삼프로|3PRO")
API = "https://www.googleapis.com/youtube/v3/"
KEY = os.environ.get("YT_API_KEY", "").strip()
if not KEY: print("YT_API_KEY 없음"); sys.exit(1)
cfg = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "drafts/yt_hot.json"))
HOURS = cfg.get("hours", 48); EXC = set(str(c) for c in cfg.get("exclude_cat", [24, 23, 20, 10]))
now = dt.datetime.now(dt.timezone.utc)


def get(path, **p):
    p["key"] = KEY
    j = requests.get(API + path, params=p, timeout=60).json()
    if "error" in j: raise RuntimeError(f"{path}: {j['error'].get('message')}")
    return j


# 2026.12.08: "ids":[영상ID...] 를 주면 그 영상들의 정보·인기 댓글만 state/yt_hot/ids.json 에 저장하고 끝낸다(소재 검토용, 클라우드에서 유튜브가 막힐 때)
if cfg.get("ids"):
    out = []
    j = get("videos", part="snippet,statistics,contentDetails", id=",".join(cfg["ids"]))
    for it in j.get("items", []):
        sn, stt = it["snippet"], it.get("statistics", {})
        pub = dt.datetime.fromisoformat(sn["publishedAt"].replace("Z", "+00:00"))
        h = max((now - pub).total_seconds() / 3600, 0.1)
        v = {"id": it["id"], "title": sn["title"], "channel": sn["channelTitle"], "published": sn["publishedAt"],
             "hours": round(h, 1), "views": int(stt.get("viewCount", 0)), "views_per_hour": int(int(stt.get("viewCount", 0)) / h),
             "likes": stt.get("likeCount"), "comments": stt.get("commentCount"), "duration": it["contentDetails"]["duration"],
             "description": sn.get("description", ""), "tags": sn.get("tags", []), "comments_top": []}
        try:
            c = get("commentThreads", part="snippet", videoId=it["id"], order="relevance", maxResults=40, textFormat="plainText")
            v["comments_top"] = [{"like": x["snippet"]["topLevelComment"]["snippet"]["likeCount"], "text": x["snippet"]["topLevelComment"]["snippet"]["textDisplay"]} for x in c.get("items", [])]
        except Exception as e:
            v["comments_err"] = str(e)
        out.append(v)
    json.dump(out, open("state/yt_hot/ids.json", "w"), ensure_ascii=False, indent=1)
    print(json.dumps([{k: o[k] for k in ("id", "title", "channel", "published", "views", "views_per_hour")} for o in out], ensure_ascii=False))
    sys.exit(0)


ids, src = [], {}
tok = None
for _ in range(4):
    j = get("videos", part="id", chart="mostPopular", regionCode="KR", maxResults=50, **({"pageToken": tok} if tok else {}))
    for it in j.get("items", []): ids.append(it["id"]); src[it["id"]] = "인기급상승"
    tok = j.get("nextPageToken")
    if not tok: break
after = (now - dt.timedelta(hours=HOURS)).strftime("%Y-%m-%dT%H:%M:%SZ")
for q in [""] + cfg.get("queries", []):
    p = dict(part="id", type="video", regionCode="KR", relevanceLanguage="ko", order="viewCount", publishedAfter=after, maxResults=50)
    if q: p["q"] = q
    try: j = get("search", **p)
    except Exception as e: print("search", q, e); continue
    for it in j.get("items", []):
        v = it["id"].get("videoId")
        if v and v not in src: ids.append(v); src[v] = f"검색:{q or '전체'}"
cats = {c["id"]: c["snippet"]["title"] for c in get("videoCategories", part="snippet", regionCode="KR", hl="ko").get("items", [])}
rows = []
for i in range(0, len(ids), 50):
    for it in get("videos", part="snippet,statistics,contentDetails", id=",".join(ids[i:i+50])).get("items", []):
        sn, st = it["snippet"], it.get("statistics", {})
        cat = sn.get("categoryId", "")
        if cat in EXC: continue
        pub = dt.datetime.fromisoformat(sn["publishedAt"].replace("Z", "+00:00"))
        age = max((now - pub).total_seconds() / 3600, 0.5)
        if age > max(HOURS, 72): continue
        if cfg.get("exclude_press", True) and PRESS.search(sn["channelTitle"]): continue
        if cfg.get("korean_only", True) and not any("\uac00" <= ch <= "\ud7a3" for ch in sn["title"] + sn["channelTitle"]): continue
        v = int(st.get("viewCount", 0))
        rows.append({"id": it["id"], "title": sn["title"], "channel": sn["channelTitle"], "cat": cats.get(cat, cat),
                     "views": v, "likes": int(st.get("likeCount", 0) or 0), "comments": int(st.get("commentCount", 0) or 0),
                     "age_h": round(age, 1), "per_h": round(v / age), "dur": it["contentDetails"].get("duration", ""),
                     "src": src[it["id"]], "url": f"https://www.youtube.com/watch?v={it['id']}"})
rows.sort(key=lambda r: -r["per_h"])
os.makedirs("state/yt_hot", exist_ok=True)
json.dump({"at": now.isoformat(), "rows": rows}, open("state/yt_hot/latest.json", "w"), ensure_ascii=False, indent=1)
with open("state/yt_hot/latest.txt", "w") as f:
    for r in rows[:150]:
        f.write(f"{r['per_h']/1e4:6.1f}만/h {r['views']/1e4:7.1f}만 {r['age_h']:5.1f}h 댓{r['comments']:<5} [{r['cat']}] {r['dur']:>9} {r['url']} | {r['channel']} | {r['title']}\n")
print(len(rows), "개 저장")
