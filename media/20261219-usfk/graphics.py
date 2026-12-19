"""20261219-usfk 안쪽 그래픽 (6번 흰 배경 상자 안 그림). 틀은 20261217-spy8y graphics.py 복사."""
from PIL import Image, ImageDraw, ImageFont
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
INK, GR, YE, RED, LG = (20, 20, 24), (150, 152, 158), (255, 216, 77), (226, 32, 32), (247, 246, 242)
O = "media/20261219-usfk/cand/"
W = 1500

def ctext(d, x, y, t, f, fill):
    w = d.textlength(t, font=f); d.text((x - w / 2, y), t, font=f, fill=fill)

def rich(d, x, y, ln, f, hi=RED):
    """'강조' 부분만 빨강"""
    for k, part in enumerate(ln.split("'")):
        d.text((x, y), part, font=f, fill=hi if k % 2 else INK); x += d.textlength(part, font=f)

# 1) 트럼프가 실제로 한 말 (타임라인 양식, 번호 꼬리표)
rows = [("1", "한국을 두고", ["“오랫동안 미국으로부터 '공짜 군사 지원'을", "받고 막대한 적자를 안겨주고 있다”"]),
        ("2", "적자와 주한미군을 묶어", ["“900억 달러 적자에", "군대까지 우리가 돌보고 있다”"]),
        ("3", "그리고 꺼낸 말", ["“그렇게 하지 못한다면", "우리는 '철수해야 할 것'”"])]
H = 60 + 290 * len(rows)
im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
y = 60
for i, (tag, head, lines) in enumerate(rows):
    tw = d.textlength(tag, font=F("Black", 40))
    d.rounded_rectangle((90, y, 90 + tw + 40, y + 62), 12, fill=YE)
    d.text((110, y + 8), tag, font=F("Black", 40), fill=INK)
    d.text((90 + tw + 70, y + 6), head, font=F("ExtraBold", 46), fill=GR)
    for j, ln in enumerate(lines):
        rich(d, 90, y + 90 + j * 76, ln, F("Black", 58))
    y += 290
    if i < len(rows) - 1: d.line((90, y - 34, W - 90, y - 34), fill=(228, 228, 232), width=3)
im.save(O + "g_quotes.png")

# 2) 트럼프 말 vs 실제 (표)
W2, H2 = 1500, 900
im = Image.new("RGB", (W2, H2), (255, 255, 255)); d = ImageDraw.Draw(im)
cx = [W2 * 0.20, W2 * 0.52, W2 * 0.83]
for x, t in zip(cx, ["", "트럼프 말", "실제 자료"]):
    ctext(d, x, 60, t, F("SemiBold", 50), GR)
rowsv = [("주한미군", "4만5천 명", "2만8,500명", "공식 규모"),
         ("대한 적자", "900억 달러", "817억 달러", "올해 1~10월 · 미 인구조사국")]
y = 170
for lab, a, b, note in rowsv:
    d.rounded_rectangle((60, y, W2 - 60, y + 270), 28, fill=LG)
    ctext(d, cx[0], y + 100, lab, F("Black", 58), INK)
    ctext(d, cx[1], y + 85, a, F("Black", 82), INK)
    w = d.textlength(b, font=F("Black", 82))
    d.rectangle((cx[2] - w / 2, y + 140, cx[2] + w / 2, y + 180), fill=YE)
    ctext(d, cx[2], y + 85, b, F("Black", 82), INK)
    ctext(d, cx[2], y + 200, note, F("SemiBold", 32), GR)
    y += 310
ctext(d, W2 / 2, y + 25, "병력은 1.6배 부풀린 숫자", F("ExtraBold", 54), RED)
im.save(O + "g_check.png")

# 3) 한국이 내는 돈 (숫자 양식)
W4, H4 = 1500, 980
im = Image.new("RGB", (W4, H4), (255, 255, 255)); d = ImageDraw.Draw(im)
stats = [("1조5,192억", "올해 방위비 분담금", "작년보다 8.3% 늘어"),
         ("3,500억$", "한국의 대미 투자 약속", "알래스카 LNG에도 500억$ 이상"),
         ("3.5%", "국방비 목표(GDP 대비)", "트럼프가 요구한 수준")]
y = 60
fn = F("Black", 120)
nw = max(d.textlength(s[0], font=fn) for s in stats)
for i, (num, lab, sub) in enumerate(stats):
    d.text((90, y + 10), num, font=fn, fill=RED if i == 0 else INK)
    nx = 90 + nw + 50
    d.text((nx, y + 30), lab, font=F("Black", 54), fill=INK)
    d.text((nx, y + 108), sub, font=F("SemiBold", 40), fill=GR)
    y += 300
    if i < 2: d.line((90, y - 40, W4 - 90, y - 40), fill=(228, 228, 232), width=3)
im.save(O + "g_pay.png")

# 4) 같은 자리에서 나온 말 (versus: 이 대통령 vs 트럼프)
W5, H5 = 1500, 980
im = Image.new("RGB", (W5, H5), (255, 255, 255)); d = ImageDraw.Draw(im)
def card(x0, x1, tag, tagc, when, lines):
    d.rounded_rectangle((x0, 110, x1, 830), 28, fill=LG)
    cx = (x0 + x1) / 2
    ft = F("Black", 40); tw = d.textlength(tag, font=ft)
    d.rounded_rectangle((cx - tw / 2 - 24, 60, cx + tw / 2 + 24, 130), 14, fill=tagc)
    d.text((cx - tw / 2, 71), tag, font=ft, fill=INK if tagc == YE else (255, 255, 255))
    ctext(d, cx, 185, when, F("SemiBold", 40), GR)
    yy = 280
    for ln in lines:
        f = F("Black", 56)
        parts = ln.split("'"); tw = sum(d.textlength(p, font=f) for p in parts); x = cx - tw / 2
        for k, p in enumerate(parts):
            if k % 2:
                w = d.textlength(p, font=f); d.rectangle((x, yy + 36, x + w, yy + 68), fill=YE)
            d.text((x, yy), p, font=f, fill=INK); x += d.textlength(p, font=f)
        yy += 82
card(70, 730, "이 대통령", YE, "회담 모두발언", ["“대통령님의", "정말 '위대한 리더십'으로", "미국 경제가", "다시 살아나", "정말로 반갑다”"])
card(770, 1430, "트럼프", RED, "취재진 문답", ["“해결책을", "마련하기 바란다", "그러지 못하면", "우리는", "'떠나야 할 것'”"])
d.rounded_rectangle((70, 870, W5 - 70, 960), 24, fill=LG)
ctext(d, W5 / 2, 888, "이 대통령 답: “모든 국가는 자기 방어를 스스로 책임져야”", F("ExtraBold", 44), INK)
im.save(O + "g_sameday.png")

# 5) 외신 반응 (보도 목록)
rowsf = [("AP", ["“첫 임기 때부터 해온 위협이지만", "이번엔 '더욱 노골적'이었다”"]),
         ("로이터", ["“핵심 동맹국 한국에 대한", "'압박 수위를 높였다'”"]),
         ("뉴욕타임스", ["“첫 임기 때 동맹을 '뒤집는 듯한'", "순간들을 떠올리게 했다”"])]
H = 60 + 290 * len(rowsf)
im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
y = 60
for i, (tag, lines) in enumerate(rowsf):
    tw = d.textlength(tag, font=F("Black", 40))
    d.rounded_rectangle((90, y, 90 + tw + 40, y + 62), 12, fill=YE)
    d.text((110, y + 8), tag, font=F("Black", 40), fill=INK)
    for j, ln in enumerate(lines):
        rich(d, 90, y + 90 + j * 76, ln, F("Black", 58))
    y += 290
    if i < len(rowsf) - 1: d.line((90, y - 34, W - 90, y - 34), fill=(228, 228, 232), width=3)
im.save(O + "g_foreign.png")

# 2장 사진: 트럼프가 이 대통령 쪽으로 손짓하는 장면
Image.open(O + "press05.jpg").save(O + "p_summit.jpg", quality=95)
print("ok")
