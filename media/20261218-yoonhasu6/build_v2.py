"""20261218-yoonhasu6 v2 (사용자 12.18 19:10 요청): 4번 양식(영상 두 장면 + 말자막)으로 윤석열 2022 '하수인' 발언 +
이재명 2023.07.28 최고위 발언(이슈스낵 릴스 DhFg0wJC7ss와 같은 문장)을 하나로. 표지 = 윤석열 | 한준호 | 이재명 3중 구도.
저장소 루트에서 실행: python media/20261218-yoonhasu6/build_v2.py"""
import os, sys, json, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R)
from PIL import Image, ImageDraw, ImageFilter
D = Path("media/20261218-yoonhasu6"); C = D / "cand"; V = D / "video"; W, H = 1080, 1350


def half(path, fx, top=0, bottom=None, cover_from=None, ph=None):
    im = Image.open(path).convert("RGB")
    if cover_from:
        strip = im.crop((0, cover_from - 80, im.width, cover_from)).filter(ImageFilter.GaussianBlur(18))
        im.paste(strip.resize((im.width, im.height - cover_from)), (0, cover_from))
    if bottom: im = im.crop((0, top, im.width, bottom))
    PH = ph or int(os.environ.get("PH", 1000))  # 판 높이(얼굴이 너무 커지지 않게), 아래는 검정으로 페이드
    sc = PH / im.height
    im = im.resize((round(im.width * sc), PH), Image.LANCZOS)
    out = Image.new("RGB", (im.width, H)); out.paste(im, (0, 0))
    g = Image.new("L", (im.width, 220)); gd = ImageDraw.Draw(g)
    for y in range(220): gd.line((0, y, im.width, y), fill=int(255 * (y / 219) ** 1.2))
    out.paste(Image.new("RGB", (im.width, 220)), (0, PH - 220), g)
    return out, round(fx * sc)


# 3중 구도(12.18 19:26 사용자 지적 후): 세 얼굴을 같은 크기(볼 너비 FW)·같은 눈높이(EY)로 맞추고 360px 칸마다 가운데,
# 칸 경계는 ±FE px 부드럽게 섞는다. 사진 아래 끝은 160px 페이드로 검정.
FW, EY, FE = int(os.environ.get("FW", 330)), int(os.environ.get("EY", 290)), 60
faces = [(C / "y_119.jpg", 755, 165, 215, 640), (C / "n1_60.jpg", 655, 250, 230, 585), (C / "l_138.jpg", 500, 270, 300, None)]
layers = []
for i, (pth, fx, ey, fw, cut) in enumerate(faces):
    im = Image.open(pth).convert("RGB")
    if cut: im = im.crop((0, 0, im.width, cut))   # 원본 자막·하단 띠 잘라냄
    sc = FW / fw; im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
    x0 = round(180 + 360 * i - fx * sc); y0 = min(0, round(EY - ey * sc))  # 위에 빈 띠 안 생기게
    lay = Image.new("RGB", (W, H)); g = Image.new("L", im.size, 255); gd = ImageDraw.Draw(g)
    for y in range(160): gd.line((0, im.height - 1 - y, im.width, im.height - 1 - y), fill=int(255 * (y / 159) ** 1.3))
    lay.paste(im, (x0, y0), g); layers.append(lay)
bg = layers[0]
for i in (1, 2):
    m = Image.new("L", (W, H), 0); md = ImageDraw.Draw(m); bx = 360 * i
    for x in range(bx - FE, W):
        t = min(1, (x - (bx - FE)) / (2 * FE)); md.line((x, 0, x, H), fill=int(t * t * (3 - 2 * t) * 255))
    bg = Image.composite(layers[i], bg, m)
bg.save(C / "cover3_bg.jpg", quality=95)
THIN = os.environ.get("THIN", "한준호 임명 강행에 소환된")
BOLD = os.environ.get("BOLD", "윤석열·이재명 '그 발언'")
KILL = os.environ.get("KILL", "“이거는 폭력입니다”")
env = dict(os.environ)  # 인용 상자: 이재명 발언이라 오른쪽(이재명 쪽) 정렬
subprocess.run([sys.executable, str(D / "cover.py"), str(C / "cover3_bg.jpg"), str(D / "01.jpg"), THIN, BOLD, KILL,
                os.environ.get("KY", "860"), "0"], check=True, env=env)

Y, L, N = str(V / "yoon.mp4"), str(V / "ljm_reel.mp4"), str(V / "yna1214.mp4")
YC = [420, 0, 1280, 537]          # 윤석열 영상: 챕터 제목·원본 자막 잘라냄 (1000x625)
LC = [40, 631, 920, 1181]         # 이재명 장면(오마이TV 화면, 로고 잘라냄 880x550)
YS, LS = "영상: 윤석열 유튜브 채널(2022.02.08)", "영상: 오마이TV(2023.07.28 민주당 최고위)"
spec = [
 {"kind": "single", "out": f"{D}/02.jpg", "video": N, "t": 2.0, "src": "출처: 연합뉴스TV(12.14)",
  "title": "학력 누락 논란 한준호\n'보고서 채택 당일' 임명 재가"},
 {"kind": "stack", "out": f"{D}/03.jpg", "src": YS, "frames": [
  {"video": Y, "t": 131, "crop": YC, "sub": "하수인으로 만들 때는 아주\n'실력 없는 놈들' 출세시켜서 갖다 놓으면"},
  {"video": Y, "t": 137, "crop": YC, "sub": "완전히 100% 충성하는\n'비윤리적인 하수인'이 되는 거죠"}]},
 {"kind": "stack", "out": f"{D}/04.jpg", "src": YS, "frames": [
  {"video": Y, "t": 105, "crop": YC, "sub": "삼류 사류들이 가서 대통령 권력의\n영향하에 놓이게 됐을 때"},
  {"video": Y, "t": 109.5, "crop": YC, "sub": "벌어질 수 있는 일이라고 하는 것은\n'정말 끔찍합니다'"}]},
 {"kind": "stack", "out": f"{D}/05.jpg", "src": LS, "logo_dark": True, "frames": [
  {"video": L, "t": 1.5, "crop": LC, "sub": "국민 압도적 다수가 반대하는데도\n굳이 '임명을 강행'하는 것은"},
  {"video": L, "t": 2.7, "crop": LC, "sub": "국민을 나라의 주인이 아니라\n'지배 대상'으로 여기는 태도"}]},
 {"kind": "stack", "out": f"{D}/06.jpg", "src": LS, "logo_dark": True, "frames": [
  {"video": L, "t": 13.8, "crop": LC, "sub": "국민을 대신해서 위임된 권한을\n행사하는 게 아니라"},
  {"video": L, "t": 15.8, "crop": LC, "sub": "'폭력적 지배'입니다"}]},
 {"kind": "stack", "out": f"{D}/07.jpg", "src": LS, "logo_dark": True, "frames": [
  {"video": L, "t": 16.8, "crop": LC, "sub": "국민과 싸우겠다는 것으로 보입니다"},
  {"video": L, "t": 21.8, "crop": LC, "sub": "국민과 싸운 정권의 말로가 어땠는지\n과거를 한번 '되돌아보시기를' 권유드립니다"}]},
]
json.dump(spec, open(D / "spec_v2.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec_v2.json")], check=True)
react = [{"kind": "reactions", "out": f"{D}/08.jpg", "bg": str(C / "cover3_bg.jpg"), "sub": "누리꾼 반응",
          "items": ["말씀 그대로네요", "맞는말씀",
                    "진짜 ,,,,예언자 수준이시네요. 어디까지 내다보신겁니까??? 퍼즐이 그냥 하나하나 정확하게 맞아들어가네"],
          "title": "4년 전 발언에 '예언' 소리까지", "note": "유튜브 쇼츠 영상 댓글(2026.12.17)"}]
json.dump(react, open(D / "react_v2.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/graphic_cards.py", str(D / "react_v2.json")], check=True)
ims = [Image.open(D / f"{i:02d}.jpg").resize((360, 450)) for i in range(1, 9)]
al = Image.new("RGB", (360 * 4, 450 * 2))
for i, im in enumerate(ims): al.paste(im, ((i % 4) * 360, (i // 4) * 450))
al.save(D / "all.jpg", quality=90)
