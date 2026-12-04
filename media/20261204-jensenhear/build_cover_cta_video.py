"""표지·CTA도 영상 장으로(2026.12.04 사용자 "전체 영상장으로"). 표지 = 선서 장면 세로 크롭 + 새 표지 문구, CTA = 마지막 발언 흐리게 + 기존 CTA 글자."""
import subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, "scripts")
import video_cap_card as V
M = Path("media/20261204-jensenhear")
# 표지 문구 판
ov = Image.new("RGBA", (1080, 1350), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
g = np.zeros((1350, 1080, 4), np.uint8)
for y in range(650, 1350):
    g[y, :, 3] = int(min(1, (y - 650) / 450) * 235)
ov = Image.alpha_composite(ov, Image.fromarray(g)); d = ImageDraw.Draw(ov)
f1, f2 = V.F("Medium", 54), V.F("Black", 90)
d.text((540, 1060), "스파이 의혹 여성과 관계 인정한 젠슨 황", font=f1, fill=(255, 255, 255), anchor="mm")
parts = [("잤지만 ", (255, 255, 255)), ("사랑은 아니었다", V.YE)]
w = sum(d.textlength(t, font=f2) for t, _ in parts); x = 540 - w / 2
for t, c in parts:
    d.text((x, 1160), t, font=f2, fill=c, anchor="lm"); x += d.textlength(t, font=f2)
logo = Image.open("brand/logo_typo_A.png"); lw = 330; logo = logo.resize((lw, int(logo.height * lw / logo.width)))
ov.alpha_composite(logo, (540 - lw // 2, 1262 - logo.height // 2))
ov.save(M / "cand/cover_ov.png")
# CTA 글자판(기존 10장에서 밝은 글자만 뽑기)
a = np.asarray(Image.open("/mnt/project-files/cardnews/20261204-jensenhear/v3/10.jpg").convert("RGB")).astype(float)
L = a.mean(2); al = np.clip((L - 78) / 120, 0, 1)
Image.fromarray(np.dstack([a, al * 255]).astype(np.uint8), "RGBA").save(M / "cand/cta_ov.png")

def run(src, a0, a1, vf, ovp, out):
    fc = f"[0:v]trim={a0}:{a1},setpts=PTS-STARTPTS,{vf}[b];[b][1:v]overlay=0:0:shortest=1,fps=30,format=yuv420p[o];[0:a]atrim={a0}:{a1},asetpts=PTS-STARTPTS,aresample=48000[au]"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(src), "-loop", "1", "-i", str(ovp), "-filter_complex", fc,
                    "-map", "[o]", "-map", "[au]", "-t", f"{a1 - a0:.2f}", "-c:v", "libx264", "-crf", "20", "-c:a", "aac", "-b:a", "160k",
                    "-ar", "48000", "-use_editlist", "0", "-movflags", "+faststart", str(out)], check=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", "2.5", "-i", str(out), "-frames:v", "1", "-q:v", "2", str(out.with_suffix(".jpg"))], check=True)

run(M / "video/v1.mp4", 28.0, 37.0, "crop=520:650:320:0,scale=1080:1350:flags=lanczos", M / "cand/cover_ov.png", M / "01.mp4")
run(M / "video/v8.mp4", 30.0, 41.0, "crop=576:720:352:0,scale=1080:1350,gblur=sigma=28,eq=brightness=-0.22", M / "cand/cta_ov.png", M / "10.mp4")
print("ok")
