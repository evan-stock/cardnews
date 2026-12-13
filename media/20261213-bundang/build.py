"""20261213-bundang 이재명 대통령 분당집 17억7천 근저당 논란 → 12.13 엑스 직접 반박('명예훼손 범죄').
표지 lay one(인물 + 발언 캡처 카드, cover.py) + 안쪽 6번 흰 배경 캡처 카드 + 누리꾼 반응(react_light). 저장소 루트에서 실행."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
from PIL import Image, ImageDraw
import numpy as np
D = Path("media/20261213-bundang"); C = D / "cand"
RED = (226, 32, 32)


def rows(im, thr=120, right_pad=30):
    a = np.asarray(im.convert("L")) < thr
    a[:, im.width - right_pad:] = False if right_pad else a[:, im.width:]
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
    d = ImageDraw.Draw(im)
    for y0, y1, x0, x1 in segs:
        d.rectangle((x0, y1 + 6, x1, y1 + 11), fill=RED)
    return im


def stack(parts, gap=30, w=None):
    w = w or max(p.width for p in parts)
    out = Image.new("RGB", (w, sum(p.height for p in parts) + gap * (len(parts) - 1)), (255, 255, 255))
    y = 0
    for p in parts:
        out.paste(p, (0, y)); y += p.height + gap
    return out


def clean(im, right=30):  # 오른쪽 끝 화면 찌꺼기 지우기
    im = im.convert("RGB"); ImageDraw.Draw(im).rectangle((im.width - right, 0, im.width, im.height), fill=(255, 255, 255)); return im


# 대통령 엑스 글(12.13 오전 11:48) — 머리(이름·아이디), 아이콘 지움
px = Image.open(C / "raw_pres_x.png").convert("RGB")
ImageDraw.Draw(px).rectangle((940, 0, px.width, 110), fill=(255, 255, 255))  # 그록·더보기 아이콘
ImageDraw.Draw(px).rectangle((703, 1012, px.width, 1058), fill=(255, 255, 255))  # 질문한 개인 계정 링크 지움
head = px.crop((0, 0, px.width, 112))
# 2장: 첫 문장 + '명예훼손 범죄' 문단
l1 = px.crop((0, 120, px.width, 170)); p4 = px.crop((0, 785, px.width, 925))
p5 = px.crop((0, 963, px.width, 1062))
ul(l1, rows(l1)); ul(p4, [r for r in rows(p4) if 50 < r[0] < 70]); ul(p5, [r for r in rows(p5) if 50 < r[0] < 62])
stack([head, l1, p4, p5], gap=24).save(C / "c_pres1.jpg", quality=95)
# 5장: '조합원 자격문제' 문단
p3 = px.crop((0, 565, px.width, 745))
ul(p3, [r for r in rows(p3) if 50 < r[0] < 60])
stack([head, p3], gap=24).save(C / "c_pres2.jpg", quality=95)

# 3장: 한경 7.20 기사 제목 + 문단
h0 = clean(Image.open(C / "raw_hk720.png")).crop((0, 40, 1498, 780))
ul(h0, [r for r in rows(h0) if 330 < r[0] < 350])  # '29억원에 매각…채권최고액 17억7000만원'
h0.save(C / "c_hk720.jpg", quality=95)
# 4장: 한경 7.22 기사 제목 + 문단
h1 = clean(Image.open(C / "raw_hk722.png")).crop((0, 30, 1232, 900))
ul(h1, [r for r in rows(h1) if 215 < r[0] < 230 or 390 < r[0] < 410 or 670 < r[0] < 690])
h1.save(C / "c_hk722.jpg", quality=95)

CARDS = [
 ("02", "c_pres1", "출처: 이재명 대통령 엑스(12.13 오전 11:48) · 문단 이어붙임·밑줄 편집",
  "오늘 대통령 직접 반박\n\"조작 비난은 '명예훼손 범죄'\"", 1000, 760, 58),
 ("03", "c_hk720", "출처: 한국경제(2026.07.20) 기사 화면 · 문단 이어붙임·밑줄 편집",
  "무슨 일이냐면, 지난 7월\n29억에 팔며 '17억7천 근저당'", 1000, 760, 58),
 ("04", "c_hk722", "출처: 한국경제(2026.07.22) 기사 화면 · 문단 이어붙임·밑줄 편집",
  "곧바로 '사금융' 비판에\n'대통령이 공인한' 집주인 대출까지", 1000, 760, 54),
 ("05", "c_pres2", "출처: 이재명 대통령 엑스(12.13 오전 11:48) · 밑줄 편집",
  "등기부터 넘겨준 이유도 직접 밝혀\n매수인 '조합원 자격' 때문", 1000, 760, 54),
]
spec = [{"kind": "single", "theme": "light", "out": str(D / f"{n}.jpg"), "cap": str(C / f"{img}.jpg"), "fit": "contain",
         "box_bg": [255, 255, 255], "pad": 24, "src": src, "title": t, "box_w": bw, "cap_max_h": mh, "title_size": ts}
        for n, img, src, t, bw, mh, ts in CARDS]
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)

react = [{"out": str(D / "06.jpg"), "sub": "대통령 글 아래 반응",
          "items": ["불법만 아니면 편법을 써도\n문제없다는 듯이 들립니다",
                    "그럼 일반인도 그렇게 하면 되는데\n일반인은 막히죠. 이게 특권남용",
                    "규제로 집 못 사게 해 놓고\n이제는 사금융을 오히려 권장하네",
                    "의문을 제기한 시민을\n범죄자로 몰아붙이는 건 다른 일입니다"],
          "title": "남이 하면 '사금융', 대통령이 하면 '잔금담보'?",
          "note": "출처: 이재명 대통령 엑스 게시물 답글(12.13), 표현 일부 다듬음"}]
(D / "react.json").write_text(json.dumps(react, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)
