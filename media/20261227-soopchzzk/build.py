# SOOP·치지직: 표지 배경 합성 + 안쪽 장 캡처 다듬기 (저장소 맨 위에서 실행)
import os, json
from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageFilter
D = "media/20261227-soopchzzk"; C = D + "/cand/"
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
RED = (226, 32, 32)
op = lambda n: Image.open(C + n).convert("RGB")
# 표지: 문제의 SOOP 예시 화면 앞에 발표하는 대표(누끼 + 그림자)
ui = op("ui.png"); s = 1.65
ui = ui.resize((round(ui.width * s), round(ui.height * s)), Image.LANCZOS)
bg = ui.crop((ui.width - 1080, 0, ui.width, 1350)).convert("RGBA")
if not os.path.exists(C + "person.png"):
    from rembg import remove, new_session
    src = Image.blend(op("ceo_up.png").resize((2094, 2296), Image.LANCZOS), op("ceo.png").resize((2094, 2296), Image.LANCZOS), .6)
    remove(src, session=new_session("isnet-general-use")).save(C + "person.png")
p = Image.open(C + "person.png").convert("RGBA")
k = 1.22 / 2; p = p.resize((round(p.width * k), round(p.height * k)), Image.LANCZOS)
# 배경 보석 조각이 누끼에 딸려 온 부분을 팔 윤곽선 밖으로 잘라낸다
m = Image.new("L", p.size, 255)
ImageDraw.Draw(m).polygon([(round(x * 1.22), round(y * 1.22)) for x, y in ((0, 0), (388, 0), (388, 391), (330, 402), (300, 425), (278, 505), (262, 620), (252, 700), (262, 740), (300, 770), (0, 1148))], fill=0)
p.putalpha(ImageChops.multiply(p.getchannel("A"), m).filter(ImageFilter.GaussianBlur(1)))
px, py = 385 - round(545 * 1.22), 110 - round(103 * 1.22)
full = Image.new("RGBA", bg.size, (0, 0, 0, 0)); full.paste(p, (px, py))
sh = Image.new("RGBA", bg.size, (0, 0, 0, 0))
sh.paste((0, 0, 0, 255), (18, 14), full.getchannel("A").point(lambda v: int(v * .75)))
bg = Image.alpha_composite(bg, sh.filter(ImageFilter.GaussianBlur(22)))
# 치지직 소개서 카드(로고 + Faker 줄)를 대표 뒤 오른쪽에: 양쪽 다 걸렸다는 게 보이게
q = op("pdf.png"); h1 = q.crop((14, 10, 180, 40)); h2 = q.crop((14, 262, 180, 346)); f = 420 / 166
card = Image.new("RGB", (420, round(30 * f) + round(84 * f)), (17, 18, 20))
card.paste(h1.resize((420, round(30 * f)), Image.LANCZOS), (0, 0)); card.paste(h2.resize((420, round(84 * f)), Image.LANCZOS), (0, round(30 * f)))
ImageDraw.Draw(card).rectangle((5, round(84 * f), 414, card.height - 5), outline=RED, width=6)
X, Y = 630, 440
cs = Image.new("RGBA", bg.size, (0, 0, 0, 0)); cs.paste((0, 0, 0, 200), (X + 8, Y + 10, X + 428, Y + 10 + card.height))
bg = Image.alpha_composite(bg, cs.filter(ImageFilter.GaussianBlur(16)))
ImageDraw.Draw(bg).rectangle((X - 5, Y - 5, X + 424, Y + card.height + 4), fill=(255, 255, 255, 255)); bg.paste(card, (X, Y))
Image.alpha_composite(bg, full).convert("RGB").save(C + "cover_bg.png")
# 3장: 전체 화면(빨간 네모) + 두 곳 확대
im = op("ui.png"); d = ImageDraw.Draw(im)
d.rounded_rectangle((1172, 48, 1440, 232), 14, outline=RED, width=7)
d.rounded_rectangle((676, 764, 1000, 802), 10, outline=RED, width=6)
im = im.resize((960, round(820 * 960 / 1456)), Image.LANCZOS)
a = op("notice.png").crop((205, 125, 760, 400)); b = op("neneko.png").crop((45, 512, 745, 598))
a = a.resize((960, round(a.height * 960 / a.width)), Image.LANCZOS).crop((0, 0, 960, 185))
b = b.resize((960, round(b.height * 960 / b.width)), Image.LANCZOS)
c3 = Image.new("RGB", (960, im.height + a.height + b.height + 24), (255, 255, 255)); y = 0
for x in (im, a, b): c3.paste(x, (0, y)); y += x.height + 12
c3.save(C + "c3.png")
# 4장: 공지 비교
n = op("notice.png").crop((205, 125, 760, 400)); r = 960 / n.width
n = n.resize((960, round(n.height * r)), Image.LANCZOS); d = ImageDraw.Draw(n)
P = lambda x, y: (round((x - 205) * r), round((y - 125) * r))
d.line([P(327, 361), P(487, 367)], fill=RED, width=8)
o = op("fm4.png").crop((4, 222, 876, 400)); o = o.resize((960, round(o.height * 960 / o.width)), Image.LANCZOS)
c4 = Image.new("RGB", (960, n.height + o.height + 150), (255, 255, 255)); d = ImageDraw.Draw(c4); y = 0
for lab, x in (("SOOP 발표 화면", n), ("치지직에 올라온 원래 공지", o)):
    d.text((8, y + 12), lab, font=F("ExtraBold", 36), fill=(17, 17, 17)); c4.paste(x, (0, y + 68)); y += 68 + x.height + 14
c4.crop((0, 0, 960, y - 14)).save(C + "c4.png")
# 5장: 소개서 쪽 전체(어디에 넣었는지) + 추천 채널 확대
pg = op("pdf_page.png"); z = 1456 / 1046; q = op("pdf.png")
pg.paste(q.resize((round(486 * z), round(317 * z)), Image.LANCZOS), (round(16 * z), round(142 * z)))  # 마우스 커서 없는 화면으로 덮기
d = ImageDraw.Draw(pg); d.rounded_rectangle((28, 376, 124, 399), 6, outline=RED, width=5)
pg = pg.crop((0, 70, 1456, 640)); pg = pg.resize((960, round(pg.height * 960 / pg.width)), Image.LANCZOS)
side = q.crop((14, 289, 180, 346)); f = 960 / side.width; side = side.resize((960, round(side.height * f)), Image.LANCZOS)
ImageDraw.Draw(side).rounded_rectangle((8, round(28 * f), 951, side.height - 12), 18, outline=RED, width=9)
c5 = Image.new("RGB", (960, pg.height + side.height + 150), (255, 255, 255)); d = ImageDraw.Draw(c5); y = 0
for lab, x in (("광고주용 '치지직 광고 상품 소개서'", pg), ("소개서 속 '추천 채널' 확대", side)):
    d.text((8, y + 12), lab, font=F("ExtraBold", 36), fill=(17, 17, 17)); c5.paste(x, (0, y + 68)); y += 68 + x.height + 14
c5.crop((0, 0, 960, y - 14)).save(C + "c5.png")
op("stage.png").crop((100, 102, 1456, 820)).save(C + "stage_c.png")
S = []
for i, (cap, src, t) in enumerate([
    ("stage_c.png", "영상: 2026 SOOP 스트리머 대상 중계(12.26)", "SOOP 대표가 직접 나와\n'내년 UI' 공개하는 중"),
    ("c3.png", "영상: 2026 SOOP 스트리머 대상 중계(12.26)", "근데 화면에 왜\n'치지직 스트리머'가..?"),
    ("c4.png", "2026 SOOP 스트리머 대상 중계 / 텐코 시부키 치지직 공지", "공지도 그대로인데\n'치지직에'만 쏙 빠짐ㅋㅋ"),
    ("c5.png", "치지직 광고 상품 소개서(2025년 7월)", "근데 치지직 광고 소개서엔\n'페이커'가 추천 채널로 있음"),
    ("faker.png", "영상: SOOP 브랜드 광고(2025년 5월 공개)", "정작 페이커는 그해\n'SOOP 광고 모델'이었음ㄷㄷ")], 2):
    S.append({"theme": "light", "kind": "single", "fit": "contain", "box_w": 960, "cap_max_h": 860, "box_bg": [255, 255, 255],
              "cap": C + cap, "src": src, "sub": "", "title": t, "out": f"{D}/{i:02d}.jpg"})
json.dump(S, open(D + "/spec_light.json", "w"), ensure_ascii=False, indent=1)
json.dump([{"sub": "누리꾼 반응", "items": ["AI 찐빠났네ㅋㅋㅋ 검수 좀 하지", "ㅋㅋㅋㅋ 투기장이네",
  "저대로 컨펌되는동안\n아무도 못알아보는게 말이되나", "쌍방 고소 드가자~~ ㅋㅋ"], "title": "",
  "note": "온라인 커뮤니티 반응(2026.12.27)", "out": D + "/07.jpg"}], open(D + "/react.json", "w"), ensure_ascii=False, indent=1)
