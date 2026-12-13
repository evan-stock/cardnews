"""20261213-fakesin 대통령 엑스 '허위사실 선동은 중대 사회악'(09:34) → 26분 뒤 한준호 후보자 '모두 사실무근' 글 → 뉴스1 정리 → 유승민 반응 → 누리꾼 반응.
표지 lay one(1번, 깃허브 render로) + 안쪽 6번 흰 배경 캡처 카드 + 누리꾼 반응(react_light). 저장소 루트에서 실행. 표지는 cover_bg.jpg만 만든다."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
D = Path("media/20261213-fakesin"); C = D / "cand"; W, H = 1080, 1350
RED = (226, 32, 32)


def rows(im, thr=120):
    """글자 줄 띠 (y0, y1, x0, x1) 목록."""
    a = np.asarray(im.convert("L")) < thr
    on = a.sum(1) > 0
    out, y = [], 0
    while y < len(on):
        if on[y]:
            y0 = y
            while y < len(on) and on[y]: y += 1
            if y - y0 > 8:
                xs = np.where(a[y0:y].any(0))[0]
                out.append((y0, y, int(xs[0]), int(xs[-1])))
        y += 1
    return out


def ul(im, segs):
    """segs: (y0, y1, x0, x1) 줄 아래 빨간 밑줄(두께 5, 글자 아래 6px)."""
    d = ImageDraw.Draw(im)
    for y0, y1, x0, x1 in segs:
        d.rectangle((x0, y1 + 6, x1, y1 + 11), fill=RED)
    return im


def whiten(im):  # 뉴스1 화면(옅은 회색 바탕)을 흰 바탕으로
    a = np.asarray(im.convert("RGB")).astype(float)
    a = np.clip((a - 0) * 255 / 221, 0, 255)
    return Image.fromarray(a.astype(np.uint8))


def blank(im, box):
    ImageDraw.Draw(im).rectangle(box, fill=(255, 255, 255)); return im


# 2장: 대통령 엑스 글(그록·더보기 아이콘, 아래 반응 줄 잘라냄)
pres = Image.open(C / "raw_pres.png").convert("RGB")
pres = blank(pres, (1030, 0, pres.width, 80)).crop((0, 0, pres.width, 735))
rp = rows(pres)
print("pres rows", [(r[0], r[1]) for r in rp])
pres.save(C / "c_pres_plain.jpg", quality=95)
ul(pres, [r for r in rp if 600 < r[0] < 670])  # 마지막 문장 '중대 사회악'
pres.save(C / "c_pres.jpg", quality=95)

# 3장: 한준호 페이스북 글(더보기 아이콘·좋아요 줄 잘라냄)
han = Image.open(C / "raw_han.png").convert("RGB")
han = blank(han, (1280, 0, han.width, 80)).crop((0, 0, han.width, 590))
rh = rows(han)
print("han rows", [(r[0], r[1]) for r in rh])
han.save(C / "c_han_plain.jpg", quality=95)
ul(han, [r for r in rh if 390 < r[0] < 425 or 540 < r[0] < 580])  # '모두 사실무근입니다', 마지막 문장
han.save(C / "c_han.jpg", quality=95)

# 4장: 뉴스1 기사 제목 + 문단 3개
hd = whiten(Image.open(C / "raw_n1head.png")).crop((0, 60, 1568, 150))
hx = rows(hd)[0]; hd = hd.crop((max(0, hx[2] - 10), 0, hx[3] + 20, hd.height))
bd = blank(whiten(Image.open(C / "raw_n1body.png")), (0, 0, 1446, 14))
rb = rows(bd)
print("n1 rows", [(r[0], r[1]) for r in rb])
ul(bd, [rb[i] for i in (3, 4, 7, 8)])  # '26분 만인 오전 10시…', '범여권인 조국혁신당과 진보당도…'
sc = (bd.width - 40) / hd.width
if sc < 1: hd = hd.resize((round(hd.width * sc), round(hd.height * sc)), Image.LANCZOS)
n1 = Image.new("RGB", (bd.width, hd.height + 40 + bd.height), (255, 255, 255))
n1.paste(hd, (20, 0)); n1.paste(bd, (0, hd.height + 40)); n1.save(C / "c_news1.jpg", quality=95)

# 5장: 유승민 엑스 글(본문만, 아이콘 지움)
yoo = Image.open(C / "raw_yoo.png").convert("RGB")
yoo = blank(yoo, (960, 0, yoo.width, 80)).crop((0, 0, yoo.width, 600))
ry = rows(yoo)
print("yoo rows", [(r[0], r[1]) for r in ry])
ul(yoo, [r for r in ry if 150 < r[0] < 185 or 470 < r[0] < 515])  # '너무 웃기지 않습니까?', '어디 한번 해보십시오'
yoo.save(C / "c_yoo.jpg", quality=95)

CARDS = [
 ("02", "c_pres", "출처: 이재명 대통령 엑스(12.13 오전 9:34) · 밑줄 편집",
  "오늘 아침 대통령 글\n\"허위 선동은 '중대 사회악'\"", 1000, 760, 62),
 ("03", "c_han", "출처: 한준호 후보자 페이스북(12.13 오전 10:00) · 밑줄 편집",
  "26분 뒤 한준호 후보자 글\n\"모두 '사실무근', 책임 묻겠다\"", 1000, 760, 60),
 ("04", "c_news1", "출처: 뉴스1(2026.12.13) 기사 화면 · 문단 이어붙임·밑줄 편집",
  "대통령은 누구 얘기인지 안 밝혔지만\n한준호, 같은 편 정당도 '사퇴 요구'", 1000, 760, 54),
 ("05", "c_yoo", "출처: 유승민 전 의원 엑스(12.13) · 밑줄 편집",
  "유승민 \"둘이 허위사실 엄벌?\n'너무 웃기지 않습니까'\"", 1000, 760, 60),
]
spec = [{"kind": "single", "theme": "light", "out": str(D / f"{n}.jpg"), "cap": str(C / f"{img}.jpg"), "fit": "contain",
         "box_bg": [255, 255, 255], "pad": 24, "src": src, "title": t, "box_w": bw, "cap_max_h": mh, "title_size": ts}
        for n, img, src, t, bw, mh, ts in CARDS]
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)

react = [{"out": str(D / "06.jpg"), "sub": "대통령 글 아래 반응",
          "items": ["이 사람이 골수기증을 했다고 한 건\n사실인가요, 소문인가요",
                    "\"A가 골수 기증했다는 인터뷰가 있다\"는?",
                    "정치에서 가장 나쁜 건 거짓말이라던 사람이\n가장 나쁜 사람을 임명한 것 같은데",
                    "주어 없는 트윗 좀 그만하세요",
                    "(지지층) 한준호 의원님, 방송사·기자들\n명예훼손으로 고소해 주세요"],
          "title": "소문은 엄벌, '말 바꾼' 후보자는?",
          "note": "출처: 이재명 대통령 엑스 게시물 답글·인용(12.13), 표현 일부 다듬음"}]
(D / "react.json").write_text(json.dumps(react, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)

# 표지 배경: 검정 + 위 옅은 빛, 뒤에 대통령 엑스 글(기울임), 앞에 한준호 글 캡처 카드
yy, xx = np.mgrid[0:H, 0:W]
g = np.clip(1 - np.hypot((xx - W / 2) / 900, (yy - 380) / 700), 0, 1) ** 1.6
bg = Image.fromarray(np.stack([14 + 46 * g, 14 + 42 * g, 16 + 36 * g], -1).astype(np.uint8))


def card(img, w, radius=18):
    img = img.resize((w, round(img.height * w / img.width)), Image.LANCZOS)
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, *img.size), radius, fill=255)
    return img, m


def paste_shadow(base, img, mask, xy, off=(14, 18), blur=22, a=0.6):
    sh = Image.new("L", base.size, 0); sh.paste(mask.point(lambda v: int(v * a)), (xy[0] + off[0], xy[1] + off[1]))
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    base.paste(Image.new("RGB", base.size, (0, 0, 0)), (0, 0), sh); base.paste(img, xy, mask)


base = bg.copy()
pimg = Image.open(C / "c_pres_plain.jpg").convert("RGB")
pimg = Image.new("RGB", (pimg.width + 60, pimg.height + 50), (255, 255, 255)); pimg.paste(Image.open(C / "c_pres_plain.jpg"), (30, 30))
pc, pm = card(pimg, 640)
pc_r = pc.rotate(4, expand=True, resample=Image.BICUBIC, fillcolor=(0, 0, 0)); pm_r = pm.rotate(4, expand=True, resample=Image.BICUBIC)
paste_shadow(base, pc_r, pm_r, (24, 34))
himg = Image.open(C / "c_han_plain.jpg").convert("RGB").crop((0, 0, 1384, 440))  # 이름·제목·첫 문단·피부과 대목
hb = Image.new("RGB", (himg.width + 60, himg.height + 50), (255, 255, 255)); hb.paste(himg, (30, 30))
hc, hm = card(hb, 690)
paste_shadow(base, hc, hm, (W - 690 - 26, 470))
base.save(C / "cover_bg.jpg", quality=95)

ims = [Image.open(D / f"{k:02d}.jpg") for k in range(2, 7)]
sheet = Image.new("RGB", (3 * 432, 2 * 540), "white")
for k, im in enumerate([Image.open(C / "cover_bg.jpg")] + ims): sheet.paste(im.resize((432, 540)), ((k % 3) * 432, (k // 3) * 540))
sheet.save(D / "all_inner.jpg", quality=85)
print("ok")
