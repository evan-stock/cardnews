"""20261220-studentmarch 안쪽 그래픽(6번 흰 배경 상자 안 그림). 기준: 20261219-natreturn graphics.py. 저장소 루트에서 실행."""
from PIL import Image, ImageDraw, ImageFont
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
INK, GR, YE, RED, LG = (20, 20, 24), (150, 152, 158), (255, 216, 77), (226, 32, 32), (247, 246, 242)
O = "media/20261220-studentmarch/cand/"


def ctext(d, x, y, t, f, fill):
    w = d.textlength(t, font=f); d.text((x - w / 2, y), t, font=f, fill=fill)


# 1) 표결 결과 + 탄핵소추 사유 6가지
W, H = 1500, 1180
im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
votes = [("찬성", "169", True), ("반대", "4", False), ("기권", "3", False), ("무효", "4", False)]
for i, (lab, v, hi) in enumerate(votes):
    cx = 225 + i * 350
    d.rounded_rectangle((cx - 150, 50, cx + 150, 290), 24, fill=YE if hi else LG)
    ctext(d, cx, 80, lab, F("ExtraBold", 44), INK)
    ctext(d, cx, 150, v, F("Black", 104), INK)
ctext(d, W / 2, 315, "12월 10일 국회 본회의 무기명 투표 · 국민의힘 표결 불참", F("SemiBold", 38), GR)
d.line((90, 395, W - 90, 395), fill=(228, 228, 232), width=3)
d.text((100, 425), "탄핵소추 사유", font=F("Black", 54), fill=INK)
reasons = ["12·3 비상계엄 당시 사법권 수호 의무 위반",
           "이재명 대통령 공직선거법 사건 재판 절차",
           "대법관 제청권 행사 지연",
           "내란 사건 재판 절차상 문제",
           "국회 출석·증언 거부",
           "업무추진비 등 부적절한 집행 의혹"]
y = 520
for i, r in enumerate(reasons):
    d.ellipse((100, y, 164, y + 64), fill=INK)
    ctext(d, 132, y + 9, str(i + 1), F("Black", 40), (255, 255, 255))
    d.text((195, y + 4), r, font=F("ExtraBold", 48), fill=INK)
    y += 105
im.save(O + "g_reasons.png")

# 2) 공동행동 입장 + 자체 인식조사
W, H = 1500, 1080
im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
d.rounded_rectangle((90, 50, W - 90, 420), 28, fill=LG)
d.rectangle((90, 50, 104, 420), fill=YE)
d.text((150, 90), "공동행동 입장(12.20)", font=F("ExtraBold", 40), fill=GR)
for k, ln in enumerate(["“더불어민주당 등 집권 세력이 주도한 탄핵으로,",
                        "재판 결과에 불복해 사법부에 가한 정치 보복”"]):
    d.text((150, 175 + k * 90), ln, font=F("Black", 58), fill=INK)
d.text((100, 480), "공동행동 자체 인식조사", font=F("Black", 52), fill=INK)
d.text((100, 555), "12월 17~19일 · 각 대학 총학생회 통해 · 응답 1만3803건", font=F("SemiBold", 38), fill=GR)
rows = [("반대", 94.78), ("찬성", 3.69), ("판단 유보", 1.54)]
y = 650; bx0, bx1 = 330, 1200
for i, (lab, v) in enumerate(rows):
    d.text((100, y + 14), lab, font=F("ExtraBold", 46), fill=INK)
    d.rounded_rectangle((bx0, y, bx1, y + 80), 14, fill=LG)
    w = max(16, (bx1 - bx0) * v / 100)
    d.rounded_rectangle((bx0, y, bx0 + w, y + 80), 14, fill=YE if i == 0 else (200, 200, 206))
    d.text((bx1 + 30, y + 8), f"{v}%", font=F("Black", 58), fill=INK)
    y += 125
im.save(O + "g_claim.png")

# 3) 23일 행진 경로
W, H = 1500, 1080
im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
d.rectangle((0, 470, W, 600), fill=(214, 230, 244))
ctext(d, 1280, 515, "한강", F("ExtraBold", 40), (110, 140, 170))
d.rectangle((560, 470, 660, 600), fill=(205, 205, 210))
ctext(d, 470, 610, "서강대교", F("ExtraBold", 42), INK)
pts = [(330, 290), (610, 290), (610, 780), (1010, 780)]
for a, b in zip(pts, pts[1:]):
    d.line((a, b), fill=RED, width=16)
d.polygon([(1010, 750), (1060, 780), (1010, 810)], fill=RED)
for (cx, cy), name, sub in (((330, 290), "신촌", "오후 5시 총궐기대회"), ((1160, 780), "국회", "여의도")):
    d.ellipse((cx - 70, cy - 70, cx + 70, cy + 70), fill=YE, outline=INK, width=6)
    ctext(d, cx, cy - 34, name, F("Black", 54), INK)
    ctext(d, cx, cy + 90, sub, F("ExtraBold", 42), INK)
ctext(d, 780, 160, "북쪽(마포·서대문)", F("SemiBold", 34), GR)
ctext(d, 780, 900, "남쪽(영등포·여의도)", F("SemiBold", 34), GR)
d.rounded_rectangle((90, 970, W - 90, 1060), 22, fill=LG)
ctext(d, W / 2, 990, "12월 23일(수) · 주최 측 예상 5000명가량", F("ExtraBold", 46), INK)
im.save(O + "g_route.png")
print("ok")
