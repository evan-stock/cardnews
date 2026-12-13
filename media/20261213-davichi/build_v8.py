"""v8: 참고 게시물 장 구성(입갤 장 포함) + 우리 말투(v1 문구) + 반론 장. 표지 v5. 8장."""
import json, os, subprocess, sys, shutil
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R)
from PIL import Image
D = Path("media/20261213-davichi"); C = D / "cand"; O = D / "v8"; O.mkdir(exist_ok=True)
for src, dst in [("v5/01.jpg", "01.jpg"), ("v1/02.jpg", "02.jpg"), ("v1/03.jpg", "03.jpg"), ("v1/04.jpg", "04.jpg"),
                 ("v1/05.jpg", "06.jpg"), ("v1/06.jpg", "07.jpg"), ("v1/07.jpg", "08.jpg")]:
    shutil.copy(D / src, O / dst)
spec = [dict(kind="single", theme="light", out=str(O / "05.jpg"), cap=str(C / "c_eng.jpg"), fit="contain",
             box_bg=[255, 255, 255], box_w=700, cap_max_h=880, src="출처: 온라인 커뮤니티(여초 카페) 갈무리(12.13)",
             title="\"다비치가 부른 거? 어디서?\"\n댓글창은 '어리둥절'")]
(O / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(O / "spec.json")], check=True)
ims = [Image.open(O / f"{k:02d}.jpg") for k in range(1, 9)]
sheet = Image.new("RGB", (4 * 432, 2 * 540), "white")
for k, im in enumerate(ims): sheet.paste(im.resize((432, 540)), ((k % 4) * 432, (k // 4) * 540))
sheet.save(O / "all.jpg", quality=85); print("ok")
