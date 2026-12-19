"""20261220-punch 안쪽 그래픽 (6번 흰 배경 상자 안 그림). 양식: 20261217-spy8y graphics.py."""
from PIL import Image, ImageDraw, ImageFont
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
INK, GR, YE, RED, LG = (20, 20, 24), (150, 152, 158), (255, 216, 77), (226, 32, 32), (247, 246, 242)
O = "media/20261220-punch/cand/"
W = 1500

def ctext(d, x, y, t, f, fill):
    w = d.textlength(t, font=f); d.text((x - w / 2, y), t, font=f, fill=fill)

def redline(d, x, y, ln, f):
    parts = ln.split("'")
    for k, part in enumerate(parts):
        d.text((x, y), part, font=f, fill=RED if k % 2 else INK); x += d.textlength(part, font=f)

# 1) 타임라인
rows = [("12월 9일", "식욕 없고 설사 시작", ["무리에서 떼어내 격리", "똥에서 기생충 '발란티디움' 검출"]),
        ("12월 10일", "구충제·수액·영양제", ["X선·초음파 검사", "밤에 사육사 확인 뒤 '퇴근'"]),
        ("12월 11일", "새벽, 숨·맥박 급격히 약해져", ["기관 삽관·심장 약물에도", "낮 12시 10분 '사망'"])]
H = 60 + 290 * len(rows)
im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
y = 60
for i, (tag, head, lines) in enumerate(rows):
    tw = d.textlength(tag, font=F("Black", 40))
    d.rounded_rectangle((90, y, 90 + tw + 40, y + 62), 12, fill=YE)
    d.text((110, y + 8), tag, font=F("Black", 40), fill=INK)
    d.text((90 + tw + 70, y + 6), head, font=F("ExtraBold", 46), fill=GR)
    for j, ln in enumerate(lines):
        redline(d, 90, y + 90 + j * 76, ln, F("Black", 60))
    y += 290
    if i < len(rows) - 1: d.line((90, y - 34, W - 90, y - 34), fill=(228, 228, 232), width=3)
im.save(O + "timeline.png")

# 2) 온라인 주장 인용
W5, H5 = 1500, 860
im = Image.new("RGB", (W5, H5), (255, 255, 255)); d = ImageDraw.Draw(im)
d.text((90, 20), "“", font=F("Black", 220), fill=YE)
q = ["펀치의 사인은 '똥'이다", "발란티디움은 똥을 입으로", "먹어야만 감염된다", "동물원도 '똥 먹고 죽었다'고밖에 못 한다"]
y = 200
for n, ln in enumerate(q):
    x = 110; f = F("Black", 72 if n == 0 else 58)
    for k, part in enumerate(ln.split("'")):
        if k == 1:
            w = d.textlength(part, font=f); d.rectangle((x, y + 42, x + w, y + 80), fill=YE)
        d.text((x, y), part, font=f, fill=INK); x += d.textlength(part, font=f)
    y += 110 if n == 0 else 88
d.line((110, y + 30, 400, y + 30), fill=INK, width=4)
d.text((110, y + 60), "일본 누리꾼 글 (12.19, 일본어 번역)", font=F("ExtraBold", 44), fill=INK)
im.save(O + "claim.png")

# 3) 주장 vs 실제 (versus)
W2, H2 = 1500, 900
im = Image.new("RGB", (W2, H2), (255, 255, 255)); d = ImageDraw.Draw(im)
L, Rx = W2 * 0.25, W2 * 0.75
ctext(d, L, 70, "온라인 주장", F("SemiBold", 52), GR)
ctext(d, L, 210, "똥을 먹어야만", F("Black", 84), INK)
d.rectangle((L - 150, 375, L + 150, 425), fill=YE)
ctext(d, L, 340, "감염", F("Black", 92), INK)
ctext(d, L, 540, "“똥 먹고 죽었다”", F("ExtraBold", 52), INK)
d.line((W2 / 2, 70, W2 / 2, 680), fill=(225, 225, 228), width=4)
ctext(d, Rx, 70, "미국 CDC 설명", F("SemiBold", 52), GR)
ctext(d, Rx, 210, "분변-구강 경로", F("Black", 84), INK)
ctext(d, Rx, 340, "똥 묻은 먹이·물", F("Black", 84), RED)
ctext(d, Rx, 540, "“위생이 나쁘면 위험”", F("ExtraBold", 52), INK)
d.rounded_rectangle((90, 720, W2 - 90, 850), 24, fill=LG)
ctext(d, W2 / 2, 752, "사인은 아직 미확정, 병리 결과는 약 '한 달' 뒤", F("ExtraBold", 54), INK)
im.save(O + "versus.png")

# 4) 숫자
W4, H4 = 1500, 980
im = Image.new("RGB", (W4, H4), (255, 255, 255)); d = ImageDraw.Draw(im)
stats = [("16개월", "펀치가 산 시간", "2025년 7월 26일생, 어미가 키우지 않아 인공 포육"),
         ("3일", "설사 시작부터 사망까지", "12월 9일 증상 → 11일 낮 사망"),
         ("0명", "마지막 밤 곁에 있던 사람", "10일 밤 사육사 확인 뒤 퇴근, 새벽에 발견")]
y = 60
fn = F("Black", 140)
nx = 100 + max(d.textlength(s[0], font=fn) for s in stats) + 60
for i, (num, lab, sub) in enumerate(stats):
    d.text((100, y), num, font=fn, fill=RED if i == 2 else INK)
    d.text((nx, y + 30), lab, font=F("Black", 58), fill=INK)
    d.text((nx, y + 115), sub, font=F("SemiBold", 34), fill=GR)
    y += 300
    if i < 2: d.line((100, y - 40, W4 - 100, y - 40), fill=(228, 228, 232), width=3)
im.save(O + "numbers.png")

# 5) 서명운동 둘
W3, H3 = 1500, 860
im = Image.new("RGB", (W3, H3), (255, 255, 255)); d = ImageDraw.Draw(im)
def card(x0, x1, tag, tagc, l1, l2, num):
    d.rounded_rectangle((x0, 140, x1, 640), 28, fill=LG)
    cx = (x0 + x1) / 2
    ft = F("Black", 40); tw = d.textlength(tag, font=ft)
    d.rounded_rectangle((cx - tw / 2 - 24, 90, cx + tw / 2 + 24, 160), 14, fill=tagc)
    d.text((cx - tw / 2, 101), tag, font=ft, fill=INK if tagc == YE else (255, 255, 255))
    ctext(d, cx, 220, l1, F("Black", 62), INK)
    ctext(d, cx, 300, l2, F("SemiBold", 42), GR)
    ctext(d, cx, 420, num, F("Black", 120), RED if tagc == RED else INK)
card(80, 720, "비판 서명 (12.13~)", RED, "“동물원은 설명하라”", "24시간 감시·치료 있었다면", "2,108명")
card(780, 1420, "응원 서명 (12.16~)", YE, "“사육사들을 지키자”", "지나친 항의·비방 멈춰야", "5,250명")
d.rounded_rectangle((90, 710, W3 - 90, 820), 24, fill=LG)
ctext(d, W3 / 2, 734, "12월 17일 저녁 기준, 체인지닷오그", F("ExtraBold", 52), INK)
im.save(O + "petition.png")
print("ok")
