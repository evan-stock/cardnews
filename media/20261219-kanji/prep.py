"""캡처 정리: 계정 이름·아이디·프로필 모자이크 + 자르기, 표지 바탕 만들기"""
from PIL import Image, ImageFilter
D = "media/20261219-kanji/"
def mosaic(im, b, k=24):
    r = im.crop(b); w, h = r.size
    r = r.resize((max(1, w // k), max(1, h // k)), Image.BILINEAR).resize((w, h), Image.NEAREST)
    im.paste(r, b[:2])
jobs = {
 "t1_quote": ([(0, 0, 896, 135), (40, 585, 560, 648)], (0, 140, 896, 830)),
 "t2_breaking": ([(20, 30, 1360, 125), (20, 30, 215, 225)], (0, 0, 1532, 784)),
 "t3_dadiao": ([(20, 40, 1040, 160)], (0, 0, 1072, 870)),
 "t4_jp_reply": ([(20, 40, 880, 112), (20, 40, 190, 205), (20, 460, 720, 532), (20, 460, 190, 620)], None),
 "t5_thread": ([(10, 0, 800, 50), (10, 0, 128, 105), (10, 318, 800, 365), (10, 318, 128, 435), (10, 600, 800, 648), (10, 600, 128, 720), (10, 1008, 800, 1058), (10, 1008, 128, 1125)], None),
 "t6_thread": ([(15, 20, 900, 75), (15, 20, 140, 145), (15, 390, 900, 440), (15, 390, 140, 515)], None),
 "t7_thread": ([(20, 30, 1100, 98), (20, 30, 175, 185), (20, 488, 1100, 552), (20, 488, 175, 640)], None),
}
for n, (boxes, crop) in jobs.items():
    im = Image.open(D + "src/" + n + ".png").convert("RGB")
    for b in boxes: mosaic(im, b)
    if n == "t2_breaking":
        from PIL import ImageDraw; ImageDraw.Draw(im).rectangle((1020, 735, 1085, 784), fill=(255, 255, 255))  # 마우스 커서 지움
    if crop: im = im.crop(crop)
    im.save(D + "cand/" + n + ".png")
# 표지 바탕: 가로 사진을 폭 1080에 맞춰 위부터 채우고 아래는 검정으로 페이드
src = Image.open(D + "src/kiyomizu.jpg").convert("RGB")
h = round(src.height * 1080 / src.width); ph = src.resize((1080, h), Image.LANCZOS)
cv = Image.new("RGB", (1080, 1350), (0, 0, 0)); cv.paste(ph, (0, 0))
m = Image.new("L", (1080, 1350), 255)
for y in range(h - 260, 1350):
    v = max(0, 255 - int(255 * (y - (h - 260)) / 260)); m.paste(v, (0, y, 1080, y + 1))
cv = Image.composite(cv, Image.new("RGB", cv.size, (0, 0, 0)), m)
cv.save(D + "cand/cover_bg.jpg", quality=95); print(h)
