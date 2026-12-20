"""20261221-junghyuk 표지 v4(사용자 12.21: 표지는 처음 버전 보도사진으로 되돌림 + 크롬 제미나이 화질 개선, 제목은 '논란' 낚시형).
정혁 누끼 메인 + 오른쪽 원 안 에일리 얼굴. 기준 20261207-hemsworth v5 + 20261208-nimol v2."""
import os, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path(__file__).resolve().parent
W, H = 1080, 1350
CX, CY, DIA = int(os.environ.get("CX", 880)), int(os.environ.get("CY", 390)), int(os.environ.get("DIA", 360))
T = os.environ.get("T", "방송 중 '탈룰라'\n논란 터진 모델 정혁")  # 사용자 훅(12.21, '어제자'는 사용자 요청으로 뺌)
base = Image.open(D / "cand/press_up.jpg").convert("RGB")  # 스포츠동아 사진(2023.11.24), 크롬 제미나이 화질 개선
person = Image.open(D / "cand/person_up.png")  # rembg isnet 누끼
fr = Image.open(D / "cand/imbc_ailee.jpg").convert("RGB").crop((120, 90, 640, 610)).resize((DIA, DIA), Image.LANCZOS)  # iMBC연예 2025.11.12
bd = 9
m = Image.new("L", (DIA, DIA), 0); ImageDraw.Draw(m).ellipse((0, 0, DIA - 1, DIA - 1), fill=255)
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).ellipse((CX - DIA // 2 - bd, CY - DIA // 2 - bd + 10, CX + DIA // 2 + bd, CY + DIA // 2 + bd + 10), fill=150)
base.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)))
d = ImageDraw.Draw(base)
d.ellipse((CX - DIA // 2 - bd, CY - DIA // 2 - bd, CX + DIA // 2 + bd, CY + DIA // 2 + bd), fill=(255, 255, 255))
base.paste(fr, (CX - DIA // 2, CY - DIA // 2), m)
a = person.split()[3]
shadow = Image.new("L", (W, H), 0); shadow.paste(a.point(lambda v: int(v * 0.75)), (18, 14))
base.paste(Image.new("RGB", (W, H)), (0, 0), shadow.filter(ImageFilter.GaussianBlur(22)))
base.paste(person, (0, 0), person)
base.save(D / "cand/cover_bg.jpg", quality=95)
slides = [{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(D / "cand/cover_bg.jpg")}]
f = render(slides, str(D / "_r"))[0]
Path(f).replace(D / "01.jpg"); (D / "_r").rmdir()
# 인용 상자(2026.12.17 규칙: 흰 상자 + 굵은 빨간 테두리 + 검정 Medium, 인물 옆 말풍선처럼). 사용자 12.21: 정혁이 한 질문
from PIL import ImageFont
Q = os.environ.get("Q", "\"부모님한테 물어보면\n알려주실 것 같은데\"")
QY = int(os.environ.get("QY", 640))
fq = ImageFont.truetype(str(R / "assets/fonts/Pretendard-Medium.otf"), 46)
base = Image.open(D / "01.jpg").convert("RGB")  # 렌더 뒤에 얹어 하단 그라데이션에 어두워지지 않게
dq = ImageDraw.Draw(base)
ql = Q.split("\n"); qw = max(dq.textlength(l, font=fq) for l in ql)
bw, bh = int(qw + 56), 30 + 62 * len(ql) + 6
bx = W - 40 - bw
dq.rectangle((bx, QY, bx + bw, QY + bh), fill=(255, 255, 255), outline=(226, 32, 32), width=7)
for i, l in enumerate(ql):
    dq.text((bx + 28, QY + 22 + i * 62), l, font=fq, fill=(17, 17, 17))
base.save(D / "01.jpg", quality=93)
print("ok")
