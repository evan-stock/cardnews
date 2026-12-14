"""본문 2~4장: 6번 양식(single, light). 사용자 캡처를 잘라 카드로."""
import json, os, subprocess, sys
from pathlib import Path
from PIL import Image
R = Path(__file__).resolve().parents[2]; os.chdir(R)
D = Path("media/20261214-ahnlab"); C = D / "cand"
cap = Image.open(C / "user_capture.png").convert("RGB")
a = cap.crop((92, 552, 522, 712)); b = cap.crop((636, 64, 1206, 226))
w = max(a.width, b.width); s2 = Image.new("RGB", (w, a.height + 30 + b.height), "white")
s2.paste(a, (0, 0)); s2.paste(b, (0, a.height + 30)); s2.save(C / "s02.png")
cap.crop((606, 608, 1238, 1002)).save(C / "s03.png")
cap.crop((684, 298, 1158, 530)).save(C / "s04.png")
SRC1 = "화면: 국회의원 재산 조회(2026.3 공개, 2025.12.31 기준)"
SRC2 = "화면: 안랩 주가(12.14 오전 11:15)"
CARDS = [(2, SRC1, "작년 말 신고한 재산 1,257억\n그중 '안랩 주식'만 1,117억"),
         (3, SRC2, "오늘 보안주 폭등에\n안랩 하루 만에 '24%' 급등"),
         (4, "화면: 계산기(186만 주 × 26만 원)", "주가 26만 원만 쳐도\n안랩 주식만 '4,836억'")]
spec = [{"kind": "single", "theme": "light", "out": str(D / f"{n:02d}.jpg"), "cap": str(C / f"s{n:02d}.png"), "fit": "contain",
         "box_bg": [255, 255, 255], "pad": 0, "src": src, "title": t, "box_w": 1000, "cap_max_h": 760, "title_size": 60}
        for n, src, t in CARDS]
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)
ims = [Image.open(D / p) for p in ["01.jpg", "02.jpg", "03.jpg", "04.jpg"]]
sheet = Image.new("RGB", (4 * 405, 506), "white")
for k, im in enumerate(ims): sheet.paste(im.resize((405, 506)), (k * 405, 0))
sheet.save(D / "all.jpg", quality=85)
print("ok")
