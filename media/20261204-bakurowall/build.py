"""바쿠로초역 그 후: 여자들은 벽에 붙어 기다린다(짧은 게시물, 6번 흰 배경)."""
import json, sys, shutil, glob, subprocess; sys.path.insert(0, ".")
from PIL import Image
from playwright.sync_api import BrowserType
_l = BrowserType.launch
EXE = (glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome') or ['/opt/pw-browsers/chromium'])[0]
BrowserType.launch = lambda self, **k: _l(self, executable_path=EXE, **k)
from cardnews.render import render
D = "media/20261204-bakurowall/"
# cand/c1·c2 = 원글 사진 1·2(원본), c4 = 작성자 추가 사진(오른쪽 모자 쓴 사람 모자이크 추가), c5 = 댓글 화면(이름·아이디·프로필 모자이크)
h = Image.open(D + "cand/huff.png").convert("RGB").crop((0, 0, 1250, 455))
c = Image.new("RGB", (1290, 495), (255, 255, 255)); c.paste(h, (20, 20)); c.save(D + "cand/c3.jpg", quality=94)
T = "여대생 떠밀려 숨진 도쿄 그 역\n여자들이 '벽에 붙었다'"
cta = {"t": "스크린도어 없는 역에선\n'한 걸음 뒤에서' 기다리세요", "b": "해외 화제·안전 정보는 오늘의쓸모에서", "image": D + "cand/cover.jpg"}
f = render([{"t": T, "b": "", "lay": "one", "image": D + "cand/cover.jpg"}, cta], D + "tmp")
shutil.copy(f[0], D + "01.jpg"); shutil.copy(f[1], D + "06.jpg"); shutil.rmtree(D + "tmp")
S = [
 (2, "c1", "현지 이용자 촬영(12.4, 도쿄 JR 바쿠로초역)", "남자만 줄 서 있고\n여자는 '벽에 등 붙이고' 기다린다"),
 (3, "c3", "허프포스트코리아(12.1) 기사 화면", "11월 30일 이 역에서 19세 여대생이\n'뒤에서 떠밀려' 숨졌다"),
 (4, "c4", "같은 이용자 추가 사진(12.4, 바쿠로초역)", "사진 올린 사람이 덧붙인 말\n'남자들도' 벽에 붙어 있다"),
 (5, "c5", "일본 이용자 댓글(자동 번역 화면)", "'여자라는 이유만으로'\n어디까지 조심해야 하냐는 댓글"),
]
spec = [{"kind": "single", "out": D + f"{n:02d}.jpg", "cap": D + f"cand/{c}.jpg", "fit": "contain",
         "box_bg": [255, 255, 255], "cap_max_h": 700, "src": s, "title": t, "theme": "light"} for n, c, s, t in S]
json.dump(spec, open(D + "spec_light.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/video_cap_card.py", D + "spec_light.json"], check=True)
ims = [Image.open(D + f"{i:02d}.jpg").resize((360, 450)) for i in range(1, 7)]
al = Image.new("RGB", (2160, 450), (40, 40, 40))
for i, im in enumerate(ims): al.paste(im, (i * 360, 0))
al.save(D + "all.jpg", quality=88)
