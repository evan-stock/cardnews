"""20261202-buffettletter: 버핏 마지막 편지 원문 정리. 젠슨 황 사과 메일(20261109-jensenletter) 메일 상자 카드 틀을 원본 이미지에서 재서 다시 그림.
표지 = 사진 꽉 + 아래 어둡게 + 얇은 줄/굵은 줄 + 로고. 안쪽 = 노란 꼬리표 → 굵은 따옴표 제목 → 메일 상자(From/To, 영어 원문, 노란 짧은 줄, 우리 번역) → 회색 출처 → 노란 소제목 + 본문 → 하단 로고.
강조: 제목·출처 밖 글은 '작은따옴표', 상자 안 번역은 [대괄호]가 노랑."""
import json, re, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

D = Path(__file__).parent; R = D.parents[1]
W, H = 1080, 1350; YE = (255, 216, 77); FG = (255, 255, 255); BG = (10, 10, 12)
GR = (150, 152, 160); EN = (205, 207, 214); BOX = (24, 25, 30); LINE = (58, 60, 66)
F = lambda w, s: ImageFont.truetype(str(R / f"assets/fonts/Pretendard-{w}.otf"), s)
X0, X1 = 90, 990


def toks(text, mark):
    """'강조' 또는 [강조] 구간을 (글, 노랑?) 토큰으로."""
    if mark == "'":
        parts = re.split(r"('[^']*')", text); return [(p.strip("'"), p.startswith("'")) for p in parts if p]
    parts = re.split(r"(\[[^\]]*\])", text); return [(p.strip("[]"), p.startswith("[")) for p in parts if p]


def wrap(d, text, font, width, mark="["):
    """줄바꿈(단어 단위, \n 강제). 반환: 줄마다 [(글,노랑)]."""
    out = []
    for para in text.split("\n"):
        words = []  # (word, hl) 공백 포함 단위
        for t, hl in toks(para, mark):
            for w in re.split(r"(\s+)", t):
                if w: words.append((w, hl))
        line, lw = [], 0
        for w, hl in words:
            ww = d.textlength(w, font=font)
            if line and not w.isspace() and lw + ww > width:
                while line and line[-1][0].isspace(): lw -= d.textlength(line.pop()[0], font=font)
                out.append(line); line, lw = [], 0
            if not line and w.isspace(): continue
            line.append((w, hl)); lw += ww
        out.append(line)
    return out


def draw_lines(d, lines, x, y, font, lh, base, center=False):
    for ln in lines:
        tw = sum(d.textlength(t, font=font) for t, _ in ln)
        cx = (W - tw) / 2 if center else x
        for t, hl in ln:
            d.text((cx, y), t, font=font, fill=YE if hl else base, anchor="ls"); cx += d.textlength(t, font=font)
        y += lh
    return y


def logo(im, h=40, bottom=44):
    lg = Image.open(R / "brand/logo_typo_A.png").convert("RGBA"); lw = int(lg.width * h / lg.height)
    lg = lg.resize((lw, h), Image.LANCZOS); im.paste(lg, ((W - lw) // 2, H - bottom - h), lg)


def cover(s):
    im = ImageOps.fit(Image.open(D / s["photo"]).convert("RGB"), (W, H), Image.LANCZOS, centering=tuple(s.get("focus", (.5, .3))))
    if s.get("bw"): im = ImageOps.grayscale(im).convert("RGB")
    g = Image.new("L", (1, H)); 
    for yy in range(H):
        a = max(0, (yy - H * .45) / (H * .55)); g.putpixel((0, yy), int(255 * min(1, a * 1.15) ** 1.2 * .93))
    im = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), im, g.resize((W, H)))
    d = ImageDraw.Draw(im)
    l1, l2 = s["t"].split("\n")
    draw_lines(d, wrap(d, l1, F("Medium", 44), 1000, "'"), 0, 1075, F("Medium", 44), 60, (235, 235, 238), True)
    draw_lines(d, wrap(d, l2, F("Black", 68), 1000, "'"), 0, 1163, F("Black", 68), 80, FG, True)
    logo(im, 52, 46); return im


def mail(s):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    fl, ft, fen, fko = F("SemiBold", 32), F("Black", 62), F("Medium", 36), F("SemiBold", 34)
    fsrc, fsub, fb = F("Medium", 24), F("ExtraBold", 32), F("Medium", 32)
    iw = X1 - X0 - 72
    tl = wrap(d, s["title"], ft, X1 - X0, "'"); en = wrap(d, s["en"], fen, iw); ko = wrap(d, s["ko"], fko, iw)
    bl = wrap(d, s.get("body", ""), fb, X1 - X0, "'") if s.get("body") else []
    box_h = 36 + 50 + 1 + 34 + len(en) * 53 + 30 + 4 + 34 + len(ko) * 55 + 18
    total = 0 + 48 + len(tl) * 78 + 30 + box_h + 50 + (40 + 48 + len(bl) * 52 if bl else 0)
    y = max(150, (H - 110 - total) / 2 + 20)
    d.text((X0, y + 34), s["label"], font=fl, fill=YE, anchor="ls"); y += 48
    y = draw_lines(d, tl, X0, y + 62, ft, 78, FG) - 62 + 6
    by0 = y + 24
    d.rounded_rectangle((X0, by0, X1, by0 + box_h), 28, fill=BOX, outline=LINE, width=2)
    x = X0 + 36; yy = by0 + 36 + 26
    d.text((x, yy), "From", font=F("Medium", 26), fill=GR, anchor="ls")
    d.text((x + d.textlength("From", font=F("Medium", 26)) + 22, yy), s.get("from", "Warren E. Buffett"), font=F("ExtraBold", 28), fill=FG, anchor="ls")
    to = s.get("to", "버크셔 주주들"); tf = F("Medium", 26)
    tw = d.textlength("To  " + to, font=tf); d.text((X1 - 36 - tw, yy), "To  " + to, font=tf, fill=GR, anchor="ls")
    yy = by0 + 36 + 50; d.line((x, yy, X1 - 36, yy), fill=LINE, width=2)
    yy += 34 + 36
    yy = draw_lines(d, en, x, yy, fen, 53, EN)
    yy += 30 - 53 + 22
    d.rectangle((x, yy, x + 56, yy + 3), fill=YE); yy += 4 + 34 + 34
    draw_lines(d, ko, x, yy, fko, 55, FG)
    y = by0 + box_h + 38
    d.text((X0, y), s["src"], font=fsrc, fill=(128, 130, 138), anchor="ls"); y += 12
    if bl:
        y += 72; d.text((X0, y), s["sub"], font=fsub, fill=YE, anchor="ls"); y += 60
        draw_lines(d, bl, X0, y, fb, 52, (232, 232, 236))
    logo(im); return im


def listcard(s):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    ft = F("Black", 62); tl = wrap(d, s["title"], ft, X1 - X0, "'")
    y = 140; d.text((X0, y), s["label"], font=F("SemiBold", 32), fill=YE, anchor="ls")
    y = draw_lines(d, tl, X0, y + 90, ft, 78, FG) - 78 + 60
    for i, (head, body) in enumerate(s["items"]):
        bh = 236; d.rounded_rectangle((X0, y, X1, y + bh), 28, fill=BOX, outline=LINE, width=2)
        d.text((X0 + 38, y + 88), f"{i+1:02d}", font=F("Black", 60), fill=YE, anchor="ls")
        d.text((X0 + 150, y + 84), head, font=F("ExtraBold", 44), fill=FG, anchor="ls")
        draw_lines(d, wrap(d, body, F("Medium", 31), X1 - X0 - 190, "'"), X0 + 150, y + 150, F("Medium", 31), 48, (232, 232, 236))
        y += bh + 26
    d.text((X0, y + 26), s["foot"], font=F("Medium", 24), fill=(128, 130, 138), anchor="ls")
    logo(im); return im


if __name__ == "__main__":
    spec = json.load(open(D / "slides.json")); out = D / (sys.argv[1] if len(sys.argv) > 1 else ".")
    out.mkdir(exist_ok=True); ims = []
    for i, s in enumerate(spec["slides"], 1):
        im = {"cover": cover, "mail": mail, "list": listcard}[s["kind"]](s); im.save(out / f"{i:02d}.jpg", quality=93); ims.append(im)
    for k, c in enumerate(spec.get("covers", [])):
        cover({**spec["slides"][0], "t": c}).save(out / f"cover_{chr(65+k)}.jpg", quality=93)
    sc = .3; w, h = int(W * sc), int(H * sc); n = len(ims); cols = 4
    a = Image.new("RGB", (w * cols, h * ((n + cols - 1) // cols)), (40, 40, 40))
    for k, im in enumerate(ims): a.paste(im.resize((w, h)), ((k % cols) * w, (k // cols) * h))
    a.save(out / "all.jpg", quality=90); print("ok", n)
