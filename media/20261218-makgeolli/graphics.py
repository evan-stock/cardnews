"""20261218-makgeolli 안쪽 그래픽 (6번 흰 배경 상자 안). 참고: 20261218-kuassembly/graphics.py. 저장소 루트에서 실행.
avatar: cand/avatar.png 가 있으면 X 글 카드 프로필에 씀(경주시의회 공식 사진)."""
import os
from PIL import Image, ImageDraw, ImageFont, ImageOps
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
INK, GR, YE, RED, LG = (20, 20, 24), (150, 152, 158), (255, 216, 77), (226, 32, 32), (247, 246, 242)
O = "media/20261218-makgeolli/cand/"
W = 1500

def ctext(d, x, y, t, f, fill):
    w = d.textlength(t, font=f); d.text((x - w / 2, y), t, font=f, fill=fill)

def rich(d, x, y, ln, f, base=INK, hi=RED, marker=False):
    parts = ln.split("'")
    for k, part in enumerate(parts):
        w = d.textlength(part, font=f)
        if k % 2 and marker:
            d.rectangle((x, y + f.size * 0.62, x + w, y + f.size * 1.12), fill=YE)
            d.text((x, y), part, font=f, fill=base)
        else:
            d.text((x, y), part, font=f, fill=hi if k % 2 else base)
        x += w

# 1) 삭제된 X 글 (원문 그대로, 원글은 지워져 보도 인용으로 재구성)
body = ["정족수 2000명을 모으고자", "함박스테이크, 싸이버거, 와퍼, 샌드위치", "식사 '1300인분'을 준비한 것은",
        "\u2018고무신 선거\u2019와 \u2018막걸리 선거\u2019를", "보는 것 같다"]
H = 300 + 100 * len(body) + 60
im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
ax, ay, ar = 90, 70, 130
if os.path.exists(O + "avatar.png"):
    av = ImageOps.fit(Image.open(O + "avatar.png").convert("RGB"), (ar, ar), centering=(0.5, 0.25))
    m = Image.new("L", (ar, ar), 0); ImageDraw.Draw(m).ellipse((0, 0, ar, ar), fill=255)
    im.paste(av, (ax, ay), m)
else:
    d.ellipse((ax, ay, ax + ar, ay + ar), fill=(225, 226, 230))
    ctext(d, ax + ar / 2, ay + 30, "김", F("Black", 64), (120, 122, 128))
d.text((ax + ar + 34, ay + 8), "김경주", font=F("Black", 58), fill=INK)
d.text((ax + ar + 34, ay + 80), "더불어민주당 경주시의원 · SNS 게시글", font=F("Medium", 40), fill=GR)
d.text((W - 90 - d.textlength("삭제됨", font=F("ExtraBold", 44)), ay + 14), "삭제됨", font=F("ExtraBold", 44), fill=RED)
y = 270
for ln in body:
    rich(d, 90, y, ln, F("ExtraBold", 64), marker=False); y += 100
d.text((90, y + 10), "12월 17일 밤 10시쯤", font=F("Medium", 38), fill=GR)
im.save(O + "post.png")

# 2) 그가 본 것 vs 실제로 나온 것
W2, H2 = 1500, 900
im = Image.new("RGB", (W2, H2), (255, 255, 255)); d = ImageDraw.Draw(im)
L, Rx = W2 * 0.25, W2 * 0.75
ctext(d, L, 70, "시의원 눈에는", F("SemiBold", 52), GR)
ctext(d, L, 200, "표 사는", F("Black", 84), INK)
ctext(d, L, 310, "'막걸리 선거'".replace("'", ""), F("Black", 92), RED)
ctext(d, L, 480, "옛날 고무신·막걸리 돌리고", F("ExtraBold", 46), INK)
ctext(d, L, 550, "표 받던 금품 선거", F("ExtraBold", 46), INK)
d.line((W2 / 2, 70, W2 / 2, 650), fill=(225, 225, 228), width=4)
ctext(d, Rx, 70, "실제로 나온 건", F("SemiBold", 52), GR)
d.rectangle((Rx - 230, 260, Rx + 230, 312), fill=YE)
ctext(d, Rx, 200, "식사·간식", F("Black", 92), INK)
ctext(d, Rx, 310, "핫팩", F("Black", 92), INK)
ctext(d, Rx, 480, "졸업생 후원금 등으로", F("ExtraBold", 46), INK)
ctext(d, Rx, 550, "비대위가 준비", F("ExtraBold", 46), INK)
d.rounded_rectangle((90, 700, W2 - 90, 830), 24, fill=LG)
ctext(d, W2 / 2, 732, "저녁 6시 반부터 새벽 3시 반까지, 야외 총회", F("ExtraBold", 52), INK)
im.save(O + "versus.png")

# 3) 그날 밤 숫자
W4, H4 = 1500, 980
im = Image.new("RGB", (W4, H4), (255, 255, 255)); d = ImageDraw.Draw(im)
stats = [("9시간", "광장에서 열린 총회", "17일 저녁 6시 30분 → 18일 새벽 3시 30분쯤"),
         ("2,151명", "새벽 1시 4분 정족수 넘겨 개의", "기말고사 기간, 광장에서 공부하며 대기"),
         ("새벽 3시", "결의안 가결 직전", "지하철·버스가 끊긴 시간")]
fn = F("Black", 132)
nx = 100 + max(d.textlength(s[0], font=fn) for s in stats) + 60
y = 70
for i, (num, lab, sub) in enumerate(stats):
    d.text((100, y), num, font=fn, fill=RED if i == 2 else INK)
    d.text((nx, y + 22), lab, font=F("Black", 56), fill=INK)
    d.text((nx, y + 104), sub, font=F("SemiBold", 40), fill=GR)
    y += 300
    if i < 2: d.line((100, y - 44, W4 - 100, y - 44), fill=(228, 228, 232), width=3)
im.save(O + "night.png")

# 4) 그 뒤에 쓴 글 + 삭제 이유 (인용 두 개)
W5, H5 = 1500, 1000
im = Image.new("RGB", (W5, H5), (255, 255, 255)); d = ImageDraw.Draw(im)
d.text((90, 10), "\u201c", font=F("Black", 200), fill=YE)
q = ["\u2018고려대학교 비상대책위원장", "'독재체제'\u2019를 수립하고자 하는", "반민주적 결정"]
y = 190
for ln in q:
    rich(d, 110, y, ln, F("Black", 64), marker=True); y += 92
d.text((110, y + 14), "18일 새벽 SNS에 올린 글 (학생총회를 두고)", font=F("SemiBold", 38), fill=GR)
y += 110
d.line((110, y, W5 - 110, y), fill=(228, 228, 232), width=3); y += 50
d.text((110, y), "첫 글을 지운 이유를 묻자", font=F("SemiBold", 40), fill=GR); y += 70
for ln in ["\u201c대자보 논란 등 다른 부분에", "초점을 맞추기 위해서\u201d"]:
    d.text((110, y), ln, font=F("Black", 62), fill=INK); y += 88
im.save(O + "after.png")

# 5) 닷새 전 한동훈 설전 (학생 실명 공개)
W6, H6 = 1500, 980
im = Image.new("RGB", (W6, H6), (255, 255, 255)); d = ImageDraw.Draw(im)
def card(x0, x1, tag, tagc, who, lines):
    d.rounded_rectangle((x0, 120, x1, 720), 28, fill=LG)
    cx = (x0 + x1) / 2
    ft = F("Black", 40); tw = d.textlength(tag, font=ft)
    d.rounded_rectangle((cx - tw / 2 - 24, 80, cx + tw / 2 + 24, 150), 14, fill=tagc)
    d.text((cx - tw / 2, 91), tag, font=ft, fill=INK if tagc == YE else (255, 255, 255))
    ctext(d, cx, 200, who, F("SemiBold", 40), GR)
    yy = 290
    for ln in lines:
        ctext(d, cx, yy, ln, F("Black", 54), INK); yy += 78
card(70, 730, "12.11 김경주", RED, "탄핵 비판 대학생 성명 공유하며", ["\u201c대통령의 안타까운", "가정사를 희화화하며", "이용하시는군요\u201d"])
card(770, 1430, "한동훈 의원", YE, "다음 날 SNS에서", ["\u201c지금이 학생", "실명공격하며 대통령한테", "아첨할 때입니까\u201d"])
d.rounded_rectangle((90, 790, W6 - 90, 920), 24, fill=LG)
ctext(d, W6 / 2, 822, "김 의원 반박 \u201c한동훈씨보단 내가 낫지 않겠나\u201d", F("ExtraBold", 50), INK)
im.save(O + "hanvs.png")

# 6) 하루 전 당 지도부 사과 (전용기 최고위원)
W7, H7 = 1500, 880
im = Image.new("RGB", (W7, H7), (255, 255, 255)); d = ImageDraw.Draw(im)
d.text((90, 10), "\u201c", font=F("Black", 200), fill=YE)
y = 190
for ln in ["대학생은 설득의 대상이 아닌", "응답의 대상이었어야 한다", "'가르치려 들기 전에 들었어야' 했고", "따지기 전에 답했어야 했다"]:
    rich(d, 110, y, ln, F("Black", 62), marker=True); y += 90
d.line((110, y + 30, 400, y + 30), fill=INK, width=4)
d.text((110, y + 60), "전용기 더불어민주당 최고위원 (12.16)", font=F("ExtraBold", 44), fill=INK)
d.text((110, y + 124), "대학가 시국선언 폄훼 발언 논란에 사과하며", font=F("SemiBold", 40), fill=GR)
im.save(O + "apology.png")
print("ok")

# 7) 다음 날 한동훈 비판 → 김 의원 반박 (천지일보 2026.12.12 보도 원문 그대로, 사용자 요청으로 6장에서 분리)
W8, H8 = 1500, 1130
im = Image.new("RGB", (W8, H8), (255, 255, 255)); d = ImageDraw.Draw(im)
def vcard(y0, y1, tag, tagc, who, lines):
    d.rounded_rectangle((70, y0, W8 - 70, y1), 28, fill=LG)
    ft = F("Black", 40); tw = d.textlength(tag, font=ft)
    d.rounded_rectangle((120, y0 - 36, 120 + tw + 48, y0 + 34), 14, fill=tagc)
    d.text((144, y0 - 25), tag, font=ft, fill=INK if tagc == YE else (255, 255, 255))
    d.text((120 + tw + 76, y0 - 18), who, font=F("SemiBold", 40), fill=GR)
    yy = y0 + 80
    for ln in lines:
        d.text((130, yy), ln, font=F("Black", 58), fill=INK); yy += 84
vcard(70, 560, "한동훈 의원", YE, "12.12 SNS",
      ["\u201c안타까운 가정사는 개뿔,", "이 대통령이 안 한 말도 아니고,", "지금이 학생 실명공격하며", "대통령한테 아첨할 때입니까\u201d"])
vcard(680, 1090, "김경주 의원", RED, "같은 날 SNS 반박",
      ["\u201c윤석열 대통령의 밑에서", "법무부 장관으로 아첨하였던 것보다는", "제가 낫지 않겠습니까\u201d"])
im.save(O + "hanreply.png")
