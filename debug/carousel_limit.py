"""캐러셀 장수 한도 시험 2차. 컨테이너만 만들고 게시는 하지 않는다(계정에 아무것도 안 보임, 24시간 뒤 만료).
1차에서 낱장 컨테이너를 여러 캐러셀에 다시 쓴 것이 20장 실패 원인일 수 있어, 묶음마다 새로 만든다."""
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.getcwd())
from cardnews import instagram as ig  # noqa: E402

B = "https://raw.githubusercontent.com/evan-stock/cardnews/main/"
IMGS = ['media/20270102-parkgong-b/01.jpg', 'media/20270102-parkgong-b/02.jpg', 'media/20270102-parkgong-b/03.jpg', 'media/20270102-parkgong-b/04.jpg', 'media/20270102-parkgong-b/05.jpg', 'media/20270102-parkgong/01.jpg', 'media/20270102-parkgong/02.jpg', 'media/20270102-parkgong/03.jpg', 'media/20270102-parkgong/04.jpg', 'media/20270102-pincode/01.jpg', 'media/20270102-pincode/02.jpg', 'media/20270102-pincode/03.jpg', 'media/20270102-pincode/04.jpg', 'media/20270102-pincode/05.jpg', 'media/20270102-pincode/06.jpg', 'media/20270102-pincode/07.jpg', 'media/20270102-pincode/08.jpg', 'media/20270102-yagumed/01.jpg', 'media/20270102-yagumed/02.jpg', 'media/20270102-yagumed/03.jpg', 'media/20270102-yagumed/04.jpg', 'media/20270102-yagumed/05.jpg', 'media/20270102-yagumed/06.jpg', 'media/20270102-yagumed/07.jpg']
uid = ig.env("IG_USER_ID")


def wait(c):
    for _ in range(40):
        j = ig._req("GET", c, fields="status_code,status")
        if j["status_code"] != "IN_PROGRESS":
            return j["status_code"], j.get("status")
        time.sleep(3)
    return "TIMEOUT", ""


def car(kids):
    try:
        return wait(ig._req("POST", f"{uid}/media", media_type="CAROUSEL", children=",".join(kids), caption="test")["id"])
    except Exception as e:
        return "거부", str(e)[-400:]


def one(n):
    kids = []
    for k in range(n):
        kids.append(ig._req("POST", f"{uid}/media", image_url=B + IMGS[k], is_carousel_item=True)["id"])
    bad = [s for s in map(wait, kids) if s[0] != "FINISHED"]
    r = f"RESULT {n}장 새 낱장: 낱장 오류 {len(bad)} → {car(kids)}"
    if n == 12:
        r += f" / 같은 낱장 다시 씀 → {car(kids)}"
    print(r, flush=True)


with ThreadPoolExecutor(4) as ex:
    list(ex.map(one, (12, 15, 20, 21)))
