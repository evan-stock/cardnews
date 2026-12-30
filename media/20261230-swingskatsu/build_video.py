"""3·4장: 6번 흰 배경 틀에 영상과 실제 말자막. 저장소 맨 위에서 실행."""
import subprocess, sys
sys.path.insert(0, "scripts")
import numpy as np
from PIL import Image, ImageDraw
import video_cap_card as v
D = "media/20261230-swingskatsu/"
def make(clip, audio, crop, BW, BH, T, src, title, subs, out):
    base = v.single({"theme": "light", "video": clip, "t": 1, "box_w": BW, "box_h": BH, "src": src, "title": title})
    ts = 64; lg = round(ts * 73 / 54); gh = round(ts * 52 / 54)
    Y = round(675 - (BH + 38 + 42 + lg + gh) / 2); X = (1080 - BW) // 2
    base.save("/tmp/base.png")
    corner = Image.new("L", (BW, BH), 255); ImageDraw.Draw(corner).rounded_rectangle((0, 0, BW - 1, BH - 1), 18, fill=0)
    cr = Image.new("RGBA", (BW, BH)); cr.paste((247, 246, 242), (0, 0), corner); cr.save("/tmp/cr.png")
    cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-r", "30", "-i", "/tmp/base.png", "-i", clip, "-i", audio, "-i", "/tmp/cr.png"]
    fc = f"[1:v]{crop},scale={BW}:{BH},setsar=1[c];[c][3:v]overlay=0:0[c2];[0:v][c2]overlay={X}:{Y}:shortest=1[b0]"
    for i, (a, b, t) in enumerate(subs):
        o = []
        for bg in ((0, 0, 0), (255, 255, 255)):
            im = Image.new("RGB", (BW, BH), bg); v.subtitle(im, t, BH - 40, size=46); o.append(np.asarray(im).astype("int32"))
        al = (255 - (o[1] - o[0]).max(2)).clip(0, 255); rgb = (o[0] * 255 / np.maximum(al, 1)[..., None]).clip(0, 255)
        Image.fromarray(np.dstack([rgb, al]).astype("uint8"), "RGBA").save(f"/tmp/s{i}.png")
        cmd += ["-i", f"/tmp/s{i}.png"]; fc += f";[b{i}][{i + 4}:v]overlay={X}:{Y}:enable='gte(t,{a})*lt(t,{b})'[b{i + 1}]"
    cmd += ["-filter_complex", fc, "-map", f"[b{len(subs)}]", "-map", "2:a", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30",
            "-c:a", "aac", "-b:a", "160k", "-t", str(T), "-movflags", "+faststart", D + out]
    subprocess.run(cmd, check=True)
SRC = "온라인 커뮤니티 확산 영상(원 게시자 미상)"
from subs import SEO, STU, T4
make(D + "video/seo.mp4", D + "video/seo.mp4", "crop=720:840:0:0", 720, 840, 12.8, SRC, "근데 서영교가 나타나더니\n시민 '돈까스'를 집어감ㄷㄷ", SEO, "03.mp4")
make(D + "video/student_blur.mp4", D + "video/student.mp4", "crop=1048:502:0:0", 1000, 480, T4, SRC, "급기야 여의도 집회에선\n'뱉어내라' 구호까지 등장", STU, "04.mp4")
