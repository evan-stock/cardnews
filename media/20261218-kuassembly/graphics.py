"""20261218-kuassembly 안쪽 그래픽 (6번 흰 배경 상자 안). 참고: 20261217-spy8y/graphics.py. 저장소 루트에서 실행."""
from PIL import Image, ImageDraw, ImageFont
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
INK, GR, YE, RED, LG = (20, 20, 24), (150, 152, 158), (255, 216, 77), (226, 32, 32), (247, 246, 242)
O = "media/20261218-kuassembly/cand/"
W = 1500

def ctext(d, x, y, t, f, fill):
    w = d.textlength(t, font=f); d.text((x - w / 2, y), t, font=f, fill=fill)

def rich(d, x, y, ln, f, base=INK, hi=RED):
    parts = ln.split("'")
    for k, part in enumerate(parts):
        d.text((x, y), part, font=f, fill=hi if k % 2 else base); x += d.textlength(part, font=f)

# 1) 타임라인: 총회가 열리기까지
rows = [("12.10", "국회 본회의", ["조희대 대법원장 탄핵소추 가결", "헌정사 '처음' (찬성 169표)"]),
        ("12.11", "고려대 총학생회 비대위", ["'규탄' 입장문 발표", "\u2018균형의 무게추를 수호해야 할 이들에게\u2019"]),
        ("12.17", "재학생 748명 서명으로 소집", ["저녁 6시 30분 학생총회", "정족수 '2000명' 모여야 열린다"])]
H = 60 + 290 * len(rows)
im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
y = 60
for i, (tag, head, lines) in enumerate(rows):
    tw = d.textlength(tag, font=F("Black", 40))
    d.rounded_rectangle((90, y, 90 + tw + 40, y + 62), 12, fill=YE)
    d.text((110, y + 8), tag, font=F("Black", 40), fill=INK)
    d.text((90 + tw + 70, y + 6), head, font=F("ExtraBold", 46), fill=GR)
    for j, ln in enumerate(lines):
        f = F("Black", 60) if j == 0 else F("Black", 52 if ln.startswith("\u2018") else 60)
        rich(d, 90, y + 90 + j * 76, ln, f)
    y += 290
    if i < len(rows) - 1: d.line((90, y - 34, W - 90, y - 34), fill=(228, 228, 232), width=3)
im.save(O + "timeline.png")

# 2) 참석 인원 막대 (정족수 2000 선)
data = [("저녁 7:30", 707), ("8:30", 773), ("밤 11:00", 932), ("자정", 1532), ("0:30", 1700), ("새벽 1:04", 2151)]
W2, H2 = 1500, 1000
im = Image.new("RGB", (W2, H2), (255, 255, 255)); d = ImageDraw.Draw(im)
bx0, bx1, by0, by1 = 110, W2 - 80, 120, 820   # 막대 영역
mx = 2300
def yv(v): return by1 - (by1 - by0) * v / mx
n = len(data); slot = (bx1 - bx0) / n; bw = slot * 0.58
qy = yv(2000)
for k, (lab, v) in enumerate(data):
    cx = bx0 + slot * (k + 0.5)
    last = k == n - 1
    d.rounded_rectangle((cx - bw / 2, yv(v), cx + bw / 2, by1), 14, fill=RED if last else (210, 212, 218))
    ctext(d, cx, yv(v) - 66, f"{v:,}", F("Black", 52 if last else 44), RED if last else INK)
    ctext(d, cx, by1 + 22, lab, F("ExtraBold", 36), INK if last else GR)
# 정족수 선(점선)
x = bx0 - 20
while x < bx1:
    d.line((x, qy, min(x + 26, bx1), qy), fill=INK, width=5); x += 44
d.rounded_rectangle((bx0 - 20, qy - 70, bx0 + 300, qy - 14), 12, fill=YE)
d.text((bx0, qy - 64), "정족수 2,000명", font=F("Black", 38), fill=INK)
d.line((bx0 - 20, by1, bx1, by1), fill=INK, width=4)
d.rounded_rectangle((90, 900, W2 - 90, 990), 22, fill=LG)
ctext(d, W2 / 2, 918, "밤 11시 대형 강의 시험이 끝나자 사람이 몰렸다", F("ExtraBold", 46), INK)
im.save(O + "attend.png")

# 3) 표결 결과
W3, H3 = 1500, 980
im = Image.new("RGB", (W3, H3), (255, 255, 255)); d = ImageDraw.Draw(im)
ctext(d, W3 / 2, 50, "대법원장 탄핵소추 규탄 결의안 (새벽 2시 58분)", F("ExtraBold", 46), GR)
cols = [("찬성", 2166, RED), ("반대", 9, INK), ("기권", 26, GR)]
for k, (lab, v, col) in enumerate(cols):
    cx = W3 * (k * 2 + 1) / 6
    ctext(d, cx, 170, lab, F("Black", 64), INK)
    ctext(d, cx, 270, f"{v:,}", F("Black", 170 if k == 0 else 150), col)
    ctext(d, cx, 470, "명", F("ExtraBold", 50), GR)
# 비율 막대
y0 = 600; x0, x1 = 100, W3 - 100; tot = 2201
xs = x0
for lab, v, col in cols:
    w = (x1 - x0) * v / tot
    d.rectangle((xs, y0, xs + w, y0 + 70), fill={RED: RED, INK: INK, GR: (200, 202, 208)}[col]); xs += w
d.text((x0, y0 + 90), "98.4%", font=F("Black", 64), fill=RED)
d.text((x0 + 230, y0 + 108), "찬성 (투표 참여자 기준)", font=F("ExtraBold", 44), fill=INK)
d.rounded_rectangle((90, 860, W3 - 90, 960), 22, fill=LG)
ctext(d, W3 / 2, 880, "투표 참여 2,201명 · 결의는 손팻말 공개 표결", F("ExtraBold", 48), INK)
im.save(O + "vote.png")

# 4) 총회에서 나온 말 (인용 카드)
W4, H4 = 1500, 1000
im = Image.new("RGB", (W4, H4), (255, 255, 255)); d = ImageDraw.Draw(im)
d.text((90, 10), "\u201c", font=F("Black", 220), fill=YE)
q = ["권력의 한계에 관한 우리의 기준은", "'권력을 쥔 사람이 바뀐 뒤에도'", "지켜져야 한다"]
y = 190
for ln in q:
    x = 110; f = F("Black", 68)
    for k, part in enumerate(ln.split("'")):
        if k == 1:
            w = d.textlength(part, font=f); d.rectangle((x, y + 42, x + w, y + 80), fill=YE)
        d.text((x, y), part, font=f, fill=INK); x += d.textlength(part, font=f)
    y += 98
d.text((110, y + 20), "학생총회 대표 소집 요구인", font=F("ExtraBold", 42), fill=GR)
d.line((110, y + 110, W4 - 110, y + 110), fill=(228, 228, 232), width=3)
y += 150
for ln in ["\u201c마음에 들지 않는 선고를 내린다고", "탄핵을 하나\u201d"]:
    d.text((110, y), ln, font=F("Black", 62), fill=INK); y += 88
d.text((110, y + 14), "총회 찬반 토론에서 한 학생", font=F("ExtraBold", 42), fill=GR)
im.save(O + "quote.png")
print("ok")
