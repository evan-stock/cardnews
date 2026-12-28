"""20261228-trollcmt 재료(표지 반반, 댓글 카드, 정치인 카드, 교수 발언 카드)와 원고. 저장소 루트에서 실행."""
import json
from PIL import Image, ImageDraw, ImageFont, ImageOps
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
D = "media/20261228-trollcmt/"; C = D + "cand/"
INK, GR, YE = (20, 20, 24), (120, 122, 128), (255, 216, 77)
op = lambda n: ImageOps.exif_transpose(Image.open(C + n)).convert("RGB")
# 표지: 왼쪽 이재명, 오른쪽 윤석열. 얼굴 높이·크기 맞추고 가운데 220px 페이드
def half(n, face, eye, fw, cx):  # face=얼굴 중심 x, eye=눈 y, fw=얼굴 폭(원본 좌표)
    a = op(n); k = 400 / fw; a = a.resize((round(a.width * k), round(a.height * k)), Image.LANCZOS)
    x0, y0 = round(face * k - cx), round(eye * k - 344)
    print(n, "k", round(k, 2), "crop", x0, y0, a.size)
    y0 = max(0, y0); a = a.crop((x0, y0, x0 + 650, a.height)); o = Image.new("RGB", (650, 1350)); h = a.height
    v = Image.new("L", (1, h), 255)
    for y in range(h - 220, h): v.putpixel((0, y), int(255 * (h - y) / 220))
    o.paste(a, (0, 0), v.resize((650, h))); return o
L = half("lee.jpg", 468, 430, 500, 285); Rr = half("yoon.jpg", 628, 470, 500, 365)
bg = Image.new("RGB", (1080, 1350)); bg.paste(L, (0, 0))
m = Image.new("L", (650, 1), 255)
for x in range(220): t = x / 219; m.putpixel((x, 0), round(255 * t * t * (3 - 2 * t)))
bg.paste(Rr, (430, 0), m.resize((650, 1350))); bg.save(C + "cover_bg.png")
# 4장: 의심 계정 댓글(매일경제가 옮긴 원문)
im = Image.new("RGB", (1300, 1150), (255, 255, 255)); d = ImageDraw.Draw(im); y = 56
for lab, pc, ls, hot in (("한국 비난", "95.65%", ["국민을 노예로 만들 뿐인", "징병 노예제도를 60년 동안 유지"], 1),
                    ("미국 비난", "2.87%", ["미국은 국가부채 때문에", "더 이상 한국을 돕지 않을 것"], 0),
                    ("주변국 찬양", "1.47%", ["한국은 중국식 사회주의를", "배워야 한다"], 0)):
    d.ellipse((60, y, 140, y + 80), fill=(214, 216, 221)); d.ellipse((86, y + 16, 114, y + 44), fill="white"); d.pieslice((74, y + 48, 126, y + 100), 180, 360, fill="white")
    d.text((164, y + 40), lab, font=F("ExtraBold", 44), fill=INK, anchor="lm")
    f = F("Black", 52); w = d.textlength(pc, font=f)
    if hot: d.rounded_rectangle((1240 - w - 44, y - 2, 1240, y + 82), 16, fill=YE)
    d.text((1240 - (22 if hot else 0), y + 40), pc, font=f, fill=INK if hot else GR, anchor="rm")
    for i, l in enumerate(ls): d.text((164, y + 108 + i * 74), l, font=F("SemiBold", 56), fill=INK)
    y += 290
    if pc != "1.47%": d.line((60, y + 8, 1240, y + 8), fill=(225, 226, 230), width=3)
    y += 68
im.crop((0, 0, 1300, y - 30)).save(C + "g_cmt.png")
# 5장: 많이 공격받은 정치인
im = Image.new("RGB", (1300, 960), (255, 255, 255)); d = ImageDraw.Draw(im)
for i, (n, box, nm, v) in enumerate((("moon.jpg", (270, 90, 690, 650), "문재인", 16651), ("lee.jpg", (160, 20, 790, 860), "이재명", 13522), ("yoon.jpg", (270, 40, 990, 1000), "윤석열", 9887))):
    x = 50 + i * 410; a = ImageOps.fit(op(n).crop(box), (380, 507), Image.LANCZOS)
    k = Image.new("L", a.size, 0); ImageDraw.Draw(k).rounded_rectangle((0, 0, 379, 506), 24, fill=255); im.paste(a, (x, 50), k)
    d.text((x + 190, 612), nm, font=F("ExtraBold", 54), fill=INK, anchor="mm")
    h = 0; w = 360 * v / 16651
    d.rounded_rectangle((x + 10, 668, x + 370, 712), 22, fill=(232, 233, 236)); d.rounded_rectangle((x + 10, 668, x + 10 + w, 712), 22, fill=YE)
    d.text((x + 190, 790), f"{v:,}회", font=F("Black", 68), fill=INK, anchor="mm")
d.text((650, 890), "의심 계정의 비난 댓글에 언급된 횟수(상위 3명)", font=F("Medium", 36), fill=GR, anchor="mm"); im.save(C + "g_pol.png")
# 6장: 선거 전후 유입 그래프(KAIST 제공 그림의 아래쪽)
a = op("chart.jpg"); a.crop((207, 226, 482, 398)).resize((1375, 860), Image.LANCZOS).save(C + "g_chart.png")
# 7장: 이원재 교수 발언
a = op("team.jpg"); w7 = a.width / 7; f7 = a.crop((round(w7 * 5) + 3, 0, round(w7 * 6) - 3, a.height)); f7 = f7.resize((400, round(f7.height * 400 / f7.width)), Image.LANCZOS)
im = Image.new("RGB", (1300, 660), (255, 255, 255)); im.paste(f7, (60, 70)); d = ImageDraw.Draw(im)
d.text((510, 74), "이원재 KAIST 교수", font=F("ExtraBold", 44), fill=GR)
for i, l in enumerate(["“진보나 보수 등", "특정 정치세력을 밀어주는", "게 아니고 계속 갈등을", "빚게 합니다”"]): d.text((510, 160 + i * 98), l, font=F("Black", 66), fill=INK)
im.save(C + "g_prof.png")
R = [("kaistpr.jpg", 1000, "자료: KAIST 제공", "2006년부터 2025년까지, 20년 치를 통째로", "네이버 뉴스 댓글 '1억 1천만' 개\n카이스트가 AI로 뒤져 봤다"),
 ("keyboard.jpg", 1000, "사진: 게티이미지뱅크", "이미 알려진 의심 계정 70개에서 출발했더니", "외국 연계 의심 '2만3,998개'\n이들이 단 댓글만 412만 건"),
 ("g_cmt.png", 940, "출처: 매일경제(2026.8.12) 보도 내용 재구성", "이 계정들이 가장 활발했던 2018년에 쓴 댓글", "대놓고 외국 편드는 대신\n'한국 욕'만 95%"),
 ("g_pol.png", 1000, "자료: KAIST 연구팀 논문·매일경제(2026.8.12)", "그런데 어느 한쪽 편도 아니었다", "진보든 보수든\n'가리지 않고' 다 때림"),
 ("g_prof.png", 1000, "연합뉴스(2026.8.13) 통화 내용 / 사진: KAIST", "연구를 이끈 교수가 본 이유는", "응원 대신 비난만 퍼부어\n'좌우 싸움'을 계속 붙인다"),
 ("g_chart.png", 1000, "자료: KAIST 제공 / 빨간 선은 대선, 점선은 총선·지방선거", "그래서 싸움이 커지는 선거철이면", "새로 나타난 의심 계정이\n평소보다 '51%' 많았다"),
 ("jang.jpg", 1000, "사진: 연합뉴스(2026.8.13)", "어느 나라인지는 안 밝혔지만, 1월에 붙었던 논쟁이 다시 불붙었다", "국힘은 댓글 '국적' 표시 추진\n민주당은 '혐중'이라며 반대")]
json.dump([dict(theme="light", box_w=w, cap_max_h=880, sub_pos="below", box_bg=[255] * 3, kind="single", fit="contain", cap=C + c, src=s, sub=b, title=t, out=f"{D}{i:02d}.jpg") for i, (c, w, s, b, t) in enumerate(R, 2)], open(D + "spec_light.json", "w"), ensure_ascii=False, indent=1)
json.dump([dict(out=D + "09.jpg", sub="누리꾼 반응", title="", note="네이버 뉴스 댓글(2026.08.12~13)", items=[
 "이럴줄 알았다 제발국적표시 하자제발", "댓글 국적표시 반대하는게 몸통이지", "생성 당시 ip와 국적, 현재 접속 ip와 국적을 공개하면 된다",
 "댓글 실명제, 국가표시등의 조치가 있어야 할 듯...", "외국이라고 퉁치지 말고 그냥 중국이라고 당당히 오픈하세요 ㅋㅋㅋㅋ"])], open(D + "react.json", "w"), ensure_ascii=False, indent=1)
