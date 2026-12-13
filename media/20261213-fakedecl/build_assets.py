"""패러디 선언문 자료화면: 원본 선언문 문장을 크게 다시 조판한 종이 조각 + 표지 배경."""
import re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
R = Path(__file__).resolve().parents[2]
B = Path(__file__).resolve().parent
F = lambda w, s: __import__("PIL.ImageFont", fromlist=["x"]).truetype(str(R / f"assets/fonts/Pretendard-{w}.otf"), s)
INK, HL, GRY = (28, 28, 30), (255, 216, 77), (150, 150, 150)

def paper(lines, out, w=900, size=40, title=None, sign=None, gap=1.62):
    """lines: '[강조]' 노란 형광펜, '…' 줄은 회색 생략표시."""
    f, fb = F("Medium", size), F("ExtraBold", size)
    pad = 56
    lh = round(size * gap)
    h = pad * 2 + len(lines) * lh
    if title:
        h += 150
    if sign:
        h += 110
    im = Image.new("RGB", (w, h), (252, 251, 247))
    d = ImageDraw.Draw(im)
    y = pad
    if title:
        tf = F("ExtraBold", 50)
        d.text((w / 2, y + 30), title, font=tf, fill=INK, anchor="mm")
        d.line((pad, y + 92, w - pad, y + 92), fill=INK, width=3)
        d.line((pad, y + 100, w - pad, y + 100), fill=INK, width=1)
        y += 150
    for l in lines:
        cy = y + lh / 2
        if l.strip() == "…":
            d.text((w / 2, cy), "( … )", font=f, fill=GRY, anchor="mm")
            y += lh
            continue
        x = pad
        for p in re.split(r"(\[[^\]]*\])", l):
            if not p:
                continue
            hl = p.startswith("[")
            t = p[1:-1] if hl else p
            ff = fb if hl else f
            tw = d.textlength(t, font=ff)
            if hl:
                d.rectangle((x - 4, cy - size * 0.18, x + tw + 4, cy + size * 0.52), fill=HL)
            d.text((x, cy), t, font=ff, fill=INK, anchor="lm")
            x += tw
        y += lh
    if sign:
        d.text((w / 2, y + 60), sign, font=F("ExtraBold", 40), fill=INK, anchor="mm")
    im.save(B / out, quality=95)
    print(out, im.size)

paper([], "p_title.jpg", title="시국선언: 조희대 대법원장의 탄핵을 환영하며",
      sign="- 민주사회를 지지하는 대학생 일동", w=1000)
paper(["조희대 대법원장의 탄핵소추가 가결되었습니다.",
       "모든 청년층을 대표하여 탄핵안의 가결을",
       "환영합니다. 이재명 대통령님은 [완전무결하므로]",
       "[재판하는 것만으로 탄핵사유]입니다."], "p1.jpg")
paper(["우선 모든 캣맘과 함께하며 장소와 상황을",
       "가리지 않고 [고양이 밥을 줄 권리]를",
       "보장하기를 희망합니다.",
       "…",
       "그리고 농가를 살리고 식품산업을 이끄시는",
       "[백종원 대표님]과 함께합니다."], "p2.jpg")
paper(["그리고 [20대는 극우]이므로 이들의 국민연금",
       "납부량을 올리고 이를 기반으로",
       "[4050 민주화 세대]의 연금 수령액을",
       "인상해야 합니다."], "p3.jpg")
paper(["마지막으로 [2027 발롱도르는 리오넬 메시]가",
       "받을 것이고, 다음 [한국시리즈 우승은]",
       "[LG 트윈스]가 할 것이며,",
       "…",
       "역대 최고의 농구선수는 [르브론 제임스]",
       "…",
       "감사합니다."], "p4.jpg")

# 표지·마지막 장 배경: 원본 선언문, 본문은 흐리게(실명 줄 안 읽히게), 제목만 선명
o = Image.open(B / "src/original.png").convert("RGB")
body = o.filter(ImageFilter.GaussianBlur(5))
body.paste(o.crop((0, 0, o.width, 160)), (0, 0))
body.save(B / "doc_blur.jpg", quality=95)
