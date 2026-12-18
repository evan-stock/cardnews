"""20261218-kbonus: 반도체 초과세수 '국민배당' 두고 조국·김남국 반대. 표지 lay one + 흰 배경 캡처 7장 + 흰 반응 장. 저장소 루트에서 실행.
참고 게시물: bythepulse '조국도 비판하는 민주당'(2026.12.18)."""
import os, sys, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R)
from PIL import Image
D = Path("media/20261218-kbonus")
subprocess.run([sys.executable, str(D / "graphics.py")], check=True)
subprocess.run([sys.executable, str(D / "cover.py"), str(D / "01.jpg")], check=True)
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec_light.json")], check=True)
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)
ims = [Image.open(D / f"{i:02d}.jpg").resize((360, 450)) for i in range(1, 10)]
sheet = Image.new("RGB", (360 * 3 + 40, 450 * 3 + 40), (30, 30, 30))
for i, im in enumerate(ims):
    sheet.paste(im, (10 + (i % 3) * 370, 10 + (i // 3) * 460))
sheet.save(D / "all.jpg", quality=88)
