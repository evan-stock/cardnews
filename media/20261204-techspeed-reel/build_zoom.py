"""20261204-techspeed-reel v2: '끊김 없는 줌인 다이브' 모션그래픽(1080x1920, 30fps, 내레이션 없음).
하나의 시간축(100만 년 전 → 2026년)을 카메라가 멈추지 않고 파고든다. 매 정지 화면은 '이 혁명 → 다음 혁명' 간격이
화면을 꽉 채우는 실제 비율이고, 위 눈금(화면에 담긴 시간)이 100만 년 → 3년 반으로 줄어든다. 별빛·눈금이 뒤로 쏟아져 속도감을 낸다.
사용: python media/20261204-techspeed-reel/build_zoom.py [frames 0.5,3.0,...]
"""
import math
import subprocess
import sys
import wave
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageOps

D = Path(__file__).resolve().parent
R = D.parents[1]
sys.path.insert(0, str(R / "scripts"))
sys.path.insert(0, str(R / "media/20261204-techspeed"))
from xpost_cards import F as _F  # noqa: E402
import build as b1  # noqa: E402

W, H, FPS = 1080, 1920, 30
YE, WHITE, MU = (255, 216, 77), (255, 255, 255), (150, 156, 164)
C = R / "media/20261204-techspeed/cand"
F = lru_cache(None)(_F)
RY = 900            # 시간축 높이
XL, XR = 200, 880   # 정지 화면에서 '이 혁명'·'다음 혁명' 자리
CD = 380            # 사진 원 지름

# 이름, 연도 표시, 사진, 지금(2026.5)으로부터 몇 년 전
EV = [("불", "100만 년 전", "fire"), ("농업 혁명", "기원전 1만 년", "plow"), ("철기", "기원전 1200년", "iron"),
      ("인쇄술", "1450년", "guten"), ("증기기관", "1769년", "watt"), ("전기", "1882년", "edison"),
      ("컴퓨터", "1946년", "eniac"), ("인터넷", "1991년", "next"), ("아이폰", "2007년", "iphone"),
      ("챗GPT", "2022년", "chatgpt"), ("AI, 80년 난제 반증", "2026년", "erdos")]
GAP = [990000, 8800, 2650, 320, 113, 64, 45, 16, 15, 3.5]
GAPT = [("99만", "년"), ("8,800", "년"), ("2,650", "년"), ("320", "년"), ("113", "년"), ("64", "년"), ("45", "년"), ("16", "년"), ("15", "년"), ("3", "년 반")]
AGO = [sum(GAP[k:]) for k in range(len(GAP))] + [0.0]
HOLD = [1.7, 1.3, 1.1, 1.0, 0.9, 0.8, 0.7, 0.6, 0.6, 3.2]
INTRO = 0.6
SEG = []  # (종류, 시작, 길이, k)
_t = INTRO
for k in range(10):
    SEG.append(("hold", _t, HOLD[k], k))
    _t += HOLD[k]
    if k < 9:
        dz = max(0.45, math.log10(GAP[k] / GAP[k + 1]) / 0.5)
        SEG.append(("zoom", _t, dz, k))
        _t += dz
T_BACK = _t
BACK, BACK_HOLD, OUTRO = 2.0, 2.8, 2.2
DUR = T_BACK + BACK + BACK_HOLD + OUTRO


def sstep(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def ease(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def cam_hold(k):
    """정지 화면 k: 혁명 k가 XL, 다음 혁명이 XR. 반환 = (기준 혁명 번호, 그 혁명의 화면 x, 1px당 햇수)."""
    return k + 1, XR, GAP[k] / (XR - XL)


def camera(t):
    """반환: (focus 번호, focus x, 1px당 햇수, 상태 이름, k, 진행률 u초, 구간 길이)."""
    if t < INTRO:
        j, x, s = cam_hold(0)
        return j, x, s, "hold", 0, 0.0, HOLD[0]
    for kind, t0, dur, k in SEG:
        if t0 <= t < t0 + dur:
            if kind == "hold":
                j, x, s = cam_hold(k)
                return j, x, s, "hold", k, t - t0, dur
            p = sstep((t - t0) / dur)
            s0, s1 = GAP[k] / (XR - XL), GAP[k + 1] / (XR - XL)
            s = math.exp(math.log(s0) + (math.log(s1) - math.log(s0)) * p)
            return k + 1, XR + (XL - XR) * p, s, "zoom", k, t - t0, dur
    u = t - T_BACK
    if u < BACK:  # 끝까지 뒤로 빠진다(혁명 10 기준으로 100만 년 화면까지)
        p = sstep(u / BACK)
        s0, s1 = GAP[9] / (XR - XL), GAP[0] / (XR - XL)
        s = math.exp(math.log(s0) + (math.log(s1) - math.log(s0)) * p)
        return 10, XR, s, "back", 9, u, BACK
    return 10, XR, GAP[0] / (XR - XL), "backhold" if u < BACK + BACK_HOLD else "outro", 0, u - BACK, BACK_HOLD


def photos():
    p = b1.prep()
    for k in ("plow", "guten", "watt", "iron1"):
        p[k.replace("1", "")] = Image.open(C / f"{k}.jpg").convert("RGB")
    fire = C / "fire.jpg"
    if fire.exists():
        p["fire"] = Image.open(fire).convert("RGB")
    else:  # 사진이 없으면 불빛 구슬
        yy, xx = np.mgrid[0:400, 0:400].astype(float)
        r = np.hypot(xx - 200, yy - 215) / 200
        a = np.zeros((400, 400, 3))
        a[..., 0] = 255 * np.clip(1.25 - r, 0, 1)
        a[..., 1] = 200 * np.clip(0.95 - r * 1.25, 0, 1)
        a[..., 2] = 90 * np.clip(0.5 - r * 1.4, 0, 1)
        p["fire"] = Image.fromarray(a.astype("uint8"))
    cen = {"plow": (0.33, 0.45), "edison": (0.5, 0.3), "next": (0.35, 0.4), "watt": (0.62, 0.45), "iron": (0.5, 0.8),
           "erdos": (0.12, 0.2), "iphone": (0.42, 0.6), "eniac": (0.4, 0.5)}
    big = CD * 2
    m = Image.new("L", (big, big), 0)
    ImageDraw.Draw(m).ellipse((0, 0, big - 1, big - 1), fill=255)
    m = m.resize((CD, CD), Image.LANCZOS)
    out = {}
    for k, im in p.items():
        im = ImageOps.fit(im, (CD, CD), Image.LANCZOS, centering=cen.get(k, (0.5, 0.5))).convert("RGBA")
        im.putalpha(m)
        out[k] = im
    return out


def background():
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    g = np.exp(-(((xx - 760) / 900) ** 2 + ((yy - RY) / 700) ** 2))
    v = 1 - 0.55 * np.clip(np.hypot((xx - W / 2) / (W * 0.75), (yy - H / 2) / (H * 0.75)), 0, 1) ** 2
    a = np.zeros((H, W, 3))
    a[..., 0] = (6 + 16 * g) * v
    a[..., 1] = (8 + 18 * g) * v
    a[..., 2] = (16 + 34 * g) * v
    return Image.fromarray(a.astype("uint8"))


RNG = np.random.default_rng(7)
NS = 1600
S_ANG = RNG.uniform(0, 2 * math.pi, NS)
S_LOG = RNG.uniform(-2.2, 7.4, NS)     # 별마다 고유 '거리'(로그 균등 → 줌 내내 같은 밀도로 쏟아진다)
S_BR = RNG.uniform(0.25, 1.0, NS)
GRAIN = [Image.fromarray(RNG.integers(0, 14, (H // 2, W // 2), dtype=np.uint8)).resize((W, H)).convert("RGB") for _ in range(6)]


def star_xy(fx, s):
    r = (10 ** S_LOG) / s
    return fx + np.cos(S_ANG) * r, RY + np.sin(S_ANG) * r * 1.25, r


def fmt_span(y):
    if y >= 10000:
        return f"{y / 10000:,.0f}만 년"
    if y >= 100:
        return f"{round(y, -1 if y >= 1000 else 0):,.0f}년"
    return f"{y:.0f}년" if y >= 10 else f"{y:.1f}년"


def col(c, a):
    return tuple(int(v * max(0.0, min(1.0, a))) for v in c)


def ctext(d, cx, y, text, font, fill, lo=40, hi=W - 40):
    w = d.textlength(text, font=font)
    x = min(max(cx - w / 2, lo), hi - w)
    d.text((x, y), text, font=font, fill=fill)


def frame(t, P, BG, LG, n=0):
    j, fx, s, state, k, u, dur = camera(t)
    xs = [fx + (AGO[j] - a) / s for a in AGO]  # 혁명들의 화면 x
    pj, pfx, ps, *_ = camera(max(0.0, t - 1 / FPS))
    im = BG.copy()
    G = Image.new("RGB", (W, H), (0, 0, 0))
    g = ImageDraw.Draw(G)
    # 별빛: 기준 혁명에서 사방으로 쏟아진다(앞 프레임 위치까지 선 = 속도감)
    if state != "outro":
        x1, y1, r1 = star_xy(fx, s)
        x0, y0, _ = star_xy(pfx, ps)
        for i in np.nonzero((r1 > 6) & (r1 < 2600) & (x1 > -60) & (x1 < W + 60) & (y1 > -60) & (y1 < H + 60))[0]:
            b = S_BR[i] * min(1.0, r1[i] / 160)
            c = (int(205 * b), int(220 * b), int(255 * b))
            if abs(x1[i] - x0[i]) + abs(y1[i] - y0[i]) > 2.5 and state in ("zoom", "back"):
                g.line((x0[i], y0[i], x1[i], y1[i]), fill=c, width=3 if b > 0.6 else 2)
            else:
                rs = 1.2 + 1.6 * S_BR[i]
                g.ellipse((x1[i] - rs, y1[i] - rs, x1[i] + rs, y1[i] + rs), fill=c)
    fade_all = ease(t / INTRO) if t < INTRO else 1.0
    if state != "outro":
        # 시간축 + 10의 거듭제곱 눈금(줌하면 뒤로 흘러간다)
        g.line((0, RY, W, RY), fill=col((255, 226, 130), 0.9 * fade_all), width=3)
        now_x = xs[10]
        lo = math.floor(math.log10(max(s * 30, 1e-3)))
        for p in range(lo, lo + 4):
            sp = 10 ** p / s  # 눈금 간격(px)
            a = min(1.0, sp / 140)
            if sp < 14:
                continue
            m0 = max(1, int((now_x - W) / sp))
            for m in range(m0, m0 + int(W / sp) + 3):
                x = now_x - m * sp
                if -10 < x < W + 10:
                    major = m % 10 == 0
                    hh = 26 if major else 14
                    g.line((x, RY - hh * a, x, RY + hh * a), fill=col((200, 210, 255), 0.55 * a * fade_all), width=2)
    im = ImageChops.add(im, G.resize((W // 4, H // 4)).filter(ImageFilter.GaussianBlur(5)).resize((W, H)))
    im = ImageChops.add(im, G)
    d = ImageDraw.Draw(im)
    if state == "outro":
        a = ease(u / 0.5) if (u := t - T_BACK - BACK - BACK_HOLD) >= 0 else 0
        ctext(d, W / 2, 720, "다음 혁명까지는", F("Medium", 72), col(WHITE, a))
        fb, fu = F("Black", 190), F("Black", 120)
        wq, wu = d.textlength("?", font=fb), d.textlength("년", font=fu)
        x = W / 2 - (wq + 24 + wu) / 2
        d.text((x, 840), "?", font=fb, fill=col(YE, a))
        d.text((x + wq + 24, 900), "년", font=fu, fill=col(WHITE, a))
        if int(u * 2.5) % 2 == 0:
            d.rectangle((x + wq + wu + 44, 920, x + wq + wu + 54, 1040), fill=col(YE, a))
        lg = LG.resize((round(LG.width * 56 / LG.height), 56))
        im.paste(lg, ((W - lg.width) // 2, 1160), lg)
        return im
    # 혁명 점·사진 원·이름
    for i, (name, year, pic) in reversed(list(enumerate(EV))):
        x = xs[i]
        if x < -400 or x > W + 400:
            continue
        sc = 1.0 if i <= j else sstep((x - xs[i - 1] - 30) / 330)   # 아직 점 속에 있는 혁명은 작게
        if state in ("back", "backhold") and i not in (0,):
            sc *= 1 - sstep(u / (BACK * 0.8)) if state == "back" else 0
        vis = sstep((x + 260) / 260) * sstep((W + 260 - x) / 260) * fade_all
        rr = 9 + 5 * sc
        d.ellipse((x - rr, RY - rr, x + rr, RY + rr), fill=col(YE, vis), outline=col(WHITE, vis), width=3)
        if sc < 0.08 or vis < 0.05:
            continue
        dd = max(8, round(CD * sc ** 0.8))
        cx = min(max(x, 60 + dd / 2), W - 40 - dd / 2) if state == "hold" or sc > 0.9 else x
        cy = RY - 30 - 100 * sc - dd / 2
        d.line((x, RY - rr, cx, cy + dd / 2), fill=col((255, 226, 130), 0.7 * vis * sc), width=2)
        ph = P[pic] if dd == CD else P[pic].resize((dd, dd), Image.BILINEAR)
        if vis * sc < 0.98:
            ph = ph.copy()
            ph.putalpha(ph.split()[3].point(lambda v, q=vis * min(1, sc * 1.6): int(v * q)))
        im.paste(ph, (round(cx - dd / 2), round(cy - dd / 2)), ph)
        d = ImageDraw.Draw(im)
        d.ellipse((cx - dd / 2 - 3, cy - dd / 2 - 3, cx + dd / 2 + 3, cy + dd / 2 + 3), outline=col(YE, vis * sc), width=5)
        if sc > 0.55:
            a = vis * sstep((sc - 0.55) / 0.3)
            ctext(d, cx, RY + 46, name, F("Black", 54), col(WHITE, a))
            ctext(d, cx, RY + 114, year, F("Medium", 32), col(MU, a))
    # 위 눈금: 화면에 담긴 시간
    im.paste(LG, ((W - LG.width) // 2, 118), LG)
    ctext(d, W / 2, 190, "다음 혁명까지 걸린 시간", F("SemiBold", 42), col((225, 228, 236), fade_all))
    # 정지 화면: 두 혁명 사이 간격
    if state in ("hold", "zoom"):
        a = fade_all
        yb = RY + 250
        d.line((XL, yb, XR, yb), fill=col(YE, a), width=4)
        d.line((XL, yb - 16, XL, yb + 16), fill=col(YE, a), width=4)
        d.line((XR, yb - 16, XR, yb + 16), fill=col(YE, a), width=4)
        last = state == "hold" and k == 9
        if state == "hold":
            big, unit = GAPT[k]
            pop = 1 - ease(u / 0.3)
        else:  # 줌 중: 화면 두 점 사이에 담긴 실제 시간이 실시간으로 줄어든다
            v = s * (XR - XL)
            big = f"{v / 10000:,.0f}만" if v >= 10000 else f"{v:,.0f}" if v >= 10 else f"{v:.1f}"
            unit, pop = "년", 0
        size = round(250 - 40 * ease(u / 0.35)) if last else round(190 + 18 * pop)
        fb, fu = F("Black", size), F("Black", round(size * 0.5))
        wb, wu = d.textlength(big, font=fb), d.textlength(unit, font=fu) + 20
        x0 = W / 2 - (wb + wu) / 2
        y0 = yb + 36 + (56 if last else 0)
        if last:
            ctext(d, W / 2, yb + 24, "고작", F("Black", 56), YE)
        d.text((x0, y0), big, font=fb, fill=col(WHITE, a * (1 if state == "hold" else 0.72)))
        d.text((x0 + wb + 20, y0 + round(size * 0.42)), unit, font=fu, fill=col(YE, a * (1 if state == "hold" else 0.72)))
        if last and u > 1.0:
            ctext(d, W / 2, y0 + size + 44, "오픈AI 발표(2026.5) · 1946년 에르되시 추측 반증", F("Medium", 26), col((110, 114, 122), sstep((u - 1.0) / 0.4)))
        if last and u < 0.22:
            im = Image.blend(im, Image.new("RGB", im.size, WHITE), 0.5 * (1 - u / 0.22))
            d = ImageDraw.Draw(im)
    if state == "backhold":
        a = sstep((u - 0.15) / 0.4)
        x = xs[10]
        d.ellipse((x - 26, RY - 26, x + 26, RY + 26), outline=col(YE, a), width=4)
        d.line((x - 60, RY + 215, x - 12, RY + 40), fill=col(YE, a), width=4)
        ctext(d, W / 2, RY + 240, "농업부터 AI까지", F("Medium", 62), col(WHITE, a))
        ctext(d, W / 2, RY + 330, "전부 이 점 안에", F("Black", 104), col(YE, a))
        ctext(d, W / 2, RY + 470, "100만 년을 한 화면에 담으면 이렇게 보입니다", F("Medium", 32), col(MU, sstep((u - 0.9) / 0.4)))
    return ImageChops.add(im, GRAIN[n % len(GRAIN)])


def audio(path):
    sr = 48000
    a = np.zeros(int(DUR * sr) + sr)
    rng = np.random.default_rng(3)

    def add(t, sig):
        i = int(t * sr)
        a[i:i + len(sig)] += sig[: len(a) - i]

    def whoosh(dur, vol, up=True):
        n = int(dur * sr)
        x = rng.standard_normal(n)
        k = 220
        x = np.convolve(x, np.ones(k) / k, "same") * 9      # 낮게 거른 바람 소리
        env = np.sin(np.linspace(0, math.pi, n)) ** 1.5
        tt = np.arange(n) / sr
        f = np.linspace(90, 240, n) if up else np.linspace(240, 70, n)
        return vol * env * (x + 0.35 * np.sin(2 * math.pi * np.cumsum(f) / sr))

    def thud(vol=0.7, f0=95):
        x = np.arange(int(0.9 * sr)) / sr
        return vol * np.sin(2 * math.pi * (f0 - 35 * x) * x) * np.exp(-x * 6)

    def ping(f, vol=0.25):
        x = np.arange(int(0.5 * sr)) / sr
        return vol * np.sin(2 * math.pi * f * x) * np.exp(-x * 9)

    for kind, t0, dur, k in SEG:
        if kind == "zoom":
            add(t0, whoosh(dur + 0.15, 0.30 + 0.25 * min(1, math.log10(GAP[k] / GAP[k + 1]))))
        else:
            add(t0, thud(0.55 if k < 9 else 1.0, 95 if k < 9 else 70))
            add(t0, ping(520 * 2 ** (k / 12 * 2)))
    add(T_BACK, whoosh(BACK + 0.2, 0.6, up=False))
    add(T_BACK + BACK, thud(0.9, 70))
    add(T_BACK + BACK + BACK_HOLD, ping(880, 0.3))
    a = np.tanh(a[: int(DUR * sr)] * 1.1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes((a * 30000).astype("<i2").tobytes())


def main():
    P, BG = photos(), background()
    lg = Image.open(R / "brand/logo_typo_A.png").convert("RGBA")
    LG = lg.resize((round(lg.width * 40 / lg.height), 40), Image.LANCZOS)
    if len(sys.argv) > 2 and sys.argv[1] == "frames":
        ts = [float(x) for x in sys.argv[2].split(",")]
        ims = [frame(t, P, BG, LG).resize((360, 640)) for t in ts]
        sheet = Image.new("RGB", (360 * len(ims), 640))
        for q, x in enumerate(ims):
            sheet.paste(x, (q * 360, 0))
        sheet.save("/tmp/reel_sheet.jpg", quality=85)
        print([(kind, round(t0, 2), round(dur, 2), k) for kind, t0, dur, k in SEG], T_BACK, DUR)
        return
    wav = D / "sfx.wav"
    audio(wav)
    out = D / "reel.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", str(wav), "-c:v", "libx264", "-preset", "medium", "-crf", "25", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart", "-shortest", str(out)], stdin=subprocess.PIPE)
    for n in range(int(DUR * FPS)):
        ff.stdin.write(frame(n / FPS, P, BG, LG, n).tobytes())
    ff.stdin.close()
    ff.wait()
    wav.unlink()
    print(out, DUR)


if __name__ == "__main__":
    main()
