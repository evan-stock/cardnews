"""20261219-chiikawa 6번 흰 배경 안쪽 그림(크롭·그래픽). 저장소 루트에서 실행."""
from PIL import Image, ImageDraw, ImageFont
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
INK, GR, YE, RED, LG = (20, 20, 24), (150, 152, 158), (255, 216, 77), (226, 32, 32), (247, 246, 242)
O = "media/20261219-chiikawa/cand/"
def ctext(d, x, y, t, f, fill):
    w = d.textlength(t, font=f); d.text((x - w / 2, y), t, font=f, fill=fill)
# 공지: 흰 카드 안쪽만
Image.open(O + "dc01.png").convert("RGB").crop((46, 140, 804, 690)).save(O + "c_notice.png")
# 장난감: 위쪽 상자 조금 잘라 피규어 위주
Image.open(O + "dc17.png").convert("RGB").crop((0, 20, 510, 347)).save(O + "c_toys.png")
# 중고가 그래픽
W, H = 1500, 1000
im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
L, R = W * 0.27, W * 0.73
for cx, tag, tagc, big, bigc, foot in ((L, "매장 가격", (230, 230, 234), "4,800원", INK, "해피밀 세트 1개 = 토이 1개"),
                                        (R, "중고 거래가", YE, "4배 이상", RED, "4종 묶음 5만5천~6만5천원")):
    d.rounded_rectangle((cx - 330, 60, cx + 330, 640), 28, fill=LG)
    ft = F("Black", 44); tw = d.textlength(tag, font=ft)
    d.rounded_rectangle((cx - tw / 2 - 28, 110, cx + tw / 2 + 28, 186), 14, fill=tagc)
    ctext(d, cx, 122, tag, ft, INK)
    ctext(d, cx, 290, big, F("Black", 110), bigc)
    d.line((cx - 250, 470, cx + 250, 470), fill=(222, 222, 226), width=3)
    ctext(d, cx, 510, foot, F("SemiBold", 40), GR)
d.polygon([(700, 330), (770, 330), (770, 295), (830, 360), (770, 425), (770, 390), (700, 390)], fill=RED)
d.rounded_rectangle((90, 730, W - 90, 920), 24, fill=LG)
ctext(d, W / 2, 760, "2차 판매(12월 17일)도 당일 대부분 매장 품절", F("ExtraBold", 52), INK)
ctext(d, W / 2, 840, "맥도날드 \"3차 판매 계획은 없다\"", F("ExtraBold", 52), RED)
im.save(O + "g_resale.png")
print("ok")
