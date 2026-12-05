"""20261204-techspeed-reel: 인류 기술 발전 간격 모션그래픽 릴스(1080x1920, 30fps, 약 27초, 내레이션 없음).
단계마다 화면 시간이 3.2초 → 0.85초로 줄어 '점점 빨라지는' 걸 영상 속도로 보여준다.
사용: python media/20261204-techspeed-reel/build_reel.py [frames 0.5,3.0,...]   (frames = 검수용 정지 화면만 뽑기)
"""
import math
import subprocess
import sys
import wave
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

D = Path(__file__).resolve().parent
R = D.parents[1]
sys.path.insert(0, str(R / "scripts"))
sys.path.insert(0, str(R / "media/20261204-techspeed"))
from xpost_cards import F as _F  # noqa: E402
import build as b1  # noqa: E402

W, H, FPS = 1080, 1920, 30
YE, WHITE, MU, DIM = (255, 216, 77), (255, 255, 255), (150, 156, 164), (96, 100, 108)
C = R / "media/20261204-techspeed/cand"
F = lru_cache(None)(_F)

STEPS = [  # 꼬리표, 햇수, 연도 줄, 사진, 화면 시간(초)
    ("불 → 농업", 990000, "100만 년 전 ~ 기원전 1만 년", "plow", 3.2),
    ("농업 → 철기", 8800, "기원전 1만 년 ~ 기원전 1200년", "iron", 2.6),
    ("철기 → 인쇄술", 2650, "기원전 1200년 ~ 1450년", "guten", 2.3),
    ("인쇄술 → 증기기관", 320, "1450년 ~ 1769년", "watt", 2.0),
    ("증기기관 → 전기", 113, "1769년 ~ 1882년", "edison", 1.7),
    ("전기 → 컴퓨터", 64, "1882년 ~ 1946년", "eniac", 1.4),
    ("컴퓨터 → 인터넷", 45, "1946년 ~ 1991년", "next", 1.2),
    ("인터넷 → 스마트폰", 16, "1991년 ~ 2007년", "iphone", 1.0),
    ("스마트폰 → 챗GPT", 15, "2007년 ~ 2022년", "chatgpt", 0.85),
    ("챗GPT → 수학 난제", 3.5, "2022년 ~ 2026년", "erdos", 3.75),
]
T0 = [0.0]
for s in STEPS:
    T0.append(T0[-1] + s[4])
T_SCALE = T0[-1]          # 실제 비율 장면 시작
T_END = T_SCALE + 5.6     # 마지막 질문 시작
DUR = T_END + 2.2
PX, PY, PW, PH = 90, 300, 900, 600


def ease(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def photos():
    p = b1.prep()
    for k in ("plow", "guten", "watt"):
        p[k] = Image.open(C / f"{k}.jpg").convert("RGB")
    iron = C / "iron1.jpg"
    p["iron"] = Image.open(iron).convert("RGB") if iron.exists() else Image.new("RGB", (900, 600), (60, 40, 30))
    cen = {"plow": (0.35, 0.5), "edison": (0.5, 0.35), "next": (0.5, 0.4), "watt": (0.6, 0.5), "guten": (0.5, 0.45), "iron": (0.5, 0.72)}
    m = Image.new("L", (PW, PH), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, PW - 1, PH - 1), 28, fill=255)
    out = {}
    for k, im in p.items():
        im = ImageOps.fit(im, (PW, PH), Image.LANCZOS, centering=cen.get(k, (0.5, 0.5))).convert("RGBA")
        im.putalpha(m)
        out[k] = im
    return out


def bg():
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    g = np.exp(-(((xx - W / 2) / 700) ** 2 + ((yy - 520) / 620) ** 2))
    a = np.zeros((H, W, 3))
    a[..., 0] = 10 + 26 * g
    a[..., 1] = 10 + 20 * g
    a[..., 2] = 13 + 10 * g
    return Image.fromarray(a.astype("uint8"))


def logo_img(h):
    lg = Image.open(R / "brand/logo_typo_A.png").convert("RGBA")
    return lg.resize((round(lg.width * h / lg.height), h), Image.LANCZOS)


def ctext(d, y, text, font, fill, cx=W // 2):
    d.text((cx - d.textlength(text, font=font) / 2, y), text, font=font, fill=fill)


def fmt(v):
    if v >= 10000:
        return f"{int(v // 10000)}만"
    return f"{int(v):,}"


def number(d, y, big, unit, size, cx=W // 2):
    fb, fu = F("Black", size), F("Black", round(size * 0.5))
    wb, wu = d.textlength(big, font=fb), d.textlength(unit, font=fu) + 20
    x = cx - (wb + wu) / 2
    d.text((x, y), big, font=fb, fill=WHITE)
    d.text((x + wb + 20, y + round(size * 0.42)), unit, font=fu, fill=YE)


def ratio_txt(prev, val):
    r = prev / val
    return f"직전의 1/{r:.0f}" if r >= 10 else f"직전의 1/{r:.1f}"


def columns(d, i, grow, last=False):
    """아래 막대 두 줄(실제 비율): 회색 = 직전 단계(꽉 찬 길이), 노랑 = 지금 단계(직전 대비 실제 길이)."""
    x0, x1, y1, y2, bh = 110, 900, 1382, 1452, 46
    val = STEPS[i][1]
    fv = F("Black", 30)
    if last:
        y1, y2 = y1 + 40, y2 + 40
    if i == 0:
        w = (x1 - x0) * grow
        d.rounded_rectangle((x0, y2, x0 + max(8, w), y2 + bh), 6, fill=YE)
        return
    prev = STEPS[i - 1][1]
    d.rounded_rectangle((x0, y1, x1, y1 + bh), 6, fill=(92, 96, 104))
    d.text((x0 + 16, y1 + 5), f"직전 단계 {fmt(prev)}년", font=fv, fill=(14, 14, 16))
    w = max(6, (x1 - x0) * val / prev * grow)
    d.rounded_rectangle((x0, y2, x0 + w, y2 + bh), 6, fill=YE)
    vt = "3년 반" if val == 3.5 else f"{fmt(val)}년"
    txt = f"{vt} · {ratio_txt(prev, val)}"
    tw = d.textlength(txt, font=fv)
    if x0 + w + 16 + tw <= x1 + 60:
        d.text((x0 + w + 16, y2 + 5), txt, font=fv, fill=YE)
    else:  # 막대가 길면 글자를 막대 안에
        d.text((x0 + 16, y2 + 5), txt, font=fv, fill=(14, 14, 16))


def tag(d, y, text, alpha_im=None):
    f = F("Black", 40)
    w = d.textlength(text, font=f)
    d.rounded_rectangle((W / 2 - w / 2 - 26, y, W / 2 + w / 2 + 26, y + 68), 8, fill=YE)
    d.text((W / 2 - w / 2, y + 10), text, font=f, fill=(12, 12, 14))


def frame(t, P, BG, LG):
    im = BG.copy()
    d = ImageDraw.Draw(im)
    if t < T_SCALE:
        i = max(k for k in range(len(STEPS)) if T0[k] <= t)
        lab, val, rng, pic, dur = STEPS[i]
        u = t - T0[i]
        last = i == len(STEPS) - 1
        im.alpha_composite(LG, ((W - LG.width) // 2, 150)) if im.mode == "RGBA" else im.paste(LG, ((W - LG.width) // 2, 150), LG)
        ctext(d, 222, "다음 혁명까지 걸린 시간", F("SemiBold", 34), MU)
        # 사진: 오른쪽에서 밀고 들어오고, 앞 사진은 왼쪽으로 밀려난다
        tr = min(0.32, dur * 0.3)
        k = ease(u / tr)
        if i == 0:  # 훅: 숫자가 먼저 달리고 사진은 뒤늦게 튀어나온다
            k = ease((u - 1.7) / 0.4)
            if k > 0:
                ph = P[pic].resize((round(PW * (0.9 + 0.1 * k)), round(PH * (0.9 + 0.1 * k))))
                ph.putalpha(ph.split()[3].point(lambda v: int(v * k)))
                im.paste(ph, (PX + (PW - ph.width) // 2, PY + (PH - ph.height) // 2), ph)
            else:
                ctext(d, 470, "불을 다룬 인류가", F("Medium", 62), WHITE)
                ctext(d, 560, "농사를 짓기까지", F("Black", 78), WHITE)
        else:
            off = round((1 - k) * (W + 40))
            if k < 1:
                im.paste(P[STEPS[i - 1][3]], (PX - round(k * (W + 40)), PY), P[STEPS[i - 1][3]])
            im.paste(P[pic], (PX + off, PY), P[pic])
        d = ImageDraw.Draw(im)
        # 꼬리표·숫자·연도
        cnt = ease(u / (2.3 if i == 0 else dur * 0.55))
        if i == 0:
            cnt = min(1.0, (u / 2.3)) ** 2.2  # 처음엔 천천히, 갈수록 미친 듯이
        tag(d, 965, lab)
        if last:
            pop = ease(u / 0.35)
            size = round(280 - 80 * pop)
            ctext(d, 1058, "고작", F("Black", 54), YE)
            number(d, 1092, "3", "년 반", size)
            ctext(d, 1298, "AI가 80년 수학 난제를 깨기까지", F("SemiBold", 40), WHITE)
            if u > 1.2:
                ctext(d, 1560, "오픈AI 발표(2026.5) · 1946년 에르되시 추측 반증", F("Medium", 26), DIM)
        else:
            number(d, 1050, fmt(max(1, val * cnt)), "년", 190)
            ctext(d, 1290, rng, F("Medium", 38), MU)
        columns(d, i, ease(u / (dur * 0.6)), last)
        if last and u < 0.25:  # 급정지 번쩍
            fl = Image.new("RGB", im.size, (255, 255, 255))
            im = Image.blend(im, fl, 0.55 * (1 - u / 0.25))
        return im
    if t < T_END:
        u = t - T_SCALE
        g = ease(u / 0.9)
        d.rounded_rectangle((70, H - round(H * g), 118, H), 0, fill=YE)
        x0 = 190
        if u > 0.3:
            d.text((x0, 330), "이 노란 막대가", font=F("Medium", 56), fill=WHITE)
            d.text((x0, 410), "99만 년이라면", font=F("Black", 84), fill=YE)
        rows = [("농업 → 철기  8,800년", 17, "17픽셀"), ("철기 → 인쇄술  2,650년", 5, "5픽셀"), ("인쇄술 → 증기기관  320년", 1, "0.6픽셀")]
        for k, (lab, px, txt) in enumerate(rows):
            if u > 1.3 + k * 0.55:
                y = 640 + k * 130
                d.rectangle((x0, y + 52 - px, x0 + 48, y + 52), fill=YE)
                d.text((x0 + 80, y - 8), lab, font=F("SemiBold", 38), fill=MU)
                d.text((x0 + 80, y + 40), txt, font=F("Black", 48), fill=WHITE)
        if u > 3.1:
            k = ease((u - 3.1) / 0.35)
            d.text((x0, 1070), "AI가 난제를 깨기까지 3년 반은", font=F("SemiBold", 44), fill=WHITE)
            d.text((x0, 1140), "0.007", font=F("Black", round(150 + 50 * k)), fill=YE)
            d.text((x0 + 6, 1390), "픽셀", font=F("Black", 84), fill=WHITE)
        if u > 4.0:
            d.text((x0, 1520), "화면에 찍히지도 않습니다", font=F("SemiBold", 40), fill=MU)
        return im
    u = t - T_END
    k = ease(u / 0.4)
    ctext(d, 700 + round(30 * (1 - k)), "다음 혁명까지는", F("Medium", 72), WHITE)
    fb, fu = F("Black", 170), F("Black", 110)
    wq, wu = d.textlength("?", font=fb), d.textlength("년", font=fu)
    x = W / 2 - (wq + 24 + wu) / 2
    d.text((x, 830), "?", font=fb, fill=YE)
    d.text((x + wq + 24, 884), "년", font=fu, fill=WHITE)
    if int(u * 2.5) % 2 == 0:  # 깜빡이는 커서
        d.rectangle((x + wq + 24 + wu + 18, 900, x + wq + 24 + wu + 28, 1010), fill=YE)
    lg = logo_img(56)
    im.paste(lg, ((W - lg.width) // 2, 1130), lg)
    return im


def audio(path):
    sr = 48000
    a = np.zeros(int(DUR * sr) + sr)

    def add(t, sig):
        s = int(t * sr)
        a[s:s + len(sig)] += sig

    def tick(freq, vol=0.5, ln=0.07):
        x = np.arange(int(ln * sr)) / sr
        return vol * np.sin(2 * math.pi * freq * x) * np.exp(-x * 70)

    def boom(vol=0.9):
        x = np.arange(int(1.6 * sr)) / sr
        return vol * np.sin(2 * math.pi * (70 - 25 * x) * x) * np.exp(-x * 3.2)

    # 훅: 카운터가 빨라지는 틱
    t = 0.05
    while t < 2.3:
        add(t, tick(900 + 500 * (t / 2.3), 0.22, 0.03))
        t += 0.16 - 0.125 * (t / 2.3)
    for i in range(1, len(STEPS) - 1):
        add(T0[i], tick(520 + i * 70, 0.6))
        n = max(2, int(STEPS[i][4] * 0.55 / 0.06))
        for k in range(n):
            add(T0[i] + 0.08 + k * 0.06, tick(1300 + i * 60, 0.12, 0.02))
    add(T0[-2], boom())
    add(T_SCALE, tick(300, 0.5, 0.25))
    for k in range(3):
        add(T_SCALE + 1.3 + k * 0.55, tick(700 + 120 * k, 0.45))
    add(T_SCALE + 3.1, boom(0.7))
    add(T_END, tick(880, 0.4, 0.12))
    a = np.clip(a, -1, 1)[: int(DUR * sr)]
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes((a * 32000).astype("<i2").tobytes())


def main():
    P, BG, LG = photos(), bg(), logo_img(40)
    if len(sys.argv) > 2 and sys.argv[1] == "frames":
        ts = [float(x) for x in sys.argv[2].split(",")]
        ims = [frame(t, P, BG, LG).resize((360, 640)) for t in ts]
        sheet = Image.new("RGB", (360 * len(ims), 640))
        for k, x in enumerate(ims):
            sheet.paste(x, (k * 360, 0))
        sheet.save("/tmp/reel_sheet.jpg", quality=85)
        return
    wav = D / "sfx.wav"
    audio(wav)
    out = D / "reel.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", str(wav), "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart", "-shortest", str(out)], stdin=subprocess.PIPE)
    for n in range(int(DUR * FPS)):
        ff.stdin.write(frame(n / FPS, P, BG, LG).tobytes())
    ff.stdin.close()
    ff.wait()
    wav.unlink()
    print(out, DUR)


if __name__ == "__main__":
    main()
