"""20261209-yuhaai 자료화면 직접 그리기 (유출 사진 대신 빈 흑백 네컷 틀, 제작 기록 흐름도, 30분 vs 일주일)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont
R = Path(__file__).resolve().parents[2]; D = Path(__file__).resolve().parent / "src"
F = lambda w, s: ImageFont.truetype(str(R / f"assets/fonts/Pretendard-{w}.otf"), s)

def fourcut(w=420, path="fourcut.png", label=True):
    """빈 흑백 인생네컷 틀: 세로 4칸, 각 칸은 회색 그라데이션 + 하트 두 개(얼굴 가림 자리)."""
    m = 26; cw = w - 2 * m; ch = round(cw * 0.68); h = m + 4 * ch + 3 * 18 + 120
    im = Image.new("RGB", (w, h), (14, 14, 14)); d = ImageDraw.Draw(im)
    for i in range(4):
        y = m + i * (ch + 18)
        cell = Image.new("L", (cw, ch))
        for yy in range(ch):
            ImageDraw.Draw(cell).line([(0, yy), (cw, yy)], fill=int(150 - 60 * yy / ch))
        im.paste(Image.merge("RGB", [cell] * 3), (m, y))
        for k, cx in enumerate((m + cw * 0.36, m + cw * 0.64)):  # 두 사람 실루엣 + 하트
            cy = y + ch * 0.48
            d.ellipse((cx - 34, cy - 40, cx + 34, cy + 30), fill=(70, 70, 70))
            d.rounded_rectangle((cx - 62, cy + 30, cx + 62, y + ch), 40, fill=(70, 70, 70))
            hs = 30; hx, hy = cx, cy - 6
            d.ellipse((hx - hs, hy - hs * .7, hx, hy + hs * .3), fill=(255, 255, 255))
            d.ellipse((hx, hy - hs * .7, hx + hs, hy + hs * .3), fill=(255, 255, 255))
            d.polygon([(hx - hs * .98, hy - hs * .05), (hx + hs * .98, hy - hs * .05), (hx, hy + hs * 1.05)], fill=(255, 255, 255))
    if label:
        f = F("SemiBold", 28); t = "흑백 포토부스 커플 스냅샷.png"
        tw = d.textlength(t, font=f); d.text(((w - tw) / 2, h - 82), t, font=f, fill=(225, 225, 225))
    im.save(D / path); return im

def flow():
    """제작 기록 순서: 어도비 AI 합성 → ChatGPT 이미지 생성 → 포토샵 (12월 2일 하루 안)."""
    W, H = 900, 620; im = Image.new("RGB", (W, H), (18, 18, 20)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, W - 1, H - 1), 26, outline=(60, 60, 66), width=2)
    d.text((50, 40), "사진 제작 기록 (C2PA)", font=F("ExtraBold", 36), fill=(255, 216, 77))
    d.text((50, 92), "파일명: 흑백 포토부스 커플 스냅샷.png", font=F("Medium", 28), fill=(170, 175, 182))
    steps = [("1", "어도비 AI 합성", "Adobe 생성형 AI"), ("2", "ChatGPT 이미지 생성", "'열람'이 아니라 '새로 만듦'"), ("3", "포토샵 편집", "마지막 손질")]
    y = 170
    for i, (n, a, b) in enumerate(steps):
        d.rounded_rectangle((50, y, W - 50, y + 100), 20, fill=(34, 34, 38))
        d.ellipse((74, y + 22, 130, y + 78), fill=(255, 216, 77)); d.text((102, y + 50), n, font=F("Black", 32), fill=(0, 0, 0), anchor="mm")
        d.text((156, y + 22), a, font=F("ExtraBold", 36), fill=(248, 248, 248))
        d.text((156, y + 64), b, font=F("Medium", 24), fill=(160, 165, 172))
        if i < 2: d.polygon([(W / 2 - 16, y + 108), (W / 2 + 16, y + 108), (W / 2, y + 126)], fill=(255, 216, 77))
        y += 134
    d.text((W / 2, H - 46), "전부 12월 2일 하루 안의 기록", font=F("ExtraBold", 30), fill=(255, 216, 77), anchor="mm")
    im.save(D / "flow.png")

def versus():
    W, H = 900, 560; im = Image.new("RGB", (W, H), (0, 0, 0)); d = ImageDraw.Draw(im)
    for x0, big, unit, cap, col in ((40, "30", "분", "AI로 만드는 데", (255, 216, 77)), (470, "7", "일", "가짜라고 밝히는 데", (248, 248, 248))):
        d.rounded_rectangle((x0, 40, x0 + 390, H - 40), 28, fill=(26, 26, 30), outline=col, width=3)
        d.text((x0 + 195, 130), cap, font=F("SemiBold", 34), fill=(180, 184, 190), anchor="mm")
        fb = F("Black", 190); fu = F("Black", 70)
        bw = d.textlength(big, font=fb); uw = d.textlength(unit, font=fu); sx = x0 + 195 - (bw + uw + 8) / 2
        d.text((sx, 330), big, font=fb, fill=col, anchor="ls"); d.text((sx + bw + 8, 330), unit, font=fu, fill=col, anchor="ls")
        d.text((x0 + 195, 420), "단 한 장" if x0 == 40 else "그동안 탈퇴 요구", font=F("Medium", 30), fill=(150, 156, 164), anchor="mm")
    im.save(D / "versus.png")

D.mkdir(exist_ok=True); fourcut(); fourcut(360, "fourcut_cover.png", label=False); flow(); versus(); print("ok")

def sm_notice():
    W, H = 900, 620; im = Image.new("RGB", (W, H), (248, 247, 243)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, W - 1, H - 1), 26, outline=(220, 218, 210), width=2)
    d.text((50, 44), "SM엔터테인먼트 공지 (12.07)", font=F("ExtraBold", 36), fill=(20, 20, 20))
    d.line((50, 104, W - 50, 104), fill=(210, 208, 200), width=2)
    items = ["사생 2명, 숙소에 여러 차례 무단 침입", "개인 소지품 절도 → 경찰 신고·고소", "키링에서 GPS 위치추적기 발견", "접근금지 어기고 현행범 체포, 유치장 1개월"]
    y = 136
    for t in items:
        d.ellipse((52, y + 8, 76, y + 32), fill=(255, 216, 77)); d.text((96, y), t, font=F("SemiBold", 32), fill=(30, 30, 30)); y += 70
    d.rounded_rectangle((40, H - 150, W - 40, H - 40), 18, fill=(20, 20, 20))
    d.text((W / 2, H - 95), "\"해당 이미지 및 관련 내용들은 모두 사실이 아니다\"", font=F("ExtraBold", 30), fill=(255, 216, 77), anchor="mm")
    im.save(D / "sm_notice.png")

def equation():
    W, H = 900, 560; im = Image.new("RGB", (W, H), (0, 0, 0)); d = ImageDraw.Draw(im)
    for x0, head, mark, sub, col in ((40, "훔쳐 간 것", "진짜", "숙소 침입·소지품 절도", (248, 248, 248)), (470, "커플 사진", "AI 추정", "제작 기록에 ChatGPT", (255, 216, 77))):
        d.rounded_rectangle((x0, 40, x0 + 390, H - 40), 28, fill=(26, 26, 30), outline=col, width=3)
        d.text((x0 + 195, 130), head, font=F("SemiBold", 38), fill=(190, 194, 200), anchor="mm")
        d.text((x0 + 195, 270), mark, font=F("Black", 96), fill=col, anchor="mm")
        d.text((x0 + 195, 410), sub, font=F("Medium", 28), fill=(150, 156, 164), anchor="mm")
    d.text((W / 2, 270), "+", font=F("Black", 80), fill=(120, 120, 120), anchor="mm")
    im.save(D / "equation.png")

def confused():
    """빈 네컷 틀 + 물음표 (헷갈림 장)."""
    base = Image.open(D / "fourcut.png"); im = Image.new("RGB", (900, 620), (0, 0, 0))
    s = base.resize((round(base.width * 600 / base.height), 600)); im.paste(s, ((900 - s.width) // 2, 10))
    im.save(D / "confused.png")

sm_notice(); equation(); confused(); print("ok2")

def annotated():
    """2장: 빈 네컷 틀 + 당시 지적된 AI 의혹 포인트(아티브 12.07 보도 기준: QR코드 뭉개짐, 손 모양 어색, 얼굴 하트 가림)."""
    W, H = 1000, 640; im = Image.new("RGB", (W, H), (0, 0, 0)); d = ImageDraw.Draw(im)
    fc = Image.open(D / "fourcut.png"); s = fc.resize((round(fc.width * 620 / fc.height), 620)); fx = (W - s.width) // 2; im.paste(s, (fx, 10))
    # 틀 위쪽에 뭉개진 QR 자리 표시
    qx, qy = fx + s.width - 70, 18; d.rectangle((qx, qy, qx + 50, qy + 50), fill=(200, 200, 200))
    for i in range(0, 50, 7):
        for j in range(0, 50, 7):
            if (i * 3 + j * 5) % 11 < 5: d.rectangle((qx + i, qy + j, qx + i + 6, qy + j + 6), fill=(90, 90, 90))
    YE = (255, 216, 77); f = F("ExtraBold", 30); fs = F("Medium", 24)
    notes = [((fx - 20, 70), "left", "QR코드가 뭉개져", "인식이 안 됨", (qx, qy + 25)),
             ((fx - 20, 330), "left", "얼굴은 하트로 가림", "모자 쓴 남자 + 긴 머리 여자", (fx + s.width * 0.36, 150)),
             ((fx + s.width + 20, 240), "right", "손 모양이 어색", "AI 합성 의혹 처음 나온 곳", (fx + s.width * 0.6, 420))]
    for (x, y), side, t1, t2, (tx, ty) in notes:
        tw = max(d.textlength(t1, font=f), d.textlength(t2, font=fs))
        bx = x - tw - 24 if side == "left" else x
        d.rounded_rectangle((bx, y, bx + tw + 24, y + 86), 14, fill=(24, 24, 28), outline=YE, width=2)
        d.text((bx + 12, y + 10), t1, font=f, fill=YE); d.text((bx + 12, y + 50), t2, font=fs, fill=(200, 204, 210))
        ax = bx + tw + 24 if side == "left" else bx
        d.line((ax, y + 43, tx, ty), fill=YE, width=3); d.ellipse((tx - 7, ty - 7, tx + 7, ty + 7), fill=YE)
    im.save(D / "annotated.png")

annotated(); print("ok3")
