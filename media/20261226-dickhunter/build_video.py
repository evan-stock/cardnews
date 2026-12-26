"""3장 결별 고백 영상(흰 배경 6번 틀, 20261226-speedkorea build_v4.py 방식). 저장소 맨 위에서 실행. 인자: 원본 mp4, 시작, 길이"""
import sys, subprocess
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, "scripts")
import video_cap_card as V
ID = Path("media/20261226-dickhunter"); src, st, du = sys.argv[1], sys.argv[2], sys.argv[3]
x, y, w, hh = 60, 0, 1800, 1080   # 원본 자막은 살리고 양옆만 살짝 자름
BW, TOP = 1000, 260; BH = round(BW * hh / w / 2) * 2
Image.new("RGB", (BW, BH)).save("/tmp/blank.png")
card = V.single({"theme": "light", "cap": "/tmp/blank.png", "top": TOP, "src": "유튜브 '퍼스트펭귄 이선민'(2026.12.26)", "sub": "",
                 "title": "토크쇼에서 '연애' 질문 받더니\n'꼭 웃어 달라'며 꺼낸 말ㅋㅋ"}).convert("RGBA")
k = Image.new("L", card.size, 255); ImageDraw.Draw(k).rounded_rectangle((40, TOP, 40 + BW - 1, TOP + BH - 1), 18, fill=0)
card.putalpha(k); card.save("/tmp/card.png")
fc = (f"[0:v]fps=30,crop={w}:{hh}:{x}:{y},scale={BW}:{BH}:flags=lanczos,setsar=1,setpts=PTS-STARTPTS,pad=1080:1350:40:{TOP}[a];"
      f"[a][1:v]overlay=0:0,format=yuv420p[v];[0:a]asetpts=PTS-STARTPTS,aresample=48000,afade=t=out:st={float(du)-.4}:d=0.4[s]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", st, "-t", du, "-i", src, "-i", "/tmp/card.png", "-filter_complex", fc, "-map", "[v]", "-map", "[s]",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "160k", "-t", du, "-use_editlist", "0", "-movflags", "+faststart", str(ID / "03.mp4")], check=True)
