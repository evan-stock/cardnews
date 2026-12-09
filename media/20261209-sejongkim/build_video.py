"""20261209-sejongkim 2장 영상 장(사용자 12.09: 인터뷰 영상 장으로). 6번(light) 틀에 JTBC 현장영상(12.09) 구간을 넣는다.
빈 자리(자홍) 카드를 video_cap_card.py로 그려 투명 구멍을 만들고 ffmpeg로 영상 위에 얹는다. 자막은 words.json(실제 말)로."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R)
from PIL import Image
import numpy as np
D = Path("media/20261209-sejongkim"); C = D / "cand"
SRC = D / "video/y1.mp4"; T0 = float(os.environ.get("T0", 12)); DUR = float(os.environ.get("DUR", 40))
_vw = int(subprocess.run(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=width","-of","csv=p=0",str(SRC)],capture_output=True,text=True).stdout); _k = _vw / 1920
CROP = tuple(round(v * _k) for v in (130, 150, 1660, 934))  # x, y, w, h: 현장영상 글자·jtbc 로고 잘라냄
BW = 1000; BH = round(BW * CROP[3] / CROP[2])
Image.new("RGB", (CROP[2], CROP[3]), (255, 0, 255)).save(C / "_mag.png")
title = os.environ.get("TITLE", "남자에게 가혹한 법 완화하라며\n\"계속 '칼부림' 사건이 터질 것\"")
spec = [{"kind": "single", "theme": "light", "out": str(C / "_vcard.png"), "cap": str(C / "_mag.png"), "fit": "contain",
         "box_bg": [255, 0, 255], "src": "영상: JTBC News 현장영상(12.09 대전지법 출석)", "title": title, "box_w": BW, "cap_max_h": 820}]
(C / "_vspec.json").write_text(json.dumps(spec, ensure_ascii=False))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(C / "_vspec.json")], check=True)
card = Image.open(C / "_vcard.png").convert("RGBA"); a = np.array(card)
mag = (a[..., 0] > 200) & (a[..., 1] < 90) & (a[..., 2] > 200)
ys, xs = np.where(mag); x0, y0, x1, y1 = xs.min(), ys.min(), xs.max(), ys.max()
a[mag, 3] = 0; Image.fromarray(a).save(C / "_vover.png")
w, h = x1 - x0 + 1, y1 - y0 + 1
cx, cy, cw, ch = CROP
fc = (f"[0:v]trim=start={T0}:duration={DUR},setpts=PTS-STARTPTS,crop={cw}:{ch}:{cx}:{cy},scale={w}:{h}[v];"
      f"color=c=0xF7F6F2:s=1080x1350:d={DUR}[bg];[bg][v]overlay={x0}:{y0}[b];[b][1:v]overlay=0:0[o]")
subs = json.loads(os.environ.get("SUBS", "[]"))  # [[start,end,"text"], ...] 영상 기준 초
last = "[o]"
for i, (s, e, t) in enumerate(subs):
    txt = t.replace("'", "’").replace(":", "\\:")
    fc += (f";{last}drawtext=fontfile=assets/fonts/Pretendard-ExtraBold.otf:text='{txt}':fontsize=44:fontcolor=white:"
           f"borderw=3:bordercolor=black:x=(w-text_w)/2:y={y1 - 70}:enable='between(t,{s - T0},{e - T0})'[s{i}]")
    last = f"[s{i}]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(SRC), "-loop", "1", "-i", str(C / "_vover.png"),
                "-filter_complex", fc, "-map", last, "-map", f"0:a?", "-af", f"atrim={T0}:{T0 + DUR},asetpts=PTS-STARTPTS",
                "-t", str(DUR), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-preset", "veryfast",
                "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(D / "02.mp4")], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "3", "-i", str(D / "02.mp4"), "-frames:v", "1", str(D / "02.jpg")], check=True)
print("ok", x0, y0, w, h)
