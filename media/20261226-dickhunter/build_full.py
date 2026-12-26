"""4장: '헤어졌습니다' 세 사람 화면을 4:5로 꽉 채운다(사용자 참고 게시물 방식). 저장소 맨 위에서 실행. 인자: 원본 장면, 화질 올린 장면"""
import sys
from PIL import Image, ImageDraw, ImageEnhance, ImageFont
sys.path.insert(0, "scripts")
import video_cap_card as V
W, H = 1080, 1350; Z = 1.2
f = Image.open(sys.argv[1]).convert("RGB").resize((3840, 2160), 1)
f = Image.blend(f, Image.open(sys.argv[2]).convert("RGB").resize((3840, 2160), 1), .4)
im = Image.new("RGB", (W, H), (8, 8, 10)); h = round(1080 * Z); x = 0
for sx, w in ((212, 330), (945, 420), (1378, 330)):   # 진행자 / 딕헌터 / 진행자 (원본 x, 칸 너비)
    im.paste(f.crop((sx * 2, 0, round((sx + w / Z) * 2), 2160)).resize((w, h), 1), (x, 0)); x += w
im = ImageEnhance.Brightness(im).enhance(1.06)
g = Image.new("L", (1, H))
for t in range(H): g.putpixel((0, t), max(0, min(255, int(255 * (1 - (t - 780) / 440)))))
im = Image.composite(im, Image.new("RGB", (W, H), (8, 8, 10)), g.resize((W, H)))
d = ImageDraw.Draw(im)
V.subtitle(im, "“'헤어졌습니다'”", 1230, size=88)
s = "영상: 유튜브 '퍼스트펭귄 이선민'(12.26)"; fs = V.F("SemiBold", 22)
ImageDraw.Draw(im).text((W - 30, 1320), s, font=fs, fill=(185, 185, 188), anchor="rs")
V.logo(im, 44, 40, 34)
im.save("media/20261226-dickhunter/04.jpg", quality=94)
