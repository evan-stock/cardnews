"""인용 장(참고 instagram.com/p/DhX0n2aFVcw 구조): 사진 꽉 + 아래 검정 그라데이션 + 왼쪽 정렬 인용 묶음, 마지막 묶음 노랑."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys; sys.path.insert(0, "scripts")
from video_cap_card import logo
D = "media/20261227-wigeunwoo/"; W, H = 1080, 1350; YE = (255, 216, 77)
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
def card(n, img, sub, blocks, note, zoom=1.0, dy=0):
    im = Image.open(D + "cand/" + img).convert("RGB")
    if zoom != 1: 
        w, h = round(W * zoom), round(H * zoom); im = im.resize((w, h), Image.LANCZOS)
        x = (w - W) // 2; im = im.crop((x, dy, x + W, dy + H))
    fq, fs = F("ExtraBold", 50), F("SemiBold", 34); LH, GAP = 70, 34
    th = sum(LH * len(b) for b in blocks) + GAP * (len(blocks) - 1); y0 = 1220 - th
    top, full = y0 - 330, y0 + 20
    g = Image.new("L", (1, H)); 
    for y in range(H):
        t = min(1, max(0, (y - top) / (full - top))); g.putpixel((0, y), int(255 * (t * t * (3 - 2 * t)) * .98 if y < full + 60 else 255))
    im.paste((8, 8, 10), (0, 0), g.resize((W, H)))
    d = ImageDraw.Draw(im); y = y0
    d.text((80, y0 - 66), sub, font=fs, fill=(205, 207, 212))
    for i, b in enumerate(blocks):
        for ln in b:
            d.text((80, y), ln, font=fq, fill=YE if i == len(blocks) - 1 else (255, 255, 255)); y += LH
        y += GAP
    fn = F("Medium", 22); d.text((W - 60, 1262), note, font=fn, fill=(140, 142, 148), anchor="ra")
    logo(im, 80, 1258, 34)
    im.save(D + n, quality=93)
card("02.jpg", "sg65.png", "12월 22일, 서강대 학생총회 자유발언",
     [["“전라도 친구들,", "나 대구 사람인데 너희가 좋다.”"], ["“한국 여자들,", "우리 너네가 진짜 좋다.”"], ["“이 갈등을 우리 세대에서 끊어냅시다.”"]],
     "영상: 서강대 방송국 SGBS / 연합뉴스TV", 1.08, 60)
card("03.jpg", "wi700.png", "박수가 쏟아지자, 칼럼니스트 위근우가 글을 올렸다",
     [["“학생의 의도를 폄훼하고 싶진 않다.", "다만 ‘너희가 좋다’는 이 말은 그 자체로는", "어떤 실천적 의미도 없으며…”"], ["“일방적 사랑 고백은", "폭력이 될 수 있음을”"]],
     "글: 위근우 인스타그램 / 사진: 세바시")
card("04.jpg", "wi45.png", "그러더니 박수 보낸 언론에 욕을 박았다",
     [["“어떤 남학생이 공개 고백하는데,", "옆에서 ‘받아줘 받아줘’ 하는", "등신 XX들임.”"], ["“이게 폭력이라고 시X롬들아.”"]],
     "글: 위근우 인스타그램 / 사진: 교보문고")
card("05.jpg", "wi150.png", "사이좋게 지내자는 말이 왜 폭력이냐면",
     [["“구조적 차별의 피해자인", "호남인과 여성들에게 주체적 답변을", "할 기회를 박탈하는 거라고.”"], ["“그게 폭력이다. 사랑이 아니라.”"]],
     "글: 위근우 인스타그램 / 사진: 세바시")
