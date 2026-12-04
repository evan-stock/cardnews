"""20261204-techspeed v2: 원본 짤 문구·글씨 배치(사진 위 / 왼쪽 정렬 '○○에서 ○○까지 걸린 기간' / 큰 숫자 / 회색 연도)를
6번 흰 배경판(미색 바탕·그림자 사진 상자·검정 로고) 위에 옮긴 판. 2026.12.05 사용자: "원래 짤 글귀 및 글씨 레이아웃이 젤 나은듯".
사용: python media/20261204-techspeed/build2.py   → media/20261204-techspeed/v2/
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageOps

D = Path(__file__).resolve().parent
sys.path.insert(0, str(D.parents[1] / "scripts"))
sys.path.insert(0, str(D))
from xpost_cards import W, H, F  # noqa: E402
from video_cap_card import logo  # noqa: E402
import build as b1  # noqa: E402

C = D / "cand"
O = D / "v2"
BGC, INK, GRAY = (247, 246, 242), (22, 22, 26), (110, 112, 118)
X0, BW = 70, 940


def pics():
    p = b1.prep()
    for k in ("plow", "guten", "watt"):
        p[k] = Image.open(C / f"{k}.jpg").convert("RGB")
    return p


def box(im, pic, y, bh, cen=(0.5, 0.5)):
    p = ImageOps.fit(pic, (BW, bh), Image.LANCZOS, centering=cen)
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).rounded_rectangle((X0, y + 10, X0 + BW - 1, y + bh + 9), 18, fill=70)
    im.paste(Image.new("RGB", im.size, (120, 118, 110)), (0, 0), sh.filter(ImageFilter.GaussianBlur(18)))
    m = Image.new("L", p.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, BW - 1, bh - 1), 18, fill=255)
    im.paste(p, (X0, y), m)
    return y + bh


def rich(d, x, y, text, size):
    """'따옴표' 안은 굵게(Black), 밖은 Medium — 원본의 '**불의 발견**에서 **농업 혁명**까지' 배치."""
    bold = False
    for i, part in enumerate(text.split("'")):
        if part:
            f = F("Black" if bold else "Medium", size)
            d.text((x, y), part, font=f, fill=INK)
            x += d.textlength(part, font=f)
        bold = not bold


def block(d, y, s, num=104):
    rich(d, X0 + 4, y, s["q"], 42)
    y += 78
    d.text((X0, y), s["n"], font=F("Black", num), fill=INK)
    y += round(num * 1.2)
    d.text((X0 + 4, y), s["r"], font=F("Medium", 38), fill=GRAY)
    return y + 56


def card(s, P):
    im = Image.new("RGB", (W, H), BGC)
    blocks = s["blocks"]
    bh = s.get("bh", 640 if len(blocks) == 1 else 470)
    # 묶음 높이 재서 세로 가운데
    body = sum(78 + round(s.get("num", 104) * 1.2) + 56 for _ in blocks) + 40 * (len(blocks) - 1)
    extra = 44 * len(s.get("tail", [])) + (20 if s.get("tail") else 0) + 34 * len(s.get("notes", []))
    y = max(60, round((1270 - (bh + 60 + body + extra)) / 2))
    y = box(im, P[s["pic"]], y, bh, s.get("cen", (0.5, 0.5))) + 60
    d = ImageDraw.Draw(im)
    for i, bl in enumerate(blocks):
        y = block(d, y, bl, s.get("num", 104)) + (40 if i < len(blocks) - 1 else 0)
    if s.get("tail"):
        y += 4
        for ln in s["tail"]:
            rich(d, X0 + 4, y, ln, 36)
            y += 50
    for ln in s.get("notes", []):
        d.text((X0 + 4, y + 6), ln, font=F("Medium", 24), fill=(150, 152, 158))
        y += 34
    if y > H - 100:
        print("경고: 로고와 겹침", s["out"], y)
    logo(im, 0, H - 78, 40, center=True, dark=True)
    im.save(O / s["out"], quality=93)
    print(s["out"], y)


CARDS = [
    {"out": "02.jpg", "pic": "plow", "bh": 420, "cen": (0.35, 0.5), "num": 96, "blocks": [
        {"q": "'불의 발견'에서 '농업 혁명'까지 걸린 기간", "n": "99만 년", "r": "(100만 년 전 ~ 기원전 1만 년)"},
        {"q": "'농업 혁명'에서 '철기 시대'까지 걸린 기간", "n": "8,800년", "r": "(기원전 1만 년 ~ 기원전 1,200년)"}]},
    {"out": "03.jpg", "pic": "guten", "cen": (0.5, 0.45), "blocks": [
        {"q": "'철기 시대'에서 '인쇄술'까지 걸린 기간", "n": "2,650년", "r": "(기원전 1,200년 ~ 1450년)"}]},
    {"out": "04.jpg", "pic": "watt", "cen": (0.6, 0.5), "blocks": [
        {"q": "'인쇄술'에서 '증기기관'까지 걸린 기간", "n": "320년", "r": "(1450년 ~ 1769년)"}]},
    {"out": "05.jpg", "pic": "edison", "cen": (0.5, 0.35), "blocks": [
        {"q": "'증기기관'에서 '전기의 상용화'까지 걸린 기간", "n": "113년", "r": "(1769년 ~ 1882년)"}]},
    {"out": "06.jpg", "pic": "eniac", "blocks": [
        {"q": "그 '전기'로 '컴퓨터'를 만들기까지 걸린 기간", "n": "64년", "r": "(1882년 ~ 1946년)"}]},
    {"out": "07.jpg", "pic": "next", "cen": (0.5, 0.4), "blocks": [
        {"q": "그 '컴퓨터'로 '인터넷'에 접속하기까지 걸린 기간", "n": "45년", "r": "(1946년 ~ 1991년)"}]},
    {"out": "08.jpg", "pic": "iphone", "blocks": [
        {"q": "그 '인터넷'이 '한 손'에 들어오기까지 걸린 기간", "n": "16년", "r": "(1991년 ~ 2007년)"}]},
    {"out": "09.jpg", "pic": "chatgpt", "blocks": [
        {"q": "그로부터 '생성형 인공지능'까지 걸린 기간", "n": "15년", "r": "(2007년 ~ 2022년)"}]},
    {"out": "10.jpg", "pic": "erdos", "bh": 520, "blocks": [
        {"q": "그 '인공지능'이 '80년 수학 난제'를 깨기까지", "n": "고작 3년 반…", "r": "(2022년 ~ 2026년)"}],
     "tail": ["인류 기술 발전은 '한 계단씩'이 아니라", "복리처럼 '기하급수적으로' 빨라지고 있습니다"],
     "notes": ["1946년 에르되시 '평면 단위 거리' 추측, 오픈AI 모델이 반증(2026.5.20 발표)"]},
]


def main():
    O.mkdir(exist_ok=True)
    P = pics()
    for s in CARDS:
        card(s, P)
    # 표지: v1 반반 페이드 사진 + 원본 문구
    b1.D = O
    import os
    if os.path.exists("/opt/pw-browsers/chromium"):
        from playwright.sync_api._generated import BrowserType
        _o = BrowserType.launch
        BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
    sys.path.insert(0, str(D.parents[1]))
    from cardnews.render import render
    cov = b1.half_fade()
    cov.save(C / "cover.jpg", quality=95)
    f = render([{"t": "인류의 기술 발전이\n'기하급수적'이라는 증거", "b": "", "lay": "one", "image": str(C / "cover.jpg")}], str(O / "_r"))
    Path(f[0]).replace(O / "01.jpg")
    (O / "_r").rmdir()
    ims = [Image.open(O / f"{i:02d}.jpg").resize((540, 675)) for i in range(1, 11)]
    allim = Image.new("RGB", (540 * 5, 675 * 2))
    for k, x in enumerate(ims):
        allim.paste(x, ((k % 5) * 540, (k // 5) * 675))
    allim.save(O / "all.jpg", quality=85)


if __name__ == "__main__":
    main()
