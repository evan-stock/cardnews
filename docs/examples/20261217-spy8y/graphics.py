"""20261217-spy8y 안쪽 그래픽 4장 (6번 흰 배경 상자 안에 넣는 그림). 참고: 20261217-dawnban headlines.py·versus.py."""
from PIL import Image, ImageDraw, ImageFont
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
INK, GR, YE, RED, LG = (20, 20, 24), (150, 152, 158), (255, 216, 77), (226, 32, 32), (247, 246, 242)
O = "media/20261217-spy8y/cand/"
W = 1500

def ctext(d, x, y, t, f, fill):
    w = d.textlength(t, font=f); d.text((x - w / 2, y), t, font=f, fill=fill)

# 1) 타임라인 (headlines 양식)
rows = [("2016", "삼성전자 20년 근무 엔지니어", ["중국 반도체 회사 CXMT로 이직", "기술 유출 정황 '국정원에 제보'"]),
        ("2023.12", "중국 국가안전국에 연행", ["호텔에 갇혀 5개월 조사", "이후 정식 체포·기소"]),
        ("2026.12.16", "중국 허페이 법원 1심", ["간첩죄 '징역 8년'", "벌금 10만 위안(약 2천만 원)"])]
H = 60 + 290 * len(rows)
im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
y = 60
for i, (tag, head, lines) in enumerate(rows):
    tw = d.textlength(tag, font=F("Black", 40))
    d.rounded_rectangle((90, y, 90 + tw + 40, y + 62), 12, fill=YE)
    d.text((110, y + 8), tag, font=F("Black", 40), fill=INK)
    d.text((90 + tw + 70, y + 6), head, font=F("ExtraBold", 46), fill=GR)
    for j, ln in enumerate(lines):
        if "'" in ln:  # '강조' 부분 빨강
            a, b, c = ln.split("'")
            x = 90; f = F("Black", 60)
            for part, col in ((a, INK), (b, RED), (c, INK)):
                d.text((x, y + 90 + j * 76), part, font=f, fill=col); x += d.textlength(part, font=f)
        else:
            d.text((90, y + 90 + j * 76), ln, font=F("Black", 60), fill=INK)
    y += 290
    if i < len(rows) - 1: d.line((90, y - 34, W - 90, y - 34), fill=(228, 228, 232), width=3)
im.save(O + "timeline.png")

# 2) 판결 vs 가족 (versus 양식)
W2, H2 = 1500, 900
im = Image.new("RGB", (W2, H2), (255, 255, 255)); d = ImageDraw.Draw(im)
L, Rx = W2 * 0.25, W2 * 0.75
ctext(d, L, 70, "중국 법원 판결", F("SemiBold", 52), GR)
d.rectangle((L - 250, 290, L + 250, 345), fill=YE)
ctext(d, L, 230, "CXMT 조직도", F("Black", 92), INK)
ctext(d, L, 360, "직원 명단 일부", F("Black", 80), INK)
ctext(d, L, 500, "↓", F("Black", 80), RED)
ctext(d, L, 610, "“한국 정보요원에 넘겼다”", F("ExtraBold", 50), INK)
d.line((W2 / 2, 70, W2 / 2, 680), fill=(225, 225, 228), width=4)
ctext(d, Rx, 70, "가족 입장", F("SemiBold", 52), GR)
ctext(d, Rx, 230, "핵심 기밀", F("Black", 100), INK)
ctext(d, Rx, 360, "접근 못 했다", F("Black", 92), INK)
d.line((Rx - 250, 520, Rx + 250, 520), fill=(225, 225, 228), width=3)
ctext(d, Rx, 610, "“평범한 관리자였다”", F("ExtraBold", 50), INK)
d.rounded_rectangle((90, 730, W2 - 90, 860), 24, fill=LG)
ctext(d, W2 / 2, 762, "판결이 꼽은 건 '기술'이 아니라 조직도·명단", F("ExtraBold", 54), INK)
im.save(O + "versus.png")

# 3) 사흘 뒤 (D-day → D+3)
W3, H3 = 1500, 860
im = Image.new("RGB", (W3, H3), (255, 255, 255)); d = ImageDraw.Draw(im)
def card(x0, x1, tag, tagc, l1, l2, l3):
    d.rounded_rectangle((x0, 140, x1, 640), 28, fill=LG)
    cx = (x0 + x1) / 2
    ft = F("Black", 40); tw = d.textlength(tag, font=ft)
    d.rounded_rectangle((cx - tw / 2 - 24, 90, cx + tw / 2 + 24, 160), 14, fill=tagc)
    d.text((cx - tw / 2, 101), tag, font=ft, fill=INK if tagc == YE else (255, 255, 255))
    ctext(d, cx, 230, l1, F("SemiBold", 46), GR)
    ctext(d, cx, 330, l2, F("Black", 70), INK)
    ctext(d, cx, 430, l3, F("Black", 70), INK)
card(80, 650, "한국", YE, "검찰, CXMT 유출 혐의", "삼성 전부장", "구속")
card(850, 1420, "중국", RED, "국가안전국", "제보자 남 씨", "연행")
d.polygon([(680, 360), (790, 360), (790, 320), (830, 390), (790, 460), (790, 420), (680, 420)], fill=RED)
ctext(d, 755, 480, "사흘 뒤", F("Black", 48), RED)
d.rounded_rectangle((90, 710, W3 - 90, 820), 24, fill=LG)
ctext(d, W3 / 2, 734, "2023년 12월, 같은 회사 기술 유출 사건", F("ExtraBold", 52), INK)
im.save(O + "sahul.png")

# 4) 숫자 (갇혀 지낸 3년)
W4, H4 = 1500, 980
im = Image.new("RGB", (W4, H4), (255, 255, 255)); d = ImageDraw.Draw(im)
stats = [("3년", "중국에 갇혀 지낸 시간", "2023년 12월 연행 → 지금"),
         ("13년", "검찰 구형", "법원은 징역 8년 선고"),
         ("0번", "아내 장례식 참석", "일시 석방 요청, 중국 받아들이지 않아")]
y = 60
for i, (num, lab, sub) in enumerate(stats):
    fn = F("Black", 150)
    d.text((100, y), num, font=fn, fill=RED if i == 2 else INK)
    nx = 100 + max(d.textlength(s[0], font=fn) for s in stats) + 60
    d.text((nx, y + 30), lab, font=F("Black", 62), fill=INK)
    d.text((nx, y + 118), sub, font=F("SemiBold", 42), fill=GR)
    y += 300
    if i < 2: d.line((100, y - 40, W4 - 100, y - 40), fill=(228, 228, 232), width=3)
im.save(O + "numbers.png")

# 5) 나경원 인용 카드
W5, H5 = 1500, 900
im = Image.new("RGB", (W5, H5), (255, 255, 255)); d = ImageDraw.Draw(im)
d.text((90, 20), "“", font=F("Black", 220), fill=YE)
q = ["국가를 믿고 국익을 지킨 대가가", "한 가정의 처참한 붕괴와", "'징역 8년'이라는 참담한 비극으로", "돌아왔다"]
y = 200
for ln in q:
    x = 110; f = F("Black", 66)
    parts = ln.split("'")
    for k, part in enumerate(parts):
        if k == 1:
            w = d.textlength(part, font=f); d.rectangle((x, y + 40, x + w, y + 78), fill=YE)
        d.text((x, y), part, font=f, fill=INK); x += d.textlength(part, font=f)
    y += 96
d.line((110, y + 30, 400, y + 30), fill=INK, width=4)
d.text((110, y + 60), "나경원 국민의힘 의원 (12.17 SNS)", font=F("ExtraBold", 44), fill=INK)
d.text((110, y + 124), "영사 면담 26번에도 석방 성과 없어", font=F("SemiBold", 40), fill=GR)
im.save(O + "quote.png")
print("ok")
