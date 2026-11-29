"""日 배우 원정 명단 해명 캐러셀 안쪽 장(3번 검은 바탕 frame 틀)."""
import json, re, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance

D = Path(__file__).parent; R = D.parents[1]; O = D / "cand"
W, H = 1080, 1350; YE = (255, 216, 77); FG = (255, 255, 255)
F = lambda w, s: ImageFont.truetype(str(R / f"assets/fonts/Pretendard-{w}.otf"), s)


def rich_center(d, y, text, font, base):
    parts = re.split(r"('[^']*')", text); tw = sum(d.textlength(p.strip("'"), font=font) for p in parts if p)
    x = (W - tw) / 2
    for p in parts:
        if not p: continue
        hl = p.startswith("'"); p = p.strip("'")
        d.text((x, y), p, font=font, fill=YE if hl else base, anchor="ls"); x += d.textlength(p, font=font)


def rich(d, x, y, text, font, base=FG):
    for p in re.split(r"('[^']*')", text):
        if not p: continue
        hl = p.startswith("'"); p = p.strip("'")
        d.text((x, y), p, font=font, fill=YE if hl else base); x += d.textlength(p, font=font)


def logo(im):
    lg = Image.open(R / "brand/logo_typo_A.png").convert("RGBA"); lh = 40; lw = int(lg.width * lh / lg.height)
    lg = lg.resize((lw, lh), Image.LANCZOS); im.paste(lg, ((W - lw) // 2, H - 62 - lh), lg)


def frame(top, photo, bottom, sub=None):
    im = Image.new("RGB", (W, H), (10, 10, 12)); d = ImageDraw.Draw(im)
    p = photo; dy = int(640 - (590 + p.height) / 2)  # 묶음 세로 가운데
    rich_center(d, 168 + dy, top[0], F("Medium", 46), FG); rich_center(d, 236 + dy, top[1], F("Black", 54), FG)
    m = Image.new("L", p.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, p.width - 1, p.height - 1), 18, fill=255)
    im.paste(p, ((W - p.width) // 2, 300 + dy), m)
    d = ImageDraw.Draw(im); y = 300 + dy + p.height + 92
    rich_center(d, y, bottom, F("Black", 46), YE)
    if sub: rich_center(d, y + 62, sub, F("Medium", 32), (190, 190, 198))
    logo(im); return im




def cap(src):
    im = Image.open(O / src).convert("RGB")
    return im.resize((940, round(im.height * 940 / im.width)), Image.LANCZOS)


frame(("텔레그램에 올라온 홍보 글", "'네임드 내한 확정' 명단"), cap("sbs/v_list.jpg"),
      "\"곧 내한합니다\" 시간당 최대 '1000만 원'", "SBS 8뉴스(11.27) 화면").save(O / "v02.jpg", quality=93)
frame(("관광비자로 들어와 강남 호텔로", "일본 여성 22명 중 '20명'이 배우"), cap("sbs/v_hotel.jpg"),
      "베트남 총책이 원격으로 예약 관리", "SBS 8뉴스(11.27) 화면").save(O / "v03.jpg", quality=93)
frame(("보도 직후 온라인에 퍼진", "얼굴 사진 붙은 '17명 명단'"), cap("pm_j.jpg"),
      "수사당국은 신원 '비공개'", "펜앤마이크(11.29) 기사 화면").save(O / "f03.jpg", quality=93)
frame(("명단에 오른 인기 배우", "\"'사실무근', 그럴 시간 없다\""), cap("yj_j.jpg"),
      "소속사는 '법적 조치' 예고", "닛칸스포츠(11.29) 기사 화면").save(O / "f04.jpg", quality=93)
frame(("또 다른 배우도 직접 해명", "\"사실과 다른 정보 퍼지는 중\""), cap("ek_m.jpg"),
      "\"추측성 확산은 자제해 달라\"", "배우 본인 SNS(11.29)").save(O / "f05.jpg", quality=93)
frame(("한국에 있던 배우 \"돈 벌러 온 거 아냐\"", "\"'도예'하러 왔어요\""), cap("ea_m.jpg"),
      "한국 체류는 맞지만 '출장'은 아니라는 해명", "배우 본인 SNS(11.28)").save(O / "f06.jpg", quality=93)
print("ok")
