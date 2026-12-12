"""20261212-hsdecl 분당중앙고 1학년 '조희대 탄핵 반대' 시국선언 → 뽐뿌 '총X' 글·댓글 → 비판 반응.
표지·마지막 장 lay one(1번) + 안쪽 6번 흰 배경 캡처 카드 + 누리꾼 반응(react_light). 저장소 루트에서 실행."""
import json, os, subprocess, sys, shutil
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageEnhance
import numpy as np
from cardnews.render import render
D = Path("media/20261212-hsdecl"); C = D / "cand"; W, H = 1080, 1350
RED = (226, 32, 32)

def ul(im, segs):
    """segs: (x0, x1, y_mid). 글자 줄 아래 끝을 찾아 그 아래 빨간 밑줄."""
    a = np.asarray(im.convert("L")) < 120; d = ImageDraw.Draw(im)
    for x0, x1, ym in segs:
        y = ym
        while y < im.height - 1 and a[y, x0:x1].sum() > 2: y += 1
        d.rectangle((x0, y + 3, x1, y + 8), fill=RED)
    return im

aju = Image.open(C / "aju.jpg").convert("RGB")
lul = Image.open(C / "lullu.jpg").convert("RGB")
# 2장: 선언문 원본(문화예술의전당 게재 이미지), 사진 설명줄·확대 아이콘 제외
decl = lul.crop((60, 11700, 800, 12590)).copy()
ImageDraw.Draw(decl).rectangle((640, 0, 740, 36), fill=(255, 255, 255)); decl.save(C / "c_decl.jpg", quality=95)
# 3장: 선언문 전문 중 대통령·민주당에 묻는 대목(문화예술의전당 전문 텍스트)
q = lul.crop((20, 8262, 850, 8800)).copy()
ul(q, [(36, 820, 150), (36, 560, 205)]); q.save(C / "c_quote.jpg", quality=95)
# 4장: 뽐뿌 자유게시판 글(아주경제 기사 속 캡처, 메뉴·확대 아이콘 잘라냄)
pp = aju.crop((860, 958, 1500, 1488)); pp.save(C / "c_ppom.jpg", quality=95)
# 5장: 아주경제 기사 본문 중 글·댓글 대목
ab = aju.crop((100, 3420, 1640, 3960))
pcs = [ab.crop((0, 388, 690, 452)), ab.crop((690, 388, 1540, 452)), ab.crop((0, 450, 772, 507)), ab.crop((774, 450, 1540, 507))]
def tx(im): c = np.where((np.asarray(im.convert("L")) < 120).any(0))[0]; return int(c[0]), int(c[-1])
pcs[1] = ul(pcs[1].copy(), [(tx(pcs[1])[0], tx(pcs[1])[1], 25)]); pcs[0] = ul(pcs[0].copy(), [(150, tx(pcs[0])[1], 25)])
pcs = [x.crop((max(0, tx(x)[0] - 4), 0, x.width, x.height)) for x in pcs]
ac = Image.new("RGB", (max(x.width for x in pcs) + 20, sum(x.height + 14 for x in pcs) + 20), (255, 255, 255)); y = 10
for x in pcs: ac.paste(x, (10, y)); y += x.height + 14
ac.save(C / "c_aju.jpg", quality=95)

CARDS = [
 ("02", "c_decl", "출처: 분당중앙고 1학년 학생 일동 시국선언문(12.11) · 문화예술의전당 게재",
  "분당중앙고 1학년 '학생 일동'\n조희대 탄핵 반대 시국선언", 760, 900, 60),
 ("03", "c_quote", "출처: 시국선언문 전문(12.11) · 밑줄 편집",
  "대통령·민주당에 직접 물었다\n\"이것이 '국민 주권 정부'입니까\"", 1000, 760, 58),
 ("04", "c_ppom", "출처: 뽐뿌 자유게시판(12.12 11:20) · 아주경제 보도 화면",
  "다음 날 진보 성향 커뮤니티엔\n\"얘네들 다 '총X'시켜야\"", 860, 820, 60),
 ("05", "c_aju", "출처: 아주경제(2026.12.12) 기사 화면 · 줄 나눔·밑줄 편집",
  "댓글은 한술 더 떴다\n\"초등학생 시국선언도 'X살'해야\"", 1000, 700, 60),
]
spec = [{"kind": "single", "theme": "light", "out": str(D / f"{n}.jpg"), "cap": str(C / f"{img}.jpg"), "fit": "contain",
         "box_bg": [255, 255, 255], "pad": 24, "src": src, "title": t, "box_w": bw, "cap_max_h": mh, "title_size": ts}
        for n, img, src, t, bw, mh, ts in CARDS]
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)

react = [{"out": str(D / "06.jpg"), "sub": "누리꾼 반응",
          "items": ["학생들에게 총살 운운하는 것은 도를 넘었다\n이쪽은 막말의 수준이 다르다",
                    "10대가 쓴 시국선언문을 두고\n저런 수준의 말을 하다니",
                    "저거야 말로 살해 협박 아니냐",
                    "총살이라는 단어부터가 북한이 떠오른다",
                    "역시 불의는 참아도\n불이익은 못 참는 동네답다"],
          "title": "입장이 달라도 고등학생에게 '총X'?",
          "note": "출처: 아주경제(12.12) 보도 속 누리꾼 반응"}]
(D / "react.json").write_text(json.dumps(react, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)

# 표지 배경: 대법원 사진(어둡게) + 뒤에 선언문 종이, 앞에 뽐뿌 글 캡처 카드
BG = os.environ.get("BG", "sc2020.jpg")
if (C / BG).exists():
    bg = ImageOps.fit(Image.open(C / BG).convert("RGB"), (W, H), centering=(0.5, 0.4))
    bg = ImageEnhance.Brightness(bg).enhance(0.55)
else:  # 사진이 없으면 검정 + 위 가운데 옅은 빛
    yy, xx = np.mgrid[0:H, 0:W]
    g = np.clip(1 - np.hypot((xx - W / 2) / 900, (yy - 380) / 700), 0, 1) ** 1.6
    arr = np.stack([14 + 46 * g, 14 + 42 * g, 16 + 36 * g], -1).astype(np.uint8)
    bg = Image.fromarray(arr)

def card(img, w, radius=16, border=0):
    img = img.resize((w, round(img.height * w / img.width)), Image.LANCZOS)
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, *img.size), radius, fill=255)
    return img, m

def paste_shadow(base, img, mask, xy, off=(14, 18), blur=22, a=0.6):
    sh = Image.new("L", base.size, 0); sh.paste(mask.point(lambda v: int(v * a)), (xy[0] + off[0], xy[1] + off[1]))
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    base.paste(Image.new("RGB", base.size, (0, 0, 0)), (0, 0), sh); base.paste(img, xy, mask)

base = bg.copy()
dc, dm = card(decl, 560); dc_r = dc.rotate(-5, expand=True, resample=Image.BICUBIC, fillcolor=(0, 0, 0))
dm_r = dm.rotate(-5, expand=True, resample=Image.BICUBIC)
paste_shadow(base, dc_r, dm_r, (30, 40))
ppc = aju.crop((860, 958, 1500, 1440))  # 제목 + 본문 앞부분
pc, pm = card(ppc, 700)
paste_shadow(base, pc, pm, (W - 700 - 30, 320))
base.save(C / "cover_bg.jpg", quality=95)

COVERS = {"A": "조희대 탄핵 반대 선언한 고1에\n\"다 '총X'시켜야\"",
          "B": "고1 탄핵 반대 시국선언에\n진보 커뮤니티 '\"총X\"' 글",
          "C": "\"건방지게 고1따리가\"\n고교생 시국선언에 '총X' 글"}
for k, t in COVERS.items():
    files = render([{"t": t, "b": "", "lay": "one", "image": str(C / "cover_bg.jpg"), "shade": 1.0, "shade_top": 0.62},
                    {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
    shutil.copy(files[0], C / f"cover_{k}.jpg")
    for f in files: Path(f).unlink()
(D / "_r").rmdir()
shutil.copy(C / f"cover_{os.environ.get('PICK', 'A')}.jpg", D / "01.jpg")

# 마지막 장(lay one CTA)
files = render([{"t": "x", "b": "", "lay": "one", "image": str(C / "cover_bg.jpg")},
                {"t": "입장이 다르면\n'고등학생'에게도 이래도 되나", "b": "생각나는 친구에게 보내주세요",
                 "image": str(C / "cover_bg.jpg"), "cta": True}], str(D / "_r"))
shutil.copy(files[-1], D / "07.jpg")
for f in files: Path(f).unlink()
(D / "_r").rmdir()

ims = [Image.open(D / f"{k:02d}.jpg") for k in range(1, 8)]
sheet = Image.new("RGB", (4 * 432, 2 * 540), "white")
for k, im in enumerate(ims): sheet.paste(im.resize((432, 540)), ((k % 4) * 432, (k // 4) * 540))
sheet.save(D / "all.jpg", quality=85)
cs = Image.new("RGB", (len(COVERS) * 540, 675), "white")
for k, key in enumerate(COVERS): cs.paste(Image.open(C / f"cover_{key}.jpg").resize((540, 675)), (k * 540, 0))
cs.save(C / "cover_compare.jpg", quality=85)
print("ok")
