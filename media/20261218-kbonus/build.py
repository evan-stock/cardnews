"""20261218-kbonus v2: 반도체 초과세수 '국민배당' 두고 조국·김남국 반대. 저장소 루트에서 실행.
참고 게시물 bythepulse '조국도 비판하는 민주당'(2026.12.18) 구성: 조국 표지 → 보도 화면 → 기사 문장 → 조국 발언 → 구상 정리 표.
표지 = lay one + 인용 상자(흰 상자·빨간 테두리, 12.17 규칙). 안쪽 = 6번 흰 배경 + 실제 보도 화면·원본 캡처(12.17 규칙). v1(재활용 그래픽)은 v1/."""
import os, sys, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R)
from PIL import Image
D = Path("media/20261218-kbonus")
env = dict(os.environ, U_KMS='[[0,300,113],[892,1345,169]]', U_36='[[710,935,305],[10,445,694]]')
subprocess.run([sys.executable, str(D / "graphics.py")], check=True)   # 조국 사진·페북 캡처 손질(cand/cho_photo, fb_power_card)
subprocess.run([sys.executable, str(D / "prep2.py")], check=True, env=env)
subprocess.run([sys.executable, str(D / "table.py")], check=True)
env2 = dict(os.environ, KSTYLE="white")
# v3 표지(12.18 사용자 요청): 김민석 대표 사진 + 조국 원형 자료화면 + 김민석 누끼(hemsworth식)
subprocess.run([sys.executable, str(D / "cover_v3_bg.py"), str(D / "cand/cover_bg_v3.png")], check=True)
subprocess.run([sys.executable, str(D / "cover_quote.py"), str(D / "cand/cover_bg_v3.png"), str(D / "01.jpg"),
                "지지율 20%대에 또 '돈 뿌려?'", "민주당 '저격한 조국·친명'", "“집권 민주당, 안이하다”",
                os.environ.get("KY", "690"), "0"], check=True, env=env2)
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec_v2.json")], check=True)
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)
n = 10
ims = [Image.open(D / f"{i:02d}.jpg").resize((288, 360)) for i in range(1, n + 1)]
sheet = Image.new("RGB", (288 * 5 + 60, 360 * 2 + 30), (30, 30, 30))
for i, im in enumerate(ims):
    sheet.paste(im, (10 + (i % 5) * 298, 10 + (i // 5) * 370))
sheet.save(D / "all.jpg", quality=88)
