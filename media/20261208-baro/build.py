"""20261208-baro 범죄 하나 없이 순수 체급 하나로 나락간 연예인(B1A4 바로, 냉장고를 부탁해 출연분 재확산).
표지 lay one + 안쪽 4번(검은 바탕 stack, 방송 장면 2개 + 말자막) + 사과 기사 문단 + 누리꾼 반응(graphic_cards reactions). CTA 없음.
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

SC = {  # 장면별 실제 말·방송 자막(원본 자막은 잘라내고 우리 말자막으로)
    "01a": "육해공 구분 없이\n'뭐든 잘 먹는' 바로", "01b": "셰프: Do you like pickles?", "01c": "'Umm... No~'",
    "02b": "빵을 즐겨 먹지 않는 바로", "04a": "요거트도 '별로'\n안 좋아하거든요~", "05b": "빵, 요거트~\n'이런 거 다 들어갔어요'",
    "08a": "홍석천: 흑인들 입맛이 바뀌었어요\n아시아 푸드~", "08b": "저는 이제 '바뀐 입맛 말고!!'\n원래 그 사람들의~",
    "10a": "'닭다리만' 먹습니다!", "10b": "닭날개는…\n'먹을 게 없는 것' 같아요",
    "15a": "바로 어머니가 냉장고에 채워 놓은 낫토", "15b": "'그닥…'",
    "18b": "탁재훈: 어린 친구(?)가 '까다롭네요!'", "19b": "'하아…'",
    "19a": "오세득: 낫토하고 닭, 채소를\n같이 섞어 드시면 좋고요…", "19c": "다 좋은데\n'먹어본 맛인 것 같아요!'",
}
FX = {"18b": 0.5, "05b": 0.75, "15a": 0.55}
CARDS = [("02", "01a", "01b"), ("03", "01c", "02b"), ("04", "04a", "05b"), ("05", "08a", "08b"),
         ("06", "10a", "10b"), ("07", "15b", "18b"), ("08", "19b", "19c")]
from PIL import ImageFilter
BL = C / "blur"; BL.mkdir(exist_ok=True)
CUT = {"08b": 0.62, "04a": 0.60, "05b": 0.62, "08a": 0.58, "10b": 0.60, "19b": 0.62, "15b": 0.66, "01c": 0.66, "15a": 0.64}
def fr(x):
    """확대 없이: 원본 장면에서 방송 자막·하단 띠 줄만 잘라내고(가로는 그대로) 가로 1080에 맞춰 칸 위에 붙이고, 아래 검은 칸에 우리 말자막."""
    im = Image.open(FR / f"{x}.jpg").convert("RGB"); w, h = im.size
    im = im.crop((8, 8, w - 8, int(h * CUT.get(x, 0.68))))
    z = 1.25  # 2026.12.08 사용자: 원자막 자르느라 너무 확대되지 않게 → 1.25배만 키우고 아래 검은 칸에 자막
    nw = round(1080 * z); im = im.resize((nw, round(im.height * nw / im.width)), Image.LANCZOS)
    l = (nw - 1080) // 2; im = im.crop((l, 0, l + 1080, min(im.height, 675)))
    cell = Image.new("RGB", (1080, 675), (12, 12, 14)); cell.paste(im, (0, 0))
    out = BL / f"{x}.jpg"; cell.save(out, quality=94)
    return {"img": str(out), "sub": SC[x], "shade": 0}
spec = [{"kind": "stack", "out": str(D / f"{n}.jpg"), "src": SRC, "label_box": True, "frames": [fr(a), fr(b)]} for n, a, b in CARDS]
spec.append({"kind": "single", "out": str(D / "09.jpg"), "cap": str(C / "apology.png"), "cap_crop": [0, 0, 1080, 590],
             "fit": "contain", "box_bg": [255, 255, 255], "src": "당시 기사 문단(스포츠경향·SBS연예뉴스 등 보도)",
             "title": "이런 장면이 쌓이고 쌓여\n결국 팬들에게 '사과문'", "cap_max_h": 700})
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)
react = [{"kind": "reactions", "out": str(D / "10.jpg"), "bg": str(C / "cover_bg.jpg"), "sub": "누리꾼 반응", "items": [
    "유후만 봤었는데, 그 앞에 스택을 무쟈게 쌓았구나",
    "난 응사때도 얘 캐릭터가 젤 답답해서 별로였음 ㅋㅋ",
    "솔직히 이거 AI로 탁재훈이 테이블 넘어가서\n줘패는ㄱ ㅓ함 보고싶음 ㅋㅋㅋ",
    "개웃기네 뭔 예능캡처본 하나 보고 가정환경이 어땠을 거라느니\n인생을 쉽게 살았을 거라느니 ㅋㅋ"],
    "title": "", "note": "에펨코리아 댓글"}]
(D / "react.json").write_text(json.dumps(react, ensure_ascii=False, indent=1))
# 표지
cov = Image.open(FR / "10a.jpg").convert("RGB"); h = int(cov.height * 0.76); w = int(h * 0.8); cx = int(cov.width * 0.52)
cov = cov.crop((cx - w // 2, 0, cx + w // 2, h)).resize((1080, 1350), Image.LANCZOS)
cov.save(C / "cover_bg.jpg", quality=94)
COVER = "범죄 하나 없이\n순수 '체급' 하나로\n나락간 연예인"
files = render([{"t": COVER, "b": "", "lay": "one", "image": str(C / "cover_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
Path(files[0]).replace(D / "01.jpg"); Path(files[1]).unlink(); (D / "_r").rmdir()
subprocess.run([sys.executable, "scripts/graphic_cards.py", str(D / "react.json")], check=True)
N = 10
ims = [Image.open(D / f"{k:02d}.jpg") for k in range(1, N + 1)]
sheet = Image.new("RGB", (4 * 540, 3 * 675), "white")
for k, im in enumerate(ims):
    sheet.paste(im.resize((540, 675)), ((k % 4) * 540, (k // 4) * 675))
sheet.save(D / "all.jpg", quality=85)
