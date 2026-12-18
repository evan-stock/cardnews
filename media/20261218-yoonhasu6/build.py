"""20261218-yoonhasu6: 한준호 임명 강행에 다시 도는 윤석열 2022년 '하수인' 발언.
표지 = 반반 페이드(윤석열 영상 장면 | 한준호 SBS 화면) + lay one(cover.py, 흰 상자 빨간 테두리 인용) + 6번 흰 배경 안쪽 장 + 흰 반응 장.
저장소 루트에서 실행: python media/20261218-yoonhasu6/build.py"""
import os, sys, json, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R)
from PIL import Image, ImageDraw, ImageFont
D = Path("media/20261218-yoonhasu6"); C = D / "cand"; W, H = 1080, 1350
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
INK, GR, YE, RED, LG = (20, 20, 24), (150, 152, 158), (255, 216, 77), (226, 32, 32), (247, 246, 242)


def ctext(d, x, y, t, f, fill):
    w = d.textlength(t, font=f); d.text((x - w / 2, y), t, font=f, fill=fill)


# 1) 표지 배경: 반반 가운데 페이드 (각 높이 1350, 한쪽 540+110, 가운데 220 smoothstep)
def half(path, fx, fy, top=0, bottom=None, cover_from=None):
    from PIL import ImageFilter
    im = Image.open(path).convert("RGB")
    if cover_from:  # 원본 자막·하단 띠 가리기: 바로 위 띠를 흐려 늘려 덮음(어차피 하단 그라데이션 아래)
        strip = im.crop((0, cover_from - 80, im.width, cover_from)).filter(ImageFilter.GaussianBlur(18))
        im.paste(strip.resize((im.width, im.height - cover_from)), (0, cover_from))
    if bottom: im = im.crop((0, top, im.width, bottom))
    sc = H / im.height
    im = im.resize((round(im.width * sc), H), Image.LANCZOS)
    return im, round(fx * sc)


L, lfx = half(C / "y_131.jpg", 840, 270, 0, 720, cover_from=630)      # 윤석열(왼쪽)
Rr, rfx = half(C / "n1_60.jpg", 690, 180, 0, 720, cover_from=585)    # 한준호(오른쪽)
LX = int(os.environ.get("LX", 0)); RX = int(os.environ.get("RX", 0))
lc = L.crop((lfx - 270 + LX, 0, lfx - 270 + LX + 650, H))   # 0..650
rc = Rr.crop((rfx - 380 + RX, 0, rfx - 380 + RX + 650, H))  # 430..1080 에 놓임 (얼굴 x≈810)
bg = Image.new("RGB", (W, H))
bg.paste(lc, (0, 0));
mask = Image.new("L", (650, H), 255)
md = ImageDraw.Draw(mask)
for x in range(220):
    t = x / 219; a = t * t * (3 - 2 * t)
    md.line((x, 0, x, H), fill=int(a * 255))
bg.paste(rc, (430, 0), mask)
bg.save(C / "cover_bg.jpg", quality=95)

THIN = os.environ.get("THIN", "학력 논란 한준호 임명 강행하자")
BOLD = os.environ.get("BOLD", "다시 도는 윤석열 '그 발언'")
KILL = os.environ.get("KILL", "“실력 없는 놈들 출세시키면”")
env = dict(os.environ, KX=os.environ.get("KX", "40"))
subprocess.run([sys.executable, str(D / "cover.py"), str(C / "cover_bg.jpg"), str(D / "01.jpg"), THIN, BOLD, KILL,
                os.environ.get("KY", "800"), "0"], check=True, env=env)

# 2) 영상 두 장면 위아래로 붙인 캡처 (윤석열 채널 원본 자막 그대로)
a = Image.open(C / "y_129.jpg").convert("RGB"); b = Image.open(C / "y_137.jpg").convert("RGB")
cut = lambda im: im.crop((0, 60, 1280, 720))
a, b = cut(a), cut(b)
st = Image.new("RGB", (1280, a.height * 2 + 8), (255, 255, 255))
st.paste(a, (0, 0)); st.paste(b, (0, a.height + 8))
st.save(C / "yoon_stack.jpg", quality=94)

# 3) 발언 흐름 (당시 영상 자막 그대로 옮김)
Wg = 1500
rows = [("삼류 사류들이 가서 대통령 권력의 영향하에", "놓이게 됐을 때 … 정말 끔찍합니다", False),
        ("지금 뭐 '공수처' 하는 거 보세요", "", False),
        ("정권의 하수인이고 비윤리적인 저런 것은", "'실력이 없기 때문에' 나오는 것", False),
        ("하수인으로 만들 때는 아주 '실력 없는 놈들'", "'출세'시켜서 갖다 놓으면", True),
        ("완전히 '100% 충성'하는", "아주 비윤리적인 하수인이 되는 거죠", True)]
Hg = 70 + sum(150 if r[1] else 92 for r in rows) + 40 * (len(rows) - 1) + 50
im = Image.new("RGB", (Wg, Hg), (255, 255, 255)); d = ImageDraw.Draw(im)
y = 70


def rich(d, x, y, t, f, base, hi):
    for i, s in enumerate(t.split("'")):
        if not s: continue
        d.text((x, y), s, font=f, fill=hi if i % 2 else base); x += d.textlength(s, font=f)


for i, (l1, l2, key) in enumerate(rows):
    h = 150 if l2 else 92
    d.rectangle((80, y + 6, 92, y + h - 18), fill=YE if key else (226, 226, 230))
    f = F("Black" if key else "ExtraBold", 54)
    rich(d, 130, y, l1, f, INK if key else (70, 72, 78), RED)
    if l2: rich(d, 130, y + 74, l2, f, INK if key else (70, 72, 78), RED)
    y += h + 40
im.save(C / "quote_flow.png")

# 4) 청문요청안 vs 실제 학력
W2, H2 = 1500, 1000
im = Image.new("RGB", (W2, H2), (255, 255, 255)); d = ImageDraw.Draw(im)
Lx, Rx = W2 * 0.25, W2 * 0.75
ctext(d, Lx, 60, "인사청문요청안", F("SemiBold", 50), GR)
ctext(d, Rx, 60, "실제 학력 (수정본)", F("SemiBold", 50), GR)
d.line((W2 / 2, 60, W2 / 2, 720), fill=(225, 225, 228), width=4)
left = [("원광보건대", "기재 없음", RED), ("연세대 입학", "1996년 3월", RED)]
right = [("1992.3", "원광보건대 입학", INK), ("1997.2", "원광보건대 졸업", INK), ("1997.3", "연세대(원주) 편입", INK)]
y = 190
for k, v, c in left:
    ctext(d, Lx, y, k, F("ExtraBold", 48), (90, 92, 98)); ctext(d, Lx, y + 66, v, F("Black", 72), c); y += 230
y = 170
for k, v, c in right:
    fk = F("Black", 40); tw = d.textlength(k, font=fk)
    d.rounded_rectangle((Rx - tw / 2 - 20, y, Rx + tw / 2 + 20, y + 58), 12, fill=YE)
    ctext(d, Rx, y + 7, k, fk, INK); ctext(d, Rx, y + 76, v, F("Black", 62), INK); y += 182
d.rounded_rectangle((90, 790, W2 - 90, 940), 24, fill=LG)
ctext(d, W2 / 2, 808, "한준호 측 해명", F("SemiBold", 40), GR)
ctext(d, W2 / 2, 862, "“최종 학력만 내면 되는 줄 알았다”", F("ExtraBold", 52), INK)
im.save(C / "versus.png")

# 5) 반대한 정당들 (실제 발언)
rows = [("국민의힘", "“거짓말로 가득 찬 인생”", "행안위원 기자회견"),
        ("조국혁신당", "“국민이 신뢰하기 어려운 상황”", "신장식 대변인"),
        ("진보당", "“신뢰가 제일 중요하다”", "김종훈 대표"),
        ("사회민주당", "“통치력 상실로 이어질 것”", "김보겸 최고위원"),
        ("정의당", "“숙고 없이 임명 강행 유감”", "정재환 대변인")]
W3 = 1500; H3 = 60 + 168 * len(rows)
im = Image.new("RGB", (W3, H3), (255, 255, 255)); d = ImageDraw.Draw(im)
y = 50
for i, (p, q, who) in enumerate(rows):
    fp = F("Black", 40); tw = d.textlength(p, font=fp)
    d.rounded_rectangle((80, y + 4, 80 + tw + 40, y + 66), 12, fill=YE if i else (230, 230, 234))
    d.text((100, y + 12), p, font=fp, fill=INK)
    d.text((80 + 300, y), q, font=F("Black", 56), fill=INK)
    d.text((80 + 300, y + 78), who, font=F("Medium", 34), fill=GR)
    y += 168
    if i < len(rows) - 1: d.line((80, y - 30, W3 - 80, y - 30), fill=(232, 232, 236), width=3)
im.save(C / "parties.png")

subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec_light.json")], check=True)
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)

# 미리보기 묶음
fs = sorted(D.glob("0*.jpg"))
th = [Image.open(f).resize((432, 540)) for f in fs]
cols = 3; rws = (len(th) + cols - 1) // cols
al = Image.new("RGB", (cols * 432 + (cols - 1) * 20, rws * 540 + (rws - 1) * 20), (200, 200, 200))
for i, t in enumerate(th): al.paste(t, ((i % cols) * 452, (i // cols) * 560))
al.save(D / "all.jpg", quality=88)
print("done", len(fs))
