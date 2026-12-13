"""6번 양식판(v6/): 영상 장면을 원본 자막째(얼굴~자막) 흰 상자에 넣고 굵은 두 줄로 흐름을 잇는다. 표지는 01.jpg(lay one) 그대로."""
import json, shutil, subprocess, sys
from pathlib import Path
from PIL import Image
O = "media/20261214-bubryun/"; V = O + "video/y1.mp4"; OUT = Path(O + "v6"); OUT.mkdir(exist_ok=True)
C = Path(O + "cand/v6"); C.mkdir(parents=True, exist_ok=True)
S = "영상: 법륜스님과 함께하는 행복TV(11.19)"
CARDS = [
 (2, 7.5, "청년들이 민주화 세대를 조롱하는 이유\n첫 대답은 '운동권 언행불일치'"),
 (3, 13.0, "민주화를 말하면서\n실제로는 '비민주적으로' 산다"),
 (4, 33.0, "그래서 민주화의 도덕성은\n청년에게 '조롱거리'가 됐다"),
 (5, 63.5, "80년대엔 경찰서장 딸까지\n청년 '전체가' 진보였지만"),
 (6, 86.5, "지금 '평균적 기득권'은\n진보 쪽이 쥐고 있다"),
 (7, 96.5, "정년 연장 같은 정책도\n'기성세대를 위한' 정책"),
 (8, 116.5, "학교에선 혐오가 놀이가 됐는데\n처벌로 막으니 '반발이 더' 커졌다"),
 (9, 128.0, "그렇다고 '보수화'는 아니다\n반감의 뿌리는 경제, 그리고 문화"),
]
spec = []
for n, t, title in CARDS:
    p = C / f"s{n:02d}.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", V, "-frames:v", "1", "-vf", "crop=720:706:0:332", str(p)], check=True)
    spec.append({"kind": "single", "theme": "light", "out": str(OUT / f"{n:02d}.jpg"), "cap": str(p), "fit": "contain",
                 "box_bg": [255, 255, 255], "pad": 0, "src": S, "title": title, "box_w": 780, "cap_max_h": 800, "title_size": 60})
subprocess.run([sys.executable, "scripts/react_light.py", O + "react.json"], check=True)  # 10장 = 유튜브 댓글 반응(6번 반응 장)
json.dump(spec, open(O + "spec6.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/video_cap_card.py", O + "spec6.json"], check=True)
shutil.copy(O + "01.jpg", OUT / "01.jpg")
s = Image.new("RGB", (5 * 324, 2 * 405), "white")
for i in range(10): s.paste(Image.open(OUT / f"{i+1:02d}.jpg").resize((324, 405)), ((i % 5) * 324, (i // 5) * 405))
s.save(OUT / "all.jpg", quality=88)
