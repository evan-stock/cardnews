"""20261209-signal2 v3 (사용자 12.09: 2·3장 합치고 하단 첨언 빼기). 1 표지 → 2 첫 장면+나무위키 범죄 일람 한 장(글 없음) → 3 누리꾼 반응."""
import json, os, shutil, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R)
from PIL import Image
D = Path("media/20261209-signal2"); V2 = D / "v2"; V = D / "v3"; V.mkdir(exist_ok=True); C = D / "cand"
shutil.copy(D / "01.jpg", V / "01.jpg")
spec = [{"kind": "single", "theme": "light", "out": str(V / "02.jpg"), "cap": str(C / "ph_combo.jpg"),
         "fit": "contain", "box_bg": [255, 255, 255], "src": "사진: tvN '두번째 시그널' 1화 방송 화면 / 나무위키 '조진웅 범죄 논란' 문서",
         "title": "", "box_w": 780, "cap_max_h": 1100}]
(V / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(V / "spec.json")], check=True)
shutil.copy(V2 / "04.jpg", V / "03.jpg")
ims = [Image.open(V / f"{k:02d}.jpg") for k in range(1, 4)]
sheet = Image.new("RGB", (3 * 540, 675), "white")
for k, im in enumerate(ims): sheet.paste(im.resize((540, 675)), (k * 540, 0))
sheet.save(V / "all.jpg", quality=85); print("ok")
