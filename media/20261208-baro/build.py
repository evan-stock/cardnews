"""20261208-baro 범죄 하나 없이 순수 체급 하나로 나락간 연예인(B1A4 바로, 냉장고를 부탁해 출연분 재확산).
표지 lay one + 안쪽 6번(light, 방송 장면 2개씩 위아래) + 사과 기사 문단 + 누리꾼 반응(react_light). CTA 없음.
원본: 엑스 확산 글 사진 20장(media/<id>/video/p1_*.jpg)을 장면별로 나눔(cand/fr). 출처 표기는 JTBC 방송 화면."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image
from cardnews.render import render
D = Path("media/20261208-baro"); C = D / "cand"; FR = C / "fr"
SRC = "JTBC 「냉장고를 부탁해」 방송 화면"

def pair(a, b, out, w=1000, gap=10):
    ims = [Image.open(FR / f"{x}.jpg").convert("RGB") for x in (a, b)]
    ims = [im.crop((6, 6, im.width - 6, im.height - 6)) for im in ims]
    ims = [im.resize((w, round(im.height * w / im.width)), Image.LANCZOS) for im in ims]
    canvas = Image.new("RGB", (w, ims[0].height + ims[1].height + gap), (255, 255, 255))
    canvas.paste(ims[0], (0, 0)); canvas.paste(ims[1], (0, ims[0].height + gap))
    canvas.save(out, quality=94); return out

CARDS = [  # (번호, 위 장면, 아래 장면, 굵은 두 줄)
    ("02", "01a", "01b", "소개는 '뭐든 잘 먹는' 아이돌\n셰프가 피클부터 물어봤는데"),
    ("03", "01c", "02b", "대답은 'Umm... No~'\n빵도 즐겨 안 먹는다"),
    ("04", "04a", "05b", "요거트도 '별로'\n빵 반죽엔 '이런 거 다 들어갔어요'"),
    ("05", "08a", "08b", "홍석천이 요즘 입맛을 설명하자\n'바뀐 입맛 말고' 원래 걸로"),
    ("06", "10a", "10b", "닭은 '닭다리만'\n날개는 먹을 게 없다고"),
    ("07", "15a", "15b", "어머니가 채워 둔 낫토까지\n'그닥…'"),
    ("08", "18b", "19b", "보다 못한 탁재훈\n'어린 친구가 까다롭네요'"),
    ("09", "19a", "19c", "그리고 마지막 시식 평가\n'먹어본 맛인 것 같아요'"),
]
spec = []
for n, a, b, t in CARDS:
    cap = pair(a, b, C / f"pair_{n}.jpg")
    spec.append({"kind": "single", "theme": "light", "out": str(D / f"{n}.jpg"), "cap": str(cap),
                 "fit": "contain", "box_bg": [255, 255, 255], "src": SRC, "title": t,
                 "box_w": 820, "cap_max_h": 920, "title_size": 60})
# 10장: 사과 기사 문단(사용자 제공 캡처)
spec.append({"kind": "single", "theme": "light", "out": str(D / "10.jpg"), "cap": str(C / "apology.png"),
             "cap_crop": [0, 0, 1080, 590], "fit": "contain", "box_bg": [255, 255, 255], "src": "당시 기사 문단(스포츠경향·SBS연예뉴스 등 보도)",
             "title": "이런 장면이 쌓이고 쌓여\n결국 팬들에게 '사과문'", "box_w": 1000, "cap_max_h": 820})
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)
react = [{"kind": "reactions", "out": str(D / "11.jpg"), "sub": "누리꾼 반응", "items": [
    "유후만 봤었는데, 그 앞에 스택을 무쟈게 쌓았구나",
    "난 응사때도 얘 캐릭터가 젤 답답해서 별로였음 ㅋㅋ",
    "솔직히 이거 AI로 탁재훈이 테이블 넘어가서\n줘패는ㄱ ㅓ함 보고싶음 ㅋㅋㅋ",
    "개웃기네 뭔 예능캡처본 하나 보고 가정환경이 어땠을 거라느니\n인생을 쉽게 살았을 거라느니 ㅋㅋ"],
    "title": "", "note": "에펨코리아 댓글"}]
(D / "react.json").write_text(json.dumps(react, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)
# 표지
cov = Image.open(FR / "10a.jpg").convert("RGB"); h = int(cov.height * 0.76); w = int(h * 0.8); cx = int(cov.width * 0.52)
cov = cov.crop((cx - w // 2, 0, cx + w // 2, h)).resize((1080, 1350), Image.LANCZOS)
cov.save(C / "cover_bg.jpg", quality=94)
COVER = "범죄 하나 없이\n순수 '체급' 하나로 나락간 연예인"
files = render([{"t": COVER, "b": "", "lay": "one", "image": str(C / "cover_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
Path(files[0]).replace(D / "01.jpg"); Path(files[1]).unlink(); (D / "_r").rmdir()
N = 11
ims = [Image.open(D / f"{k:02d}.jpg") for k in range(1, N + 1)]
sheet = Image.new("RGB", (4 * 540, 3 * 675), "white")
for k, im in enumerate(ims):
    sheet.paste(im.resize((540, 675)), ((k % 4) * 540, (k // 4) * 675))
sheet.save(D / "all.jpg", quality=85)
