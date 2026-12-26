"""7번 양식: 썰 매거진형 (2026.12.04, 참고 @peakon.mag 최신 게시물 3개 실측을 우리 브랜드로 옮김).
커뮤니티 썰·화제를 '위 설명 두 줄 → 가운데 짤 + 말풍선 → 아래 노란 한 줄 반응' 흐름으로 재구성한다.
1080x1350. 사용: python scripts/sseol_mag_card.py spec.json   (spec = {"out_dir": ..., "slides": [...]})

실측(참고 원본 2048x2560을 1080x1350으로 줄여 픽셀 측정, 3개 게시물 모든 장에서 같은 값)
- 바탕: 순검정(0,0,0). 참고 계정 로고는 오른쪽 위(y 89~116)지만 우리 로고는 하단 중앙(높이 40, y 1272~1312)으로 통일.
- 위 설명 두 줄: 가운데 정렬, 흰색(248), 보통 굵기 + 핵심어만 굵게. 글자 높이 약 45,
  첫 줄 y 227~271, 둘째 줄 y 296~340(줄 간격 69). 한 줄 폭 최대 약 860.
- 가운데 그림 자리: y 약 425~1100(높이 약 675). 기사·화면 캡처는 가로 꽉(1080)까지, 사람 사진은 누끼 콜라주.
  말풍선 = 흰 타원 + 검은 테두리 + 얇은 고딕 검정 글씨. 그림 위에 겹쳐 반응 대사를 단다.
- 아래 한 줄 반응: 가운데 정렬, 굵게, 민트색(20,205,204). 한 줄이면 y 1181~1226, 두 줄이면 1117~1159 / 1173~1215.
  → 우리는 민트 대신 브랜드 노랑(#FFD84D).
- 대사형 장(사진 + 흰 한 줄): 사진 y 약 358~1025(가운데), 사진 아래 57px에 흰 굵은 한 줄(글자 높이 45).
- 표지: 사진 꽉 + 아래 절반 검정 그라데이션, 흰 굵은 두 줄 왼쪽 정렬(x=82), 글자 높이 약 70, 줄 간격 97,
  마지막 줄 글자 바닥 y=1218. 오른쪽 위 로고. 말풍선 하나를 얼굴 옆에 붙이기도 함.
- 마지막 장: 위 두 줄(둘째 줄 강조색) + 프로필 카드(동그란 프로필·아이디·팔로우 버튼) + 짤 한 장.
우리 브랜드로 바꾼 점: 민트 → 노랑, 글꼴 Pretendard, PEAKON → today.worthy 로고, 프로필 카드는 우리 계정.
실존 인물(연예인·유튜버) 사진은 쓰지 않는다(썰 소재는 AI 이미지·무료 사진). 남의 원문·짤·닉네임 금지(humor-sseol 규칙).

장 종류(kind)
- 표지는 우리 1번 lay one(cardnews/render.py)으로 만든다(2026.12.04 사용자 지시 "표지는 우리 양식으로"). 만든 표지 파일을
  {"kind":"file","file":"cover_one/01.jpg"} 로 넣는다. 아래 cover(피콘식 왼쪽 정렬 표지)는 쓰지 않는다(참고용으로만 남김).
- cover(안 씀): {"img", "title":"줄1\\n줄2", "fy":0.4, "bubble":{...}}
- talk (해설형): {"top":"줄1\\n'굵게' 줄2", "img" 또는 "imgs":[...], "bubbles":[...], "punch":"노란 한 줄"}
    img 하나: 기본 상자 가로 900 × 세로 620 안에 비율 유지(contain). "full":true면 가로 1080 꽉.
    "box":[x,y,w,h] 로 직접 자리 지정, "fit":"cover"면 상자를 꽉 채워 자름(fx, fy).
    imgs: [{"img","box":[x,y,w,h],"fx","fy"}] 여러 장 콜라주(겹치면 뒤에 쓴 게 위).
    "note": 그림 아래 오른쪽 회색 출처(Medium 20).
- line (대사형): {"img", "say":"흰 한 줄", "w":870, "h":670}
- cta: {"top":"줄1\\n'노랑' 줄2", "img", "bubbles":[...]}
- bubble: {"text":"줄1\\n줄2", "x":중심x, "y":중심y, "size":36, "w":타원 폭(선택), "h":타원 높이(선택), "tail":[x,y](선택)}
'작은따옴표'는 top에서는 굵게(흰), cover 제목·punch·say에서는 노랑.
"""
import json
import re
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageFont

R = Path(__file__).resolve().parent.parent
W, H = 1080, 1350
BG = (0, 0, 0)
WH = (248, 248, 248)
YE = (255, 216, 77)
GR = (150, 156, 164)
F = lambda w, s: ImageFont.truetype(str(R / f"assets/fonts/Pretendard-{w}.otf"), s)

TOP_SIZE, TOP_C1, TOP_GAP = 48, 249, 69       # 위 설명: 글자 크기, 첫 줄 가운데 y, 줄 간격
PUNCH_SIZE, PUNCH_C1, PUNCH_C2 = 50, 1204, (1138, 1194)
VIS_TOP, VIS_BOT = 425, 1100                  # 가운데 그림 자리
LOGO_H, LOGO_Y = 40, 1350 - 78


def parts(text):
    out = []
    for p in re.split(r"('[^']*')", text):
        if p:
            hl = p.startswith("'") and p.endswith("'") and len(p) > 1
            out.append((p[1:-1] if hl else p, hl))
    return out


def load(path, base):
    p = Path(path)
    if not p.is_absolute():
        p = (base / p) if (base / p).exists() else R / p
    if p.exists():
        return Image.open(p).convert("RGB")
    ph = Image.new("RGB", (1200, 900), (60, 62, 68))
    ImageDraw.Draw(ph).text((600, 450), "이미지 자리", font=F("ExtraBold", 60), fill=(140, 140, 140), anchor="mm")
    return ph


def logo(im):
    """우리 로고는 하단 중앙(2026.12.04 사용자 지시 "우리 로고는 하단중앙으로 통일"). 본문 장 기준: 높이 40, 바닥 y=H-38, 85% 불투명."""
    lg = Image.open(R / "brand/logo_typo_A.png").convert("RGBA")
    lg = lg.resize((round(lg.width * LOGO_H / lg.height), LOGO_H), Image.LANCZOS)
    a = lg.split()[3].point(lambda v: int(v * 0.85))
    lg.putalpha(a)
    im.paste(lg, ((W - lg.width) // 2, LOGO_Y), lg)


def mixed_line(d, cy, text, size, base_font, hl_font, base_fill, hl_fill, align="center", x0=0):
    segs = parts(text)
    fonts = [(t, hl_font if hl else base_font, hl_fill if hl else base_fill) for t, hl in segs]
    tw = sum(d.textlength(t, font=f) for t, f, _ in fonts)
    x = (W - tw) / 2 if align == "center" else x0
    for t, f, c in fonts:
        d.text((x, cy), t, font=f, fill=c, anchor="lm")
        x += d.textlength(t, font=f)
    return tw


def fit_size(d, lines, size, wfont, maxw, minsize):
    while size > minsize:
        f = F(wfont, size)
        if max(d.textlength(re.sub("'", "", l), font=f) for l in lines) <= maxw:
            break
        size -= 1
    return size


def top_text(d, text):
    lines = text.split("\n")
    s = fit_size(d, lines, TOP_SIZE, "ExtraBold", 900, 34)
    for i, l in enumerate(lines[:3]):
        mixed_line(d, TOP_C1 + i * TOP_GAP, l, s, F("Medium", s), F("ExtraBold", s), WH, (255, 255, 255))


def punch(d, text, fill=YE):
    lines = text.split("\n")
    s = fit_size(d, lines, PUNCH_SIZE, "ExtraBold", 940, 36)
    ys = [PUNCH_C1] if len(lines) == 1 else list(PUNCH_C2)
    # 강조('…')가 있으면 바탕 글씨 흰색 + 강조만 노랑, 없으면 줄 전체 노랑(2026.12.26 사용자 지적: 강조가 흰색으로 나오던 것)
    base = (255, 255, 255) if any(hl for l in lines for _, hl in parts(l)) else fill
    for l, y in zip(lines, ys):
        mixed_line(d, y, l, s, F("ExtraBold", s), F("ExtraBold", s), base, fill)


def bubble(im, b):
    d = ImageDraw.Draw(im)
    size = b.get("size", 36)
    f = F("Light", size)
    lines = b["text"].split("\n")
    tw = max(d.textlength(l, font=f) for l in lines)
    lh = round(size * 1.18)
    th = lh * len(lines)
    w = b.get("w", round(tw * 1.32 + 60))
    h = b.get("h", round(th * 1.45 + 40))
    cx, cy = b["x"], b["y"]
    box = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
    if b.get("tail"):
        tx, ty = b["tail"]
        ang = 0.12 * w
        d.polygon([(cx - ang, cy), (cx + ang, cy), (tx, ty)], fill="black")
        d.polygon([(cx - ang + 5, cy), (cx + ang - 5, cy), (tx + (cx - tx) * 0.06, ty + (cy - ty) * 0.06)], fill="white")
    d.ellipse(box, fill="black")
    d.ellipse((box[0] + 3, box[1] + 3, box[2] - 3, box[3] - 3), fill="white")
    if b.get("tail"):  # 꼬리 연결부를 다시 흰색으로
        tx, ty = b["tail"]
        ang = 0.12 * w
        d.polygon([(cx - ang + 5, cy), (cx + ang - 5, cy), (tx + (cx - tx) * 0.06, ty + (cy - ty) * 0.06)], fill="white")
        d.ellipse((box[0] + 3, box[1] + 3, box[2] - 3, box[3] - 3), fill="white")
    y = cy - th / 2 + lh / 2
    for l in lines:
        d.text((cx, y), l, font=f, fill=(20, 20, 20), anchor="mm")
        y += lh


def place(im, item, base, default_box):
    src = load(item["img"], base)
    x, y, w, h = item.get("box", default_box)
    if item.get("fit", "contain") == "cover":
        ph = ImageOps.fit(src, (w, h), Image.LANCZOS, centering=(item.get("fx", 0.5), item.get("fy", 0.45)))
        im.paste(ph, (x, y))
        return (x, y, x + w, y + h)
    r = min(w / src.width, h / src.height)
    ph = src.resize((round(src.width * r), round(src.height * r)), Image.LANCZOS)
    px, py = x + (w - ph.width) // 2, y + (h - ph.height) // 2
    im.paste(ph, (px, py))
    return (px, py, px + ph.width, py + ph.height)


def r_cover(s, base):
    im = ImageOps.fit(load(s["img"], base), (W, H), Image.LANCZOS, centering=(s.get("fx", 0.5), s.get("fy", 0.4)))
    grad = Image.new("L", (1, H))
    for j in range(H):
        t = (j - H * 0.5) / (H * 0.42)
        grad.putpixel((0, j), int(250 * min(1, max(0, t)) ** 1.1))
    black = Image.new("RGB", (W, H), BG)
    im = Image.composite(black, im, grad.resize((W, H)))
    if s.get("bubble"):
        bubble(im, s["bubble"])
    d = ImageDraw.Draw(im)
    lines = s["title"].split("\n")
    size = fit_size(d, lines, s.get("size", 78), "ExtraBold", W - 82 - 70, 56)
    gap = round(size * 1.245)
    last = 1218 - round(size * 0.45)  # 마지막 줄 글자 바닥 y≈1218
    for i, l in enumerate(lines):
        y = last - (len(lines) - 1 - i) * gap
        # 옅은 그림자
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        mixed_line(ImageDraw.Draw(sh), y + 3, l, size, F("ExtraBold", size), F("ExtraBold", size), (0, 0, 0, 160), (0, 0, 0, 160), "left", 84)
        im = Image.alpha_composite(im.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(4))).convert("RGB")
        d = ImageDraw.Draw(im)
        mixed_line(d, y, l, size, F("ExtraBold", size), F("ExtraBold", size), (255, 255, 255), YE, "left", 82)
    logo(im)
    return im


def r_talk(s, base):
    im = Image.new("RGB", (W, H), BG)
    boxes = []
    if s.get("imgs"):
        for it in s["imgs"]:
            boxes.append(place(im, it, base, it.get("box")))
    elif s.get("img"):
        box = (0, VIS_TOP, W, VIS_BOT - VIS_TOP) if s.get("full") else (90, VIS_TOP + 28, 900, 620)
        boxes.append(place(im, {**s, "box": s.get("box", box)}, base, box))
    if s.get("note") and boxes:  # 사진 출처(회색 작은 글씨, 그림 아래 오른쪽)
        d0 = ImageDraw.Draw(im)
        d0.text((min(max(b[2] for b in boxes), W - 48), max(b[3] for b in boxes) + 12), s["note"],
                font=F("Medium", 20), fill=(120, 124, 130), anchor="ra")
    for b in s.get("bubbles", []):
        bubble(im, b)
    d = ImageDraw.Draw(im)
    if s.get("top"):
        top_text(d, s["top"])
    if s.get("punch"):
        punch(d, s["punch"])
    logo(im)
    return im


def r_line(s, base):
    im = Image.new("RGB", (W, H), BG)
    w, h = s.get("w", 870), s.get("h", 670)
    bx = place(im, {**s, "box": [(W - w) // 2, 358, w, h]}, base, None)
    # 사진을 세로 가운데 쪽으로 다시 놓기: contain으로 작아졌으면 묶음을 가운데(로고 아래) 정렬
    for b in s.get("bubbles", []):
        bubble(im, b)
    d = ImageDraw.Draw(im)
    lines = s["say"].split("\n")
    size = fit_size(d, lines, s.get("size", 48), "ExtraBold", 940, 34)
    y = bx[3] + 57 + round(size * 0.48)
    for l in lines:
        mixed_line(d, y, l, size, F("ExtraBold", size), F("ExtraBold", size), (255, 255, 255), YE)
        y += round(size * 1.3)
    logo(im)
    return im


def r_cta(s, base):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    lines = s.get("top", "어디서 써먹기 딱 좋은,\n'오늘 쓸모 있는 이야기 매일 받아보기'").split("\n")
    for i, l in enumerate(lines):
        mixed_line(d, 190 + i * TOP_GAP, l, 46, F("Medium", 46), F("ExtraBold", 46), WH, YE)
    # 프로필 카드(우리 계정)
    cx0, cy0, cw, chh = 120, 330, 840, 190
    card = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cd = ImageDraw.Draw(card)
    cd.rounded_rectangle((cx0, cy0, cx0 + cw, cy0 + chh), radius=28, fill=(22, 22, 24, 255), outline=(255, 216, 77, 90), width=2)
    glow = card.filter(ImageFilter.GaussianBlur(18))
    im = Image.alpha_composite(Image.alpha_composite(im.convert("RGBA"), glow), card).convert("RGB")
    d = ImageDraw.Draw(im)
    av = ImageOps.fit(Image.open(R / "brand/profile_today_worthy.png").convert("RGB"), (110, 110), Image.LANCZOS)
    m = Image.new("L", (110, 110), 0)
    ImageDraw.Draw(m).ellipse((0, 0, 109, 109), fill=255)
    im.paste(av, (cx0 + 34, cy0 + 40), m)
    d.text((cx0 + 170, cy0 + 78), "today.worthy", font=F("ExtraBold", 42), fill=(255, 255, 255), anchor="ls")
    d.text((cx0 + 170, cy0 + 128), "오늘의쓸모 | 알아두면 쓸모 있는 이야기", font=F("Medium", 24), fill=GR, anchor="ls")
    bx = (cx0 + cw - 230, cy0 + 60, cx0 + cw - 40, cy0 + 130)
    d.rounded_rectangle(bx, radius=16, fill=YE)
    d.text(((bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2), "팔로우", font=F("ExtraBold", 36), fill=(15, 15, 15), anchor="mm")
    if s.get("img"):
        place(im, {"img": s["img"], "fit": "cover", "fx": s.get("fx", 0.5), "fy": s.get("fy", 0.4)}, base, (120, 580, 840, 600))
    for b in s.get("bubbles", []):
        bubble(im, b)
    logo(im)
    return im


def r_file(s, base):
    return load(s["file"], base)


KINDS = {"file": r_file, "cover": r_cover, "talk": r_talk, "line": r_line, "cta": r_cta}


def main(path):
    spec = json.load(open(path, encoding="utf-8"))
    base = Path(path).resolve().parent
    out = Path(spec.get("out_dir", base))
    out = out if out.is_absolute() else R / out
    out.mkdir(parents=True, exist_ok=True)
    files = []
    for i, s in enumerate(spec["slides"], 1):
        p = out / f"{i:02d}.jpg"
        KINDS[s.get("kind", "talk")](s, base).save(p, quality=93)
        files.append(p)
        print(p)
    # 한눈에 보기
    n = len(files)
    cols = min(4, n)
    rows = (n + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 360 + (cols - 1) * 8, rows * 450 + (rows - 1) * 8), (200, 200, 200))
    for i, p in enumerate(files):
        sheet.paste(Image.open(p).resize((360, 450), Image.LANCZOS), ((i % cols) * 368, (i // cols) * 458))
    sheet.save(out / "all.jpg", quality=88)


if __name__ == "__main__":
    main(sys.argv[1])
