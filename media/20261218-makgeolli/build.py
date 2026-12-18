"""20261218-makgeolli: 민주당 경주시의원 고대 학생총회 '막걸리 선거' 발언. 표지 lay one + 흰 배경 캡처 6장 + 흰 반응 장. 저장소 루트에서 실행."""
import os, sys, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R)
from PIL import Image
D = Path("media/20261218-makgeolli")
subprocess.run([sys.executable, str(D / "graphics.py")], check=True)
# 표지: 본회의 발언 사진 + 실제 삭제 원글 카드 + lay one 제목(가운데 동그란 얼굴은 뺌, 2026.12.18 사용자 지적)
subprocess.run([sys.executable, str(D / "cover2.py"), "B", str(D / "01.jpg")], check=True)
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec_light.json")], check=True)
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)
ims = [Image.open(D / f"{i:02d}.jpg").resize((360, 450)) for i in range(1, 10)]
sheet = Image.new("RGB", (360 * 3 + 40, 450 * 3 + 40), (30, 30, 30))
for i, im in enumerate(ims):
    sheet.paste(im, (10 + (i % 3) * 370, 10 + (i // 3) * 460))
sheet.save(D / "all.jpg", quality=88)
