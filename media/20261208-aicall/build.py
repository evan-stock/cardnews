"""20261208-aicall: 상담사에게 한숨 쉬는 AI 비서 (6번 흰 배경판, JTBC 뉴스룸 12.02 장면). 사용: python media/20261208-aicall/build.py"""
import json, os, subprocess, sys
from pathlib import Path
from PIL import Image
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R)); os.chdir(R)
D = Path("media/20261208-aicall"); OUT = D / "v1"; OUT.mkdir(exist_ok=True)
FR = D / "frames"; C = D / "cand"
def crop(n, box, name):
    Image.open(FR / f"v1_{n:04d}.jpg").crop(box).save(C / f"{name}.jpg", quality=95); return str(C / f"{name}.jpg")
SRC = "JTBC 뉴스룸(12.02) 화면"
cards = [
 ("02", crop(27, (0, 110, 1280, 575), "s_phone"), "앱에 한 줄만 치면\n'AI 비서'가 대신 전화 걸어준다"),
 ("03", crop(42, (90, 160, 1190, 690), "s_chat1"), "본인 확인이 필요하다고 해도\n'7분' 동안 질문만 쏟아냈다"),
 ("04", crop(92, (90, 160, 1190, 690), "s_chat2"), "원하는 답 안 나오면\n'하…' 한숨부터 쉰다"),
 ("05", crop(54, (0, 110, 1280, 720), "s_donut"), "이런 전화, 상담사 '10명 중 9명'이\n매일 받고 있다"),
 ("06", crop(96, (0, 110, 1280, 720), "s_hyunta"), "사과해도 안 통하는 손님\n끊는 데만 '3~5분' 걸린다"),
 ("07", crop(122, (0, 110, 1280, 720), "s_center"), "결국 노동부 고객센터도\nAI 비서 전화 '상담 제한'"),
]
spec = [{"kind": "single", "theme": "light", "out": str(OUT / f"{n}.jpg"), "cap": cap, "fit": "contain",
         "box_w": 1000, "title_size": 64, "cap_max_h": 900, "src": SRC, "title": t} for n, cap, t in cards]
spec[3]["src"] = "JTBC 뉴스룸(12.02) 화면 · 자료 국민건강보험 고객센터지부"
spec[5]["body"] = "통신3사·네이버도 AI 대리 상담 막았다"
for i in (0, 5):  # 사진 장면은 크게(세로 680, 양옆 잘라 채움)
    spec[i].update({"fit": "cover", "box_h": 680})
json.dump(spec, open(D / "spec_v1.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec_v1.json")], check=True)
# 표지·CTA (1번 lay one)
Image.open(FR / "v1_0131.jpg").crop((0, 110, 1280, 720)).save(C / "cover.jpg", quality=95)
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
fs = render([{"t": "콜센터 상담사들 '현타' 온 전화\n한숨 쉰 손님, '사람'이 아니었다", "b": "", "lay": "one", "image": str(C / "cover.jpg")},
             {"t": "내 전화도 AI가\n대신 걸게 될까?", "b": "AI 소식, 팔로우하고 먼저 받아보세요", "image": str(C / "cover.jpg")}], str(D / "_r"))
Path(fs[0]).replace(OUT / "01.jpg"); Path(fs[1]).replace(OUT / "08.jpg")
import shutil; shutil.rmtree(D / "_r", ignore_errors=True)
ims = [Image.open(OUT / f"{i:02d}.jpg").resize((360, 450)) for i in range(1, 9)]
a = Image.new("RGB", (360 * 4, 450 * 2), "white")
for i, im in enumerate(ims): a.paste(im, ((i % 4) * 360, (i // 4) * 450))
a.save(OUT / "all.jpg", quality=88)
