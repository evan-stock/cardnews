"""단체사진 환아·보호자·의료진 얼굴 모자이크(공연팀만 남김). 저장소 맨 위에서 실행. 얼굴 좌표는 cand/faces.json(원본 1280 기준)."""
import json
from PIL import Image, ImageDraw, ImageFilter
D = "media/20261226-akmu/cand/"
KEEP = {27, 18, 26, 1, 4, 7, 9, 44, 82, 34}  # 이수현(27), 이찬혁(18), 공연팀
im = Image.open(D + "group_up.png").convert("RGB"); k = im.width / 1280
fs = [f for i, f in enumerate(json.load(open(D + "faces.json"))) if i not in KEEP] + json.load(open(D + "faces_extra.json"))
small = im.resize((im.width // 26, im.height // 26), Image.BOX).resize(im.size, Image.BICUBIC).filter(ImageFilter.GaussianBlur(6))
m = Image.new("L", im.size, 0); d = ImageDraw.Draw(m)
for x, y, w, h in fs:
    d.ellipse([v * k for v in (x - w * .12, y - h * .12, x + w * 1.12, y + h * 1.12)], fill=255)
im.paste(small, (0, 0), m.filter(ImageFilter.GaussianBlur(3)))
im.save(D + "group.png"); print(im.size)
