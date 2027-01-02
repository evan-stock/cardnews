"""인스타그램 API(Instagram 로그인 방식)로 캐러셀 게시."""
import time

import requests

from .common import CFG, env


_ACCT = None  # None = 오늘의쓸모(기본), "furball" = 오늘의 털뭉치 → IG_ACCESS_TOKEN_FURBALL / IG_USER_ID_FURBALL


def use(account=None):
    """이후 호출을 어느 인스타 계정으로 할지 정한다."""
    global _ACCT
    _ACCT = account


def _sfx():
    return f"_{_ACCT.upper()}" if _ACCT else ""


def configured(account):
    import os
    sfx = f"_{account.upper()}" if account else ""
    return bool(os.environ.get("IG_ACCESS_TOKEN" + sfx) and os.environ.get("IG_USER_ID" + sfx))


def _base():
    return f"{CFG['instagram']['api_host']}/{CFG['instagram']['api_version']}"


def _req(method, path, **params):
    r = requests.request(method, f"{_base()}/{path}", timeout=120,
                         headers={"Authorization": f"Bearer {env('IG_ACCESS_TOKEN' + _sfx())}"},
                         **({"json": params} if method == "POST" else {"params": params}))
    j = r.json()
    if r.status_code != 200 or "error" in j:
        raise RuntimeError(f"인스타 API 오류 {r.status_code} ({method} {path.split('/')[-1]} {str(params.get('image_url') or params.get('creation_id') or params.get('media_type') or '')[-40:]}): {j}")
    return j


def _wait_ready(cid, tries=10):
    for _ in range(tries):
        j = _req("GET", cid, fields="status_code,status")
        st = j.get("status_code")
        if st == "FINISHED":
            return
        if st in ("ERROR", "EXPIRED"):  # 2026-11-25: 원인 파악용으로 status(오류 설명)도 남긴다
            raise RuntimeError(f"컨테이너 {cid} 상태 {st}: {j.get('status', '')}")
        time.sleep(30)
    raise RuntimeError(f"컨테이너 {cid} 준비 시간 초과")


def _already_published(cid, caption=None):
    """컨테이너가 실제로는 이미 게시됐는지 확인. 게시됐으면 미디어 id, 아니면 None.
    (2026.10.19 사고: 첫 media_publish 가 오류로 응답했지만 실제로는 게시돼 있었고,
     재시도가 같은 캐러셀을 한 번 더 올림 → 재시도 전에 반드시 이 확인을 거친다)"""
    ig = env("IG_USER_ID" + _sfx())
    try:
        st = _req("GET", cid, fields="status_code").get("status_code")
    except Exception:
        st = None
    try:
        recent = _req("GET", f"{ig}/media", fields="id,caption,timestamp", limit=10).get("data", [])
    except Exception as e:
        print("최근 게시물 확인 실패:", e)
        recent = []
    head = (caption or "")[:80]
    if head:
        for m in recent:
            if (m.get("caption") or "")[:80] == head:
                return m["id"]
    if st == "PUBLISHED":
        # 캡션 비교가 안 되는 경우(스토리 등): 가장 최근 게시물을 그 결과로 본다
        return recent[0]["id"] if recent else "published"
    return None


def _publish(cid, tries=6, caption=None):
    """media_publish. '아직 준비 안 됨'(2207027) 오류는 잠시 뒤 다시 시도.
    오류·시간 초과가 나도 실제로는 게시됐을 수 있으므로, 다시 보내기 전에 이미 게시됐는지 확인한다."""
    ig = env("IG_USER_ID" + _sfx())
    for k in range(tries):
        try:
            return _req("POST", f"{ig}/media_publish", creation_id=cid)["id"]
        except Exception as e:
            time.sleep(15)
            done = _already_published(cid, caption)
            if done:
                print(f"게시 응답은 오류였지만 이미 게시돼 있어 다시 보내지 않음: {done} ({str(e)[:200]})")
                return done
            if "2207027" not in str(e) or k == tries - 1:
                raise
            time.sleep(5)


MAX_CAROUSEL = 20  # 2027-01-02 시험: 20장 컨테이너는 받아지고 21장은 거부(낱장 컨테이너를 다른 캐러셀에 다시 쓰면 ERROR라 매번 새로 만든다). 전에는 [:10]이라 11장째부터 말없이 잘렸다


def publish_carousel(image_urls, caption):
    if len(image_urls) > MAX_CAROUSEL:  # 말없이 자르지 않고 게시 전에 멈춘다
        raise RuntimeError(f"캐러셀은 {MAX_CAROUSEL}장까지인데 {len(image_urls)}장이라 게시하지 않음")
    ig = env("IG_USER_ID" + _sfx())
    if len(image_urls) == 1 and not image_urls[0].lower().endswith(".mp4"):  # 사진 한 장 게시물(캐러셀은 2장 이상만 가능)
        one = _req("POST", f"{ig}/media", image_url=image_urls[0], caption=caption[:2200])["id"]
        _wait_ready(one)
        time.sleep(5)
        mid = _publish(one, caption=caption)
        link = ""
        try:
            link = _req("GET", mid, fields="permalink").get("permalink", "")
        except Exception:
            pass
        return mid, link
    children = []
    for u in image_urls:
        if u.lower().endswith(".mp4"):
            children.append(_req("POST", f"{ig}/media", media_type="VIDEO", video_url=u, is_carousel_item=True)["id"])
        else:
            children.append(_req("POST", f"{ig}/media", image_url=u, is_carousel_item=True)["id"])
    for c in children:
        _wait_ready(c)
    car = _req("POST", f"{ig}/media", media_type="CAROUSEL", children=",".join(children), caption=caption[:2200])["id"]
    _wait_ready(car)
    time.sleep(10)
    mid = _publish(car, caption=caption)
    link = ""
    try:
        link = _req("GET", mid, fields="permalink").get("permalink", "")
    except Exception:
        pass
    return mid, link


def publish_reel(video_url, caption, share_to_feed=False, cover_url=None, trial=None):
    """9:16 mp4 를 릴스로 게시. cover_url 이 있으면 그 이미지를 커버로.
    trial: 'MANUAL'(앱에서 직접 팔로워 공개) 또는 'SS_PERFORMANCE'(반응 좋으면 자동 공개) → 체험판(파일럿) 릴스, 비팔로워에게만 먼저 노출(2026.11.15)."""
    ig = env("IG_USER_ID" + _sfx())
    extra = {"cover_url": cover_url} if cover_url else {}
    if trial:
        extra["trial_params"] = {"graduation_strategy": trial}  # POST는 json 본문이라 문자열이 아닌 객체로 보내야 함(문자열로 보냈더니 무시되고 일반 릴스로 게시, 2026.11.15)
    cid = _req("POST", f"{ig}/media", media_type="REELS", video_url=video_url,
               caption=caption[:2200], share_to_feed=share_to_feed, **extra)["id"]
    _wait_ready(cid, tries=20)
    mid = _publish(cid, caption=caption)
    link = ""
    try:
        link = _req("GET", mid, fields="permalink").get("permalink", "")
    except Exception:
        pass
    return mid, link


def publish_story(image_url):
    """이미지 스토리 게시(스티커·링크는 API로 붙일 수 없음)."""
    ig = env("IG_USER_ID" + _sfx())
    cid = _req("POST", f"{ig}/media", media_type="STORIES", image_url=image_url)["id"]
    _wait_ready(cid)
    return _publish(cid)


def refresh_token(account=None):
    """장기 토큰(60일) 갱신. 새 토큰 문자열 반환. account 가 있으면 그 계정 토큰."""
    use(account)
    r = requests.get(f"{CFG['instagram']['api_host']}/refresh_access_token", timeout=60,
                     params={"grant_type": "ig_refresh_token", "access_token": env("IG_ACCESS_TOKEN" + _sfx())})
    j = r.json()
    if "access_token" not in j:
        raise RuntimeError(f"토큰 갱신 실패: {j}")
    return j["access_token"]
