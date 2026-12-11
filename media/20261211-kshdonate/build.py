"""20261211-kshdonate 김수현, 북한 지뢰 부상 장병에 3억 기부(12.11) × 여성시대 반응.
양식: 표지 lay one(조이뉴스24 사진) + 안쪽 6번(light) + 마지막 누리꾼 반응(react_light, 비판 한 줄로 마무리, 질문 없음).
저장소 루트에서 실행. 표지는 manual(render)로."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
from PIL import Image, ImageDraw, ImageFilter
D = Path("media/20261211-kshdonate"); C = D / "cand"
S = 1080 / 988  # 여시 댓글 캡처(1080x2186)를 988폭 좌표로 잰 값 → 원본

def underline(im, x0, x1, y, w=5):
    ImageDraw.Draw(im).rectangle((x0, y, x1, y + w), fill=(226, 32, 32))

def blur(im, box):
    b = tuple(round(v) for v in box); r = im.crop(b).filter(ImageFilter.GaussianBlur(14)); im.paste(r, b[:2])

def ycrop(src, box988, hide=()):
    im = Image.open(C / src).convert("RGB")
    for h in hide: blur(im, [v * S for v in h])
    return im.crop(tuple(round(v * S) for v in box988))

# 표지 바탕: 조이뉴스24 사진(여시 글 첫 이미지 윗부분)
y1 = Image.open(C / "yeosi1.jpg").convert("RGB")
y1.crop((0, 0, 1080, 1340)).resize((1080, 1350), Image.LANCZOS).save(C / "cover_bg.jpg", quality=95)

# 2장: 기사 문단(조이뉴스24)
a = y1.crop((40, 1370, 1040, 1745)).copy()
underline(a, 556, 975, 1521 - 1370 + 6)  # "중상을 입은 육군 장병들"
underline(a, 35, 480, 1589 - 1370 + 6)   # "을 위해 3억 원을 기부했다"
underline(a, 83, 750, 1655 - 1370 + 6)   # "별도로 알리지 않고 개인적으로 기부에"
a.save(C / "cap_article.jpg", quality=95)

# 4장: 여시 첫 댓글 / 5장: 언플·이미지세탁 댓글 (닉네임·프로필 가림)
ycrop("yeosi2.jpg", (0, 140, 988, 465), hide=[(40, 150, 520, 262)]).save(C / "cap_c1.jpg", quality=95)
# 2026-12-12 사용자 요청: 여시 댓글 캡처 추가(원본 픽셀 좌표, 닉네임 가림)
def ocrop(src, box, hide=()):
    im = Image.open(C / src).convert("RGB")
    for h in hide: blur(im, h)
    return im.crop(box)

def stack(parts, gap=24):
    w = max(p.width for p in parts); h = sum(p.height for p in parts) + gap * (len(parts) - 1)
    f = Image.new("RGB", (w, h), (255, 255, 255)); y = 0
    for p in parts:
        f.paste(p, (0, y)); y += p.height + gap
    return f

NAME = lambda y: (30, y - 10, 1000, y + 115)  # 닉네임·시간 줄
# 5장: 남초 겨냥 댓글 3개(표 얻으려는거 / 남초에 기부 / 편들어달라고 노선)
stack([ocrop("yeosi5.jpg", (0, 200, 1080, 400), [NAME(215)]),
       ocrop("yeosi6.jpg", (0, 140, 1080, 320), [NAME(150)]),
       ocrop("yeosi3.jpg", (0, 200, 1080, 450), [NAME(210)])]).save(C / "cap_c3.jpg", quality=95)
# 6장: 언플·이미지세탁 댓글 3개
stack([ocrop("yeosi5.jpg", (0, 1460, 1080, 1720), [NAME(1475)]),
       ocrop("yeosi6.jpg", (0, 1420, 1080, 1680), [NAME(1430)]),
       ocrop("yeosi6.jpg", (0, 1740, 1080, 1990), [NAME(1745)])]).save(C / "cap_c2.jpg", quality=95)


# 3장: 마이데일리(TV조선 인용) 제목 + 기부 내역 문단 (네이트 뉴스 화면)
_n = C / "nate_mydaily.jpg"
if _n.exists():
    n = Image.open(_n).convert("RGB")
    A = n.crop((20, 140, 840, 385)).copy(); ImageDraw.Draw(A).rectangle((540, 155, 690, 240), fill=(255, 255, 255)); B = n.crop((20, 1715, 840, 2020)).copy()
    underline(B, 490, 740, 1825 - 1715 + 6)   # 발목이 절단되는 중
    underline(B, 20, 590, 1886 - 1715 + 6)    # 상을 입은 수색대대장에게 2억5000만원
    underline(B, 20, 625, 1945 - 1715 + 6)    # 부상한 장병 2명에게 각각 2500만원씩
    f = Image.new("RGB", (820, A.height + 30 + B.height), (255, 255, 255)); f.paste(A, (0, 0)); f.paste(B, (0, A.height + 30))
    f.save(C / "cap_fact.jpg", quality=95)

# 2026-12-12 사용자 요청: 기부 소식은 한 장(한 줄 제목), 여시 댓글은 엑스 글(@nowyeosi) 이미지를 자르지 않고 그대로
XC = {"x2": ("yeosi2.jpg", 95, 900), "x5a": ("yeosi5.jpg", 95, 900), "x5b": ("yeosi5.jpg", 1440, 2030), "x6b": ("yeosi6.jpg", 1410, 2030), "x3": ("yeosi3.jpg", 95, 735)}
def mosaic_names(im):
    """닉네임·시간 줄(회색 글씨 줄)과 그 왼쪽 프사를 모자이크(2026-12-12 사용자 요청)."""
    import numpy as np
    a = np.asarray(im).astype(int); g = a[:, 150:1000]
    mx, mn = g.max(2), g.min(2)
    gray = ((mn > 110) & (mx < 200) & (mx - mn < 25)).sum(1)
    dark = (mx < 90).sum(1)
    rows = (gray > 8) & (dark < 4)
    ys = [y for y in range(len(rows)) if rows[y]]
    bands = []
    for y in ys:
        if bands and y - bands[-1][1] <= 22: bands[-1][1] = y
        else: bands.append([y, y])
    for y0, y1 in bands:
        if y1 - y0 < 15 or y1 - y0 > 130: continue
        b = (20, max(0, y0 - 12), 760, min(im.height, y1 + 10))
        r = im.crop(b); w, h = r.size
        im.paste(r.resize((max(1, w // 24), max(1, h // 24))).resize((w, h), Image.NEAREST), b[:2])
    return im

for k, (f, a, b) in XC.items():  # 엑스 이미지 그대로, 위아래 범위만 + 닉네임 모자이크
    mosaic_names(Image.open(C / f).convert("RGB").crop((0, a, 1080, b))).save(C / f"{k}.jpg", quality=95)
XS = "엑스 @nowyeosi(여성시대 댓글 캡처, 12.11)"
CARDS = [
    ("fin02", "cap_article", "조이뉴스24(12.11)", "소속사도 몰래 '3억' 기부한 김수현", 1000, 640),
    ("fin03", "x2", XS, "그런데 여초 커뮤 첫 댓글은\n'우리까지 알 필요 있을까'", 1000, 800),
    ("fin04", "x5a", XS, "\"남자들 표 얻으려는거\"\n남초 겨냥이라는 댓글", 1000, 800),
    ("fin05", "x5b", XS, "\"소속사 언플 기사인데\n소속사가 몰랐대..\"", 1000, 800),
    ("fin06", "x3", XS, "\"김새론에겐 내용증명 보내고\"\n고 김새론 꺼낸 댓글도", 1000, 800),
    ("fin07", "x6b", XS, "\"이미지세탁 하려는거 티나노\"", 1000, 840),
]
spec = [{"kind": "single", "theme": "light", "out": str(C / f"{n}.jpg"), "cap": str(C / f"{img}.jpg"),
         "fit": "contain", "box_bg": [255, 255, 255], "src": src, "title": t, "box_w": bw, "cap_max_h": mh,
         "title_size": 60} for n, img, src, t, bw, mh in CARDS]
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)

react = [{"out": str(C / "fin08.jpg"), "sub": "누리꾼 반응",
          "items": ["장병들 어리둥절할듯",
                    "빈수레가 요란쓰",
                    "웃기다그냥ㅋ",
                    "돈많네~~~~~~~"],
          "title": os.environ.get("RT", "다친 장병 돕는 기부까지\n'남초 언플'로 만드는 곳"),
          "note": "출처: 엑스 @nowyeosi(여성시대 댓글 캡처, 12.11)"}]
(D / "react.json").write_text(json.dumps(react, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)
print("ok")
