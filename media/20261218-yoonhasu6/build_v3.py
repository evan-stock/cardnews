"""20261218-yoonhasu6 v3 (사용자 12.18 19:58): 이재명 빼고 윤석열 '하수인' 발언만, 4번 양식. 결과물은 v3/.
표지 = 반반 표지 규칙(각 높이 1350, 한쪽 540+110, 가운데 220 smoothstep, 얼굴 x=270/810) + lay one(cover.py)."""
import os, sys, json, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R)
from PIL import Image, ImageDraw
D = Path("media/20261218-yoonhasu6"); C = D / "cand"; V = D / "video"; O = D / "v3"; O.mkdir(exist_ok=True)
W, H = 1080, 1350


def side(path, fx, cut, ox=0):
    im = Image.open(path).convert("RGB").crop((0, 0, 1280, cut))  # 원본 자막·하단 띠 잘라냄
    sc = H / im.height; im = im.resize((round(im.width * sc), H), Image.LANCZOS)
    return im, round(fx * sc) + ox


L, lfx = side(C / "y_119.jpg", 755, 640, int(os.environ.get("LX", 0)))   # 윤석열(왼쪽)
Rr, rfx = side(C / "n1_60.jpg", 655, 585, int(os.environ.get("RX", 0)))  # 한준호(오른쪽)
bg = Image.new("RGB", (W, H))
bg.paste(L.crop((lfx - 270, 0, lfx - 270 + 650, H)), (0, 0))
mask = Image.new("L", (650, H), 255); md = ImageDraw.Draw(mask)
for x in range(220):
    t = x / 219; md.line((x, 0, x, H), fill=int(t * t * (3 - 2 * t) * 255))
bg.paste(Rr.crop((rfx - 380, 0, rfx - 380 + 650, H)), (430, 0), mask)
bg.save(C / "cover_v3_bg.jpg", quality=95)
THIN = os.environ.get("THIN", "한준호 임명에 재조명된")
BOLD = os.environ.get("BOLD", "윤석열 '하수인' 발언")
KILL = os.environ.get("KILL", "“실력 없는 놈들 출세시키면”")
env = dict(os.environ, KX=os.environ.get("KX", "40"))  # 윤석열 발언이라 윤석열 쪽(왼쪽)
subprocess.run([sys.executable, str(D / "cover.py"), str(C / "cover_v3_bg.jpg"), str(O / "01.jpg"), THIN, BOLD, KILL,
                os.environ.get("KY", "860"), "0"], check=True, env=env)

Y, N = str(V / "yoon.mp4"), str(V / "yna1214.mp4")
YC = [450, 0, 1280, 519]
YS = "영상: 윤석열 유튜브 채널(2022.02.08)"
spec = [
 {"kind": "single", "out": f"{O}/02.jpg", "video": N, "t": 2.0, "src": "출처: 연합뉴스TV(12.14)",
  "title": "학력 누락 논란 한준호\n'보고서 채택 당일' 임명 재가"},
 {"kind": "stack", "out": f"{O}/03.jpg", "src": YS, "frames": [
  {"video": Y, "t": 105, "crop": YC, "sub": "삼류 사류들이 가서 대통령 권력의\n영향하에 놓이게 됐을 때"},
  {"video": Y, "t": 109.5, "crop": YC, "sub": "벌어질 수 있는 일이라고 하는 것은\n'정말 끔찍합니다'"}]},
 {"kind": "stack", "out": f"{O}/04.jpg", "src": YS, "frames": [
  {"video": Y, "t": 112, "crop": YC, "sub": "지금 뭐 공수처 하는 거 보세요"},
  {"video": Y, "t": 117, "crop": YC, "sub": "정권의 '하수인'이고 비윤리적인 저런 것은\n실력이 없기 때문에 나오는 것이지"}]},
 {"kind": "stack", "out": f"{O}/05.jpg", "src": YS, "frames": [
  {"video": Y, "t": 123, "crop": YC, "sub": "저기에 대한민국\n'최고의 전문가'들이 있으면"},
  {"video": Y, "t": 127.3, "crop": YC, "sub": "자기들의 자부심과 기본적인\n기초적인 '윤리'가 있어요"}]},
 {"kind": "stack", "out": f"{O}/06.jpg", "src": YS, "frames": [
  {"video": Y, "t": 131, "crop": YC, "sub": "하수인으로 만들 때는 아주\n'실력 없는 놈들' 출세시켜서 갖다 놓으면"},
  {"video": Y, "t": 137, "crop": YC, "sub": "완전히 100% 충성하는\n'비윤리적인 하수인'이 되는 거죠"}]},
]
json.dump(spec, open(O / "spec.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(O / "spec.json")], check=True)
react = [{"kind": "reactions", "out": f"{O}/07.jpg", "bg": str(C / "cover_v3_bg.jpg"), "sub": "누리꾼 반응",
          "items": ["말씀 그대로네요", "맞는말씀",
                    "진짜 ,,,,예언자 수준이시네요. 어디까지 내다보신겁니까??? 퍼즐이 그냥 하나하나 정확하게 맞아들어가네"],
          "title": "4년 전 발언에 '예언' 소리까지", "note": "유튜브 쇼츠 영상 댓글(2026.12.17)"}]
json.dump(react, open(O / "react.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/graphic_cards.py", str(O / "react.json")], check=True)
ims = [Image.open(O / f"{i:02d}.jpg").resize((360, 450)) for i in range(1, 8)]
al = Image.new("RGB", (360 * 4, 450 * 2))
for i, im in enumerate(ims): al.paste(im, ((i % 4) * 360, (i // 4) * 450))
al.save(O / "all.jpg", quality=90)
