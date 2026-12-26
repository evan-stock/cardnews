"""우리 양식(6번 흰 배경)으로 안쪽 장 원고와 80개 부대 그래픽 장을 만든다. 저장소 맨 위에서 실행."""
import json, sys
sys.path.insert(0, "scripts")
from PIL import Image, ImageDraw, ImageFilter
from xpost_cards import F, W, H, YE
from video_cap_card import draw_rich_center, logo
D = "media/20261226-wibyeong/"; C = D + "cand/"
TV = "영상: TV조선 뉴스9(2026.12.25)"
S = [("02", "night", TV, "내년부터 육군 학교기관 2곳 위병소에서", "현역 병사 옆에\n'민간 경비원'도 같이 선다"),
     ("03", "train", "영상: JTBC 뉴스룸(2026.12)", "이유는 간단하다. 군대 갈 사람이 줄어서", "병사는 '훈련'에 집중하고\n문 지키는 일은 '외주'로"),
     ("04", "gun", TV, "그럼 총은? 시범사업 동안에는", "총은 '현역만' 든다\n민간 경비원에겐 '안 준다'"),
     ("05", "flag", "영상: TJB / 뉴시스(2026.03.13) 보도", "그런데 지난겨울엔 일부 부대 현역들까지", "총 대신 '삼단봉' 들었다가\n논란 커지자 '철회'했다"),
     ("06", "gate", TV, "그럼 누가 뚫고 들어오면? 육군이 내놓은 보완책은", "감시장비 돌리고\n상황 터지면 '군이 출동'")]
json.dump([{"theme": "light", "box_w": 1000, "cap_max_h": 880, "sub_pos": "below", "box_bg": [255, 255, 255], "kind": "single", "fit": "contain",
            "cap": f"{C}{c}.jpg", "src": s, "sub": b, "title": t, "out": f"{D}{n}.jpg"} for n, c, s, b, t in S],
          open(D + "spec_light.json", "w"), ensure_ascii=False, indent=1)
json.dump([{"out": D + "08.jpg", "sub": "누리꾼 반응", "title": "", "note": "TV조선 유튜브 영상 댓글(2026.12.26)", "items": [
    "와! 이제 위병소 정문에 ADT 캡스 딱지 볼수있는건가? " + "ㅋ" * 19,
    "경계를 외주화 ㅋㅋㅋㅋㅋㅋ", "와.. 살면서 군부대 경계 근무 외주화는 처음 듣는다 진짜",
    "아니 너무 미친것같다 말이 안나와 .."]}], open(D + "react.json", "w"), ensure_ascii=False, indent=1)
# 07: 2곳 → 80개. 칸 하나 = 부대 하나
INK, GR = (24, 24, 28), (90, 92, 98)
im = Image.new("RGB", (W, H), (247, 246, 242))
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((40, 158, 1040, 818), 18, fill=70)
im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(18)))
d = ImageDraw.Draw(im); d.rounded_rectangle((40, 150, 1040, 810), 18, fill=(255, 255, 255), outline=(222, 221, 216), width=2)
def grid(x0, n, cols, s, g, y0, on):
    for i in range(n):
        x, y = x0 + i % cols * (s + g), y0 + i // cols * (s + g)
        d.rounded_rectangle((x, y, x + s, y + s), 7, fill=on if i >= 2 else YE, outline=INK if i < 2 else None, width=3)
def head(cx, year, num, unit):
    d.text((cx, 215), year, font=F("SemiBold", 40), fill=GR, anchor="mm")
    fn, fu = F("Black", 130), F("Black", 54); a, b = d.textlength(num, font=fn), d.textlength(unit, font=fu)
    x = cx - (a + b + 8) / 2; d.text((x, 370), num, font=fn, fill=INK, anchor="ls"); d.text((x + a + 8, 370), unit, font=fu, fill=INK, anchor="ls")
head(240, "2027년", "2", "곳"); head(740, "2032년 목표", "80", "개 부대")
s, g = 40, 8; tw = 10 * s + 9 * g
grid(240 - (2 * s + g) // 2, 2, 2, s, g, 408, INK); grid(740 - tw // 2, 80, 10, s, g, 408, INK)
d.line((395, 335, 460, 335), fill=INK, width=8); d.polygon([(456, 312), (492, 335), (456, 358)], fill=INK)
t = "자료: 뉴시스·서울신문(2026.12.26) / 칸 하나 = 부대 하나"; fs = F("Medium", 22)
d.text((1030, 832), t, font=fs, fill=(150, 152, 158), anchor="ra")
def ctr(y, x, f, c): d.text((W / 2, y), x, font=f, fill=c, anchor="ma")
ctr(888, "육군은 시범사업에서 나온 문제를 보완해", F("SemiBold", 38), GR)
f = F("Black", 64); draw_rich_center(d, W / 2, 948, "2곳으로 시작해 2032년엔", f, base=INK, marker=True)
draw_rich_center(d, W / 2, 1034, "'80개 부대'까지 늘릴 계획", f, base=INK, marker=True)
logo(im, 0, H - 78, 40, center=True, dark=True)
im.save(D + "07.jpg", quality=93)
