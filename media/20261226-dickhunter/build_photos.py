"""전 여친 사진: 얼굴 전체를 알아볼 수 없게 흐림(눈가만 흐리던 1판을 바꿈). 저장소 맨 위에서 실행. 인자: 원본 사진"""
import sys
from PIL import Image, ImageDraw, ImageFilter
im = Image.open(sys.argv[1]).convert("RGB"); w, h = im.size
box = (712, 232, 926, 592)   # 이마~턱 타원
# 먼저 아주 작게 줄여 이목구비 정보를 없앤 뒤 흐린다
b = im.resize((w // 45, h // 45), Image.BOX).resize((w, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(14))
m = Image.new("L", im.size, 0); ImageDraw.Draw(m).ellipse(box, fill=255)
im.paste(b, (0, 0), m.filter(ImageFilter.GaussianBlur(9)))
im.save("media/20261226-dickhunter/cand/cafe.png")
