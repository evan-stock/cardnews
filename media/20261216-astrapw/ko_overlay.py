"""원본 실험 영상(v1) 속 영어 글자를 프레임마다 주변 색으로 덮고 한국어로 다시 써서 소리 뺀 v1_ko.mp4를 만든다.
글자가 있는 프레임에만(배경과 대비로 감지) 덮으므로 페이드·순차 등장도 따라간다. 저장소 루트에서 실행."""
import subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
D = Path("media/20261216-astrapw"); SRC = D / "video/v1.mp4"; OUT = D / "video/v1_ko.mp4"
W, H, FPS = 1920, 1080, 30
F = {}
def font(w, s):
    k = (w, s)
    if k not in F: F[k] = ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
    return F[k]
RES = [(3.2, 5.5, 1), (8.7, 11.0, 3), (14.2, 16.5, 8), (19.7, 22.0, None), (25.2, 27.5, 4)]
SUM = (27.5, 99)
def boxes(t):
    out = []
    for a, b, n in RES:
        if a - 0.05 <= t < b + 0.05:
            out.append(((225, 138, 650, 184), "GPT-6.3 아스트라의 추측 10개", "ExtraBold", 30, "l"))
            for k in range(10):
                c = 236 + 78 * k
                out.append(((248, c - 22, 430, c + 22), f"{k+1}번째", "Medium", 31, "l"))
            out.append(((1140, 368, 1520, 428), "실제 비밀번호", "ExtraBold", 38, "c"))
            if n: out.append(((1050, 755, 1610, 835), f"{n}번째 추측에서 맞힘", "ExtraBold", 58, "c"))
    if t >= SUM[0] - 0.05:
        out.append(((400, 438, 1520, 508), "실제 비밀번호가 추측 10개 안에 든 영상", "Medium", 50, "c"))
        for i, cx in enumerate([519, 740, 960, 1180, 1400]):
            out.append(((cx - 62, 654, cx + 62, 700), f"영상 {i+1}", "Medium", 30, "c"))
        out.append(((1100, 582, 1262, 652), "실패", "ExtraBold", 64, "c"))
        out.append(((140, 1010, 1780, 1056), "테스트용 무작위 네 자리 비밀번호를 직접 폰에 입력 · GPT-6.3 아스트라(high)에 추측 10개 요청 · 장면과 추적선은 GPT가 만든 출력 영상", "Medium", 23, "c"))
    return out
def proc(fr, t):
    arr = fr
    jobs = []
    for (x0, y0, x1, y1), txt, w, s, al in boxes(t):
        reg = arr[y0:y1, x0:x1].astype(np.int16)
        top, bot = arr[y0 - 2].astype(np.int16)[x0:x1], arr[y1 + 1].astype(np.int16)[x0:x1]
        bg = np.median(np.concatenate([top, bot, reg[:, 0], reg[:, -1]]), axis=0)
        diff = np.abs(reg - bg).max(axis=2)
        if (diff > 45).sum() < 25: continue
        col = np.median(reg[diff >= max(45, diff.max() * 0.75)], axis=0)
        h = y1 - y0; wts = (np.arange(h) / max(h - 1, 1))[:, None, None]
        arr[y0:y1, x0:x1] = np.clip(top[None] * (1 - wts) + bot[None] * wts, 0, 255).astype(np.uint8)
        jobs.append(((x0, y0, x1, y1), txt, w, s, al, tuple(int(v) for v in col)))
    if not jobs: return arr
    im = Image.fromarray(arr); d = ImageDraw.Draw(im)
    for (x0, y0, x1, y1), txt, w, s, al, col in jobs:
        f = font(w, s); bb = d.textbbox((0, 0), txt, font=f)
        while bb[2] - bb[0] > (x1 - x0) + 120 and s > 14:
            s -= 1; f = font(w, s); bb = d.textbbox((0, 0), txt, font=f)
        cy = (y0 + y1) / 2 - (bb[1] + bb[3]) / 2
        x = x0 + 10 if al == "l" else (x0 + x1) / 2 - (bb[0] + bb[2]) / 2
        d.text((x, cy), txt, font=f, fill=col)
    return np.asarray(im)
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(SRC), "-f", "rawvideo", "-pix_fmt", "rgb24", "-r", str(FPS), "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-an", str(OUT)], stdin=subprocess.PIPE)
i = 0
while True:
    b = dec.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    fr = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()
    enc.stdin.write(proc(fr, i / FPS).tobytes()); i += 1
enc.stdin.close(); enc.wait(); print("frames", i)
