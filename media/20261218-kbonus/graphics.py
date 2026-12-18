"""20261218-kbonus 안쪽 그래픽(6번 흰 배경 상자 안) + 조국 사진·페이스북 캡처 손질. 저장소 루트에서 실행.
참고 게시물: bythepulse '조국도 비판하는 민주당'(2026.12.18) 장 구성(표지 조국 + 캡처 카드 → 구상 설명 → 조국 비판)."""
from PIL import Image, ImageDraw, ImageFont
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
INK, GR, YE, RED, LG = (20, 20, 24), (150, 152, 158), (255, 216, 77), (226, 32, 32), (247, 246, 242)
O = "media/20261218-kbonus/cand/"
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

# 0) 조국 사진: 브라우저 두 조각을 이어 붙임(오마이뉴스 게재 사진, 11.29 창당 1000일 기념식)
t1 = Image.open(O + "cho_t1.jpg").crop((0, 0, 1118, 900))
t2 = Image.open(O + "cho_t2.jpg").crop((0, 340, 1118, 789))
ph = Image.new("RGB", (1118, 900 + t2.height)); ph.paste(t1, (0, 0)); ph.paste(t2, (0, 900))
ph.save(O + "cho_photo.jpg", quality=95)

# 0-1) 조국 페이스북 캡처: 머리(사진·이름) + 제목 / 머리 + '과반 의석' 문단
fh = Image.open(O + "fb_head.jpg").convert("RGB")
head = fh.crop((20, 28, 1060, 150)); title = fh.crop((20, 160, 1060, 272))
def stack(parts, gap=14, pad=24):
    w = max(p.width for p in parts); h = sum(p.height for p in parts) + gap * (len(parts) - 1) + 2 * pad
    c = Image.new("RGB", (w, h), (255, 255, 255)); y = pad
    for p in parts: c.paste(p, (0, y)); y += p.height + gap
    return c
stack([head, title]).save(O + "fb_cover.png")
pw = Image.open(O + "fb_power.jpg").convert("RGB").crop((20, 300, 1060, 530))
stack([head, pw]).save(O + "fb_power_card.png")

# 1) 김민석 대표 12.14 최고위 발언(원문 그대로)
H1 = 900
im = Image.new("RGB", (W, H1), (255, 255, 255)); d = ImageDraw.Draw(im)
d.text((90, 10), "\u201c", font=F("Black", 200), fill=YE)
y = 190
for ln in ["국민 배당이든 민생지원이든", "'명칭에 상관없이'", "반도체 호황에 따른 초과세수 일부를", "활용하여 국민 소득을 증대시키고", "소비로 이어지게 할 대책이 필요합니다"]:
    rich(d, 110, y, ln, F("Black", 62), marker=True); y += 90
d.line((110, y + 30, 400, y + 30), fill=INK, width=4)
d.text((110, y + 60), "김민석 더불어민주당 대표 (12.14 최고위원회의)", font=F("ExtraBold", 44), fill=INK)
d.text((110, y + 124), "\u201c대만 등 참고할 사례도 있다\u201d", font=F("SemiBold", 40), fill=GR)
im.save(O + "kms.png")

# 2) 얼마나: 88조 / 173만원 / 40만원
H2 = 980
im = Image.new("RGB", (W, H2), (255, 255, 255)); d = ImageDraw.Draw(im)
stats = [("88조", "올해 예상보다 더 걷힐 세금", "본예산 390.2조 → 9월 재추계 478.6조"),
         ("173만원", "전부 나누면 1인당", "단순 계산일 뿐, 실제 지급안 아님"),
         ("40만원", "대만이 전 국민에게 준 돈", "1인당 1만 대만달러(2025년 11월부터)")]
fn = F("Black", 124)
nx = 100 + max(d.textlength(s[0], font=fn) for s in stats) + 60
y = 70
for i, (num, lab, sub) in enumerate(stats):
    d.text((100, y), num, font=fn, fill=RED if i == 0 else INK)
    d.text((nx, y + 18), lab, font=F("Black", 54), fill=INK)
    d.text((nx, y + 98), sub, font=F("SemiBold", 40), fill=GR)
    y += 300
    if i < 2: d.line((100, y - 44, W - 100, y - 44), fill=(228, 228, 232), width=3)
im.save(O + "money.png")

# 3) 흐름(타임라인)
rows = [("11.30", "김민석 대표, SNS에 'K보너스' 처음 제기", False),
        ("12.3", "권칠승 정책위의장 \u201c아이디어 차원\u201d", False),
        ("12.9", "박홍근 기획예산처 장관 \u201c검토한 바 없다\u201d", True),
        ("12.14", "김 대표, 최고위에서 \u201c명칭 상관없이\u201d 다시 제기", False),
        ("12.17", "권 의장 \u201c지역화폐 등 여러 방식 가능\u201d", False)]
H3 = 120 + 160 * len(rows)
im = Image.new("RGB", (W, H3), (255, 255, 255)); d = ImageDraw.Draw(im)
x_dot = 330; y = 80
d.line((x_dot, 110, x_dot, 80 + 160 * (len(rows) - 1) + 30), fill=(225, 226, 230), width=6)
for dt, tx, hot in rows:
    d.text((90, y), dt, font=F("Black", 60), fill=RED if hot else INK)
    d.ellipse((x_dot - 16, y + 18, x_dot + 16, y + 50), fill=RED if hot else YE)
    d.text((x_dot + 50, y + 4), tx, font=F("ExtraBold", 50), fill=INK)
    y += 160
im.save(O + "timeline.png")

# 4) 김남국 의원 (12.17 민주당 의원 단체대화방, 한국경제·데일리안 보도)
H4 = 800
im = Image.new("RGB", (W, H4), (255, 255, 255)); d = ImageDraw.Draw(im)
def vcard(y0, y1, tag, tagc, who, lines, size=58):
    d.rounded_rectangle((70, y0, W - 70, y1), 28, fill=LG)
    ft = F("Black", 40); tw = d.textlength(tag, font=ft)
    d.rounded_rectangle((120, y0 - 36, 120 + tw + 48, y0 + 34), 14, fill=tagc)
    d.text((144, y0 - 25), tag, font=ft, fill=INK if tagc == YE else (255, 255, 255))
    d.text((120 + tw + 76, y0 - 18), who, font=F("SemiBold", 40), fill=GR)
    yy = y0 + 80
    for ln in lines:
        rich(d, 130, yy, ln, F("Black", size), marker=True); yy += size + 26
vcard(70, 430, "김남국 의원", YE, "'원조 친명' · 12.17 의원 단체대화방",
      ["\u201c민생을 살리려는 정책이 아니라", "'돈으로 민심을 얻으려는 정치'로", "비치지 않을까 두렵다\u201d"])
vcard(540, 740, "같은 글", RED, "재난지원금·민생지원금·국민배당, 이름만 바뀌었다며",
      ["\u201c'돈 받고 욕하는 것'이 현실\u201d"], size=66)
im.save(O + "nam.png")

# 5) 조국이 든 근거
H5 = 880
im = Image.new("RGB", (W, H5), (255, 255, 255)); d = ImageDraw.Draw(im)
stats = [("36%", "대만: 1만 대만달러(약 40만원) 받고", "'원래 계획에 없던 소비'에 쓴 사람", "대만 중앙연구원 올해 3월 조사"),
         ("2만원", "한국: 지난해 소비쿠폰 10만원 중", "실제로 '새로 쓰인 돈'", "한국은행 분석")]
fn = F("Black", 150); nx = 100 + max(d.textlength(s[0], font=fn) for s in stats) + 70
y = 70
for i, (num, a, b, c) in enumerate(stats):
    d.text((100, y + 10), num, font=fn, fill=RED)
    d.text((nx, y + 6), a, font=F("ExtraBold", 48), fill=INK)
    rich(d, nx, y + 76, b, F("Black", 56), marker=True)
    d.text((nx, y + 160), c, font=F("SemiBold", 38), fill=GR)
    y += 400
    if i == 0: d.line((100, y - 70, W - 100, y - 70), fill=(228, 228, 232), width=3)
im.save(O + "evidence.png")

# 6) 손난로 vs 온돌 (12.17 조국 페이스북, 프레시안 보도 + 12.18 글의 대안 목록)
H6 = 1060
im = Image.new("RGB", (W, H6), (255, 255, 255)); d = ImageDraw.Draw(im)
d.text((90, 0), "\u201c", font=F("Black", 200), fill=YE)
y = 170
for ln in ["쿠폰이나 배당은 '손난로'다", "언 손을 잠깐 녹일 뿐 금방 식는다", "'온돌'은 다르다\u201d"]:
    rich(d, 110, y, ln, F("Black", 64), marker=True); y += 94
d.text((110, y + 16), "조국 혁신정책연구원장 (12.17 페이스북)", font=F("SemiBold", 40), fill=GR)
y += 110
d.rounded_rectangle((90, y, W - 90, y + 430), 24, fill=LG)
ctext(d, W / 2, y + 34, "조국이 말한 '온돌'".replace("'", ""), F("ExtraBold", 46), GR)
items = ["간병비 국가책임제", "고품질 공동주택 대량 공급", "소상공인 급여보호프로그램(한국형 PPP)", "노인 기초연금 개선"]
yy = y + 110
for it in items:
    d.ellipse((150, yy + 20, 172, yy + 42), fill=YE)
    d.text((200, yy), it, font=F("Black", 54), fill=INK); yy += 76
im.save(O + "ondol.png")
print("ok")
