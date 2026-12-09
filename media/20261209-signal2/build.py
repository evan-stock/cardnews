"""20261209-signal2 시그널2 보던 시청자들이 바로 TV 꺼버린 이유.
표지 lay one(단독 인물 누끼+그림자) + 안쪽 6번(light) 자료사진 장 + 6번 누리꾼 반응 장(마지막). CTA 없음.
저장소 루트 기준 경로. 사진은 debug get 으로 cand/ 에 받은 기사 사진(로고 잘라냄)."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageFilter
from cardnews.render import render
D = Path("media/20261209-signal2"); C = D / "cand"; S = D / "src"

def crop(src, box, name):
    Image.open(C / src).convert("RGB").crop(box).save(C / f"{name}.jpg", quality=95)

crop("mt_scene.jpg", (230, 3760, 1170, 4380), "ph_wreck")      # 1회 첫 장면 해변 사고 현장(로고 자름)
crop("naewoe.png", (112, 0, 535, 339), "ph_jae")               # 이재한(조진웅)
crop("news1a.jpg", (130, 40, 566, 367), "ph_three")             # 이재한·박해영 장면
crop("imbc_jo.jpg", (0, 0, 800, 1010), "ph_jo")                # 조진웅 자료사진(워터마크 자름)
crop("mt_jo.jpg", (0, 0, 586, 550), "ph_jo2")
crop("khan_poster.png", (0, 0, 700, 590), "ph_poster")
crop("ize1.jpg", (0, 0, 600, 342), "ph_cry")

CARDS = [
    ("02", "ph_wreck", "사진: tvN '두번째 시그널' 1회 방송 화면",
     "7일 밤 '시그널2' 첫 장면\n무전기 너머 들린 '그 목소리'"),
    ("03", "ph_jae", "사진: tvN '두번째 시그널' 방송 화면(내외일보 보도)",
     "형사 이재한, 배우 '조진웅'\n통편집 없이 그대로 나왔다"),
    ("04", "ph_three", "사진: tvN '두번째 시그널' 방송 화면(뉴스1 보도)",
     "그리고 이재한이 박해영에게\n\"죄지은 사람들 꼭 '죗값' 받는…\""),
    ("05", "ph_jo", "사진: iMBC연예 DB",
     "그런데 이 배우는 1년 전\n'소년범' 전력으로 은퇴했다"),
    ("06", "ph_jo2", "사진: 뉴시스(사람엔터테인먼트 제공) / 조진웅 입장(2025.12.06)",
     "본인도 인정하고 사과했다\n\"배우의 길에 '마침표'를 찍겠다\""),
    ("07", "ph_poster", "사진: tvN 제공 '두번째 시그널' 캐릭터 포스터(12.03)",
     "tvN도 포스터에선 '뺐다'\n그런데 본편은 그대로였다"),
    ("08", "ph_cry", "사진: tvN '두번째 시그널' 방송 화면(아이즈 보도) / tvN 입장(11.06)",
     "AI로 얼굴 바꾸기까지 시도\n'부자연스러워' 결국 포기했다"),
]
spec = [{"kind": "single", "theme": "light", "out": str(D / f"{n}.jpg"), "cap": str(C / f"{img}.jpg"),
         "fit": "contain", "box_bg": [255, 255, 255], "src": src, "title": t, "box_w": 1000, "cap_max_h": 820}
        for n, img, src, t in CARDS]
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)

react = {"out": str(D / "09.jpg"), "sub": "누리꾼 반응",
         "items": ["조진웅 처음 보자마자 몰입 안 된다",
                   "범죄자가 형사",
                   "실제 지은 죄에 비해 너무 의인으로 나와서 괴리감이 든다",
                   "제작자 사정은 이해하지만 전혀 보고 싶지 않다",
                   "피해자들은 이 드라마를 보고 힘드실 텐데"],
         "title": "그런데 시청률은 첫날 4%대 →\n3회 '5.9%'로 올랐다",
         "note": "출처: 한겨레·머니투데이 보도 속 시청자 반응 / 닐슨코리아 전국 유료가구"}
(D / "react.json").write_text(json.dumps([react], ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)

# 표지: 단독 인물 누끼 + 그림자(20261208-nimol build_cover_v2 방식)
W, H = 1080, 1350
base = Image.open(S / "cover_base.jpg").convert("RGB")
person = Image.open(S / "person.png")
a = person.split()[3]
shadow = Image.new("L", (W, H), 0); shadow.paste(a.point(lambda v: int(v * 0.75)), (18, 14))
base.paste(Image.new("RGB", (W, H)), (0, 0), shadow.filter(ImageFilter.GaussianBlur(22)))
base.paste(person, (0, 0), person)
base.save(S / "cover_bg.jpg", quality=95)
COVER = os.environ.get("COVER", "'시그널2' 보던 시청자들이\n바로 TV '꺼버린' 이유")
files = render([{"t": COVER, "b": "", "lay": "one", "image": str(S / "cover_bg.jpg")},
                {"t": "x", "b": "", "image": str(S / "cover_bg.jpg")}], str(D / "_r"))
Path(files[0]).replace(D / "01.jpg"); Path(files[1]).unlink(); (D / "_r").rmdir()
ims = [Image.open(D / f"{k:02d}.jpg") for k in range(1, 10)]
sheet = Image.new("RGB", (5 * 432, 2 * 540), "white")
for k, im in enumerate(ims):
    sheet.paste(im.resize((432, 540)), ((k % 5) * 432, (k // 5) * 540))
sheet.save(D / "all.jpg", quality=85)
print("ok")
