"""20261209-signal2 v2 (사용자 12.09: '주절주절 ㄴㄴ, 첫 장면 → 조진웅 논란 리스트 → 반응, 심플하게').
1 표지(v1 표지 그대로) → 2 1화 첫 장면 대사(6번 light) → 3 논란 리스트(react_light) → 4 누리꾼 반응(react_light)."""
import json, os, shutil, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R)
from PIL import Image
D = Path("media/20261209-signal2"); V = D / "v2"; V.mkdir(exist_ok=True); C = D / "cand"
shutil.copy(D / "01.jpg", V / "01.jpg")
spec = [{"kind": "single", "theme": "light", "out": str(V / "02.jpg"), "cap": str(C / "ph_open4.jpg"),
         "fit": "contain", "box_bg": [255, 255, 255], "src": "사진: tvN '두번째 시그널' 1화 방송 화면",
         "title": "1화 시작하자마자 이재한의 대사\n'\"합당한 벌\"'을 받을 수 있는 세상", "box_w": 1000, "cap_max_h": 820}]
(V / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(V / "spec.json")], check=True)
lists = [
    {"out": str(V / "04.jpg"), "sub": "누리꾼 반응",
     "items": ["조진웅 처음 보자마자 몰입 안 된다",
               "범죄자가 형사",
               "실제 지은 죄에 비해 너무 의인으로 나와서 괴리감이 든다",
               "제작자 사정은 이해하지만 전혀 보고 싶지 않다",
               "피해자들은 이 드라마를 보고 힘드실 텐데"],
     "title": "", "note": "출처: 한겨레·머니투데이 보도 속 시청자 반응(12.08)"}]
spec3 = [{"kind": "single", "theme": "light", "out": str(V / "03.jpg"), "cap": str(C / "ruli3.webp"),
          "fit": "contain", "box_bg": [255, 255, 255], "src": "나무위키 '조진웅 범죄 논란' 문서 화면",
          "title": "그런데 이 대사를 한 배우의 과거\n나무위키 '범죄 일람'", "box_w": 940, "cap_max_h": 860, "cap_crop": [0, 270, 900, 1069]}]
(V / "spec3.json").write_text(json.dumps(spec3, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(V / "spec3.json")], check=True)
for k, s in enumerate(lists):
    p = V / f"list{k+1}.json"; p.write_text(json.dumps([s], ensure_ascii=False, indent=1))
    subprocess.run([sys.executable, "scripts/react_light.py", str(p)], check=True)
ims = [Image.open(V / f"{k:02d}.jpg") for k in range(1, 5)]
sheet = Image.new("RGB", (4 * 540, 675), "white")
for k, im in enumerate(ims): sheet.paste(im.resize((540, 675)), (k * 540, 0))
sheet.save(V / "all.jpg", quality=85); print("ok")
