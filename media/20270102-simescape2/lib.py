"""시뮬레이션 탈출법: 안쪽 장(6번 흰 배경 가벼운 소재 틀) + 영상 장(17장판). 저장소 맨 위에서 실행."""
import subprocess, sys
sys.path.insert(0, "scripts")
import numpy as np
from PIL import Image, ImageDraw, ImageOps
import video_cap_card as v
D = "media/20270102-simescape2/"; C = D + "cand/"
WHO = "유튜브 'The Diary Of A CEO'"
def card(cap, src, title, out, **k):
    im = v.single({"theme": "light", "fit": "contain", "box_w": 1000, "cap_max_h": 900, "box_bg": [255, 255, 255], "cap": cap, "src": src, "sub": "", "title": title, **k})
    im.save(D + out, quality=93)
def scene(f, w, h, text="", fy=.3, fx=.5):
    im = ImageOps.fit(Image.open(f).convert("RGB"), (w, h), Image.LANCZOS, centering=(fx, fy))
    if text: im = v.shade(im, alpha=170); v.subtitle(im, text, h - 44, size=50)
    return im
def video(V, A, T, CROP, BH, src, title, subs, out, pos=lambda a: None, size=46, t0=1):
    """6번 흰 배경 틀 영상 장 + 실제 말 자막. subs=[(시작, 끝, 글)], pos(a)=자막 바닥 y(기본 영상 아래)"""
    BW = 1000
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(A + t0), "-i", V, "-vf", f"{CROP},scale={BW}:{BH}", "-frames:v", "1", "/tmp/m.png"], check=True)
    card("/tmp/m.png", src, title, out + ".jpg")
    Image.open(D + out + ".jpg").save("/tmp/base.png"); Y = round(675 - (BH + 38 + 42 + round(64 * 73 / 54) + round(64 * 52 / 54)) / 2); X = 40
    k = Image.new("L", (BW, BH), 255); ImageDraw.Draw(k).rounded_rectangle((0, 0, BW - 1, BH - 1), 18, fill=0)
    c = Image.new("RGBA", (BW, BH)); c.paste((247, 246, 242), (0, 0), k); c.save("/tmp/cr.png")
    cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-r", "30", "-i", "/tmp/base.png", "-ss", str(A), "-t", str(T), "-i", V, "-i", "/tmp/cr.png"]
    fc = f"[1:v]{CROP},scale={BW}:{BH}:flags=lanczos,setsar=1,fps=30[c];[1:a]afade=t=out:st={T-.25}:d=0.25[a];[c][2:v]overlay=0:0[d];[0:v][d]overlay={X}:{Y}:shortest=1[b0]"
    for i, (a, b, t) in enumerate(subs):
        o = []
        for bg in ((0, 0, 0), (255, 255, 255)):
            im = Image.new("RGB", (BW, BH), bg); v.subtitle(im, t, pos(a) or BH - 40, size=size); o.append(np.asarray(im).astype("int32"))
        al = (255 - (o[1] - o[0]).max(2)).clip(0, 255); rgb = (o[0] * 255 / np.maximum(al, 1)[..., None]).clip(0, 255)
        Image.fromarray(np.dstack([rgb, al]).astype("uint8"), "RGBA").save(f"/tmp/s{out}_{i}.png")
        cmd += ["-i", f"/tmp/s{out}_{i}.png"]; fc += f";[b{i}][{i + 3}:v]overlay={X}:{Y}:enable='gte(t,{a})*lt(t,{b})'[b{i + 1}]"
    subprocess.run(cmd + ["-filter_complex", fc, "-map", f"[b{len(subs)}]", "-map", "[a]", "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-t", str(T), "-movflags", "+faststart", D + out + ".mp4"], check=True)
