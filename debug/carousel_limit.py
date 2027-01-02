"""캐러셀 장수 한도 시험. 컨테이너만 만들고 media_publish 는 부르지 않는다(계정에 아무것도 안 보임, 24시간 뒤 만료)."""
import json
import os
import sys

sys.path.insert(0, os.getcwd())
from cardnews import instagram as ig  # noqa: E402

B = "https://raw.githubusercontent.com/evan-stock/cardnews/main/media/"
IMGS = [f"{B}20270101-simescape/0{i}.jpg" for i in range(1, 9)] + [f"{B}20270102-parkgong-b/0{i}.jpg" for i in range(1, 6)]
VID = B + "20270101-simescape/04.mp4"
uid = ig.env("IG_USER_ID")
for p in ("20261202-leesuhyunb", "20261203-chestphone", "20261120-distrust"):
    d = json.load(open(f"state/posts/{p}.json"))
    try:
        n = len(ig._req("GET", f"{d['ig_media_id']}/children", fields="id", limit=50)["data"])
    except Exception as e:
        n = e
    print("게시된 글", p, "우리 파일", len(d["files"]), "→ 인스타", n, flush=True)

kids = [ig._req("POST", f"{uid}/media", media_type="VIDEO", video_url=VID, is_carousel_item=True)["id"]]
for k in range(20):
    kids.append(ig._req("POST", f"{uid}/media", image_url=IMGS[k % len(IMGS)], is_carousel_item=True)["id"])
for c in kids:
    ig._wait_ready(c)
print("낱장 준비", len(kids), flush=True)
for n in (11, 20, 21):
    try:
        car = ig._req("POST", f"{uid}/media", media_type="CAROUSEL", children=",".join(kids[:n]), caption="test")["id"]
        ig._wait_ready(car)
        print(n, "장: 받아짐 FINISHED", flush=True)
    except Exception as e:
        print(n, "장: 거부", str(e)[-500:], flush=True)
