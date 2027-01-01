"""양양군수 새해 인사: 표지 배경 → 표지 → 영상 장(6번 흰 배경 틀) → 반응 장. 저장소 맨 위에서 실행."""
import json, subprocess, sys
sys.path.insert(0, "scripts")
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import video_cap_card as v
D = "media/20270101-yangyang/"; V = D + "video/y1.mp4"
def grab(t, p):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", V, "-frames:v", "1", p], check=True); return Image.open(p).convert("RGB")
# 표지 배경: 위쪽은 48.4초(이름·자막 위), 아래쪽은 자막 없는 57.1초 장면. 둘 다 같은 구도라 이어 붙인다
up, lo = np.asarray(grab(48.4, "/tmp/up.png"), float), np.asarray(grab(57.1, "/tmp/lo.png"), float)
lo *= up[840:900].mean((0, 1)) / lo[840:900].mean((0, 1))
a = np.clip((np.arange(1440) - 830) / 90, 0, 1)[:, None, None]
bg = Image.fromarray((up * (1 - a) + lo * a).clip(0, 255).astype("uint8")).crop((764, 0, 1916, 1440))
bg.save(D + "cand/cover_bg.png")
subprocess.run([sys.executable, "scripts/cover_lay_one.py", D + "cand/cover_bg.png", D + "01.jpg", "'감다살' 소리 나오는", "양양군수 '새해 인사'",
                '"내가 여기 보이지도 않을 거면|이 추운 날 여기서 왜 촬영을 한 거야?"', "760"], check=True)
# 2장: 원본 통째로(끝 군청 로고만 뺌), 4:3으로 잘라 원본 자막을 키움
CROP, BW, BH, T = "crop=1920:1440:270:0", 1000, 750, 54.79
base = v.single({"theme": "light", "video": V, "t": 1, "crop": [270, 0, 2190, 1440], "box_w": BW, "box_h": BH, "src": "양양군 유튜브",
                 "title": "군수님이 '핵심'이라더니\n끝까지 '얼굴' 찾기 실패ㅋㅋ"})
base.save("/tmp/base.png")
Y = round(675 - (BH + 38 + 42 + round(64 * 73 / 54) + round(64 * 52 / 54)) / 2); X = (1080 - BW) // 2
k = Image.new("L", (BW, BH), 255); ImageDraw.Draw(k).rounded_rectangle((0, 0, BW - 1, BH - 1), 18, fill=0)
c = Image.new("RGBA", (BW, BH)); c.paste((247, 246, 242), (0, 0), k); c.save("/tmp/cr.png")
R = "24000/1001"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-r", R, "-i", "/tmp/base.png", "-i", V, "-i", "/tmp/cr.png", "-filter_complex",
    f"[1:v]{CROP},scale={BW}:{BH}:flags=lanczos,setsar=1[c];[c][2:v]overlay=0:0[d];[0:v][d]overlay={X}:{Y}:shortest=1[o];[1:a]afade=t=out:st={T-.15}:d=0.15[a]",
    "-map", "[o]", "-map", "[a]", "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", R, "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
    "-t", str(T), "-movflags", "+faststart", D + "02.mp4"], check=True)
json.dump([{"sub": "누리꾼 반응", "items": ["그 와중에 양양군수 연기력 좋은거 실화냐", "이걸 군수가 허락해줬다고?\nㅋㅌㅌㅋㅋㅌㅋㅋㅋㅌㅋㅋㅌㅌ군수 감다살",
    "ㄱㅇㄱ 기획이랑 편집자\n새뱃돈2배로 줘라ㅋㅋㅋㅋㅋㅋ", "군수님 멋지시네요!!!\n후광이 눈부셔요 ㅎㅎㅎ", "충주맨 이후로 지자체 영상에\n따봉 날리는거 정말 오랜만이다."],
    "title": "", "note": "양양군 유튜브 영상 댓글(2027.01.01)", "out": D + "03.jpg"}], open(D + "react.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/react_light.py", D + "react.json"], check=True)
