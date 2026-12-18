"""20261218-kuassembly: 고려대 학생총회 '조희대 탄핵소추 규탄' 결의. 표지 lay one(서울경제 실사진) + 흰 배경 캡처 7장 + 흰 반응 장. 저장소 루트에서 실행."""
import os, sys, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R)
from PIL import Image
D = Path("media/20261218-kuassembly")
env = dict(os.environ, KSTYLE="white")
subprocess.run([sys.executable, str(D / "cover.py"), str(D / "cand/url33.jpg"), str(D / "01.jpg"),
                os.environ.get("THIN", "기말고사 기간 새벽 3시"), os.environ.get("BOLD", "고대생 2166명 '탄핵 규탄'"),
                os.environ.get("KILL", "“마음에 안 드는 선고 했다고 탄핵하나”"), os.environ.get("KY", "860"), "0.3"], check=True, env=env)
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec_light.json")], check=True)
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)
ims = [Image.open(D / f"{i:02d}.jpg").resize((360, 450)) for i in range(1, 10)]
sheet = Image.new("RGB", (360 * 4 + 50, 450 * 3 + 40), (30, 30, 30))
for i, im in enumerate(ims):
    sheet.paste(im, (10 + (i % 4) * 370, 10 + (i // 4) * 460))
sheet.save(D / "all.jpg", quality=88)
