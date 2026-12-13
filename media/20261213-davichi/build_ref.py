"""v7: 본문을 참고 게시물(bythepulse) 말투·흐름 그대로. 표지는 v5, 반론 장 없이 7장."""
import json, os, subprocess, sys, shutil
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R)
from PIL import Image
D = Path("media/20261213-davichi"); V = D / "video"; C = D / "cand"; O = D / "v7"; O.mkdir(exist_ok=True)
shutil.copy(D / "v5/01.jpg", O / "01.jpg")
Image.open(V / "p2_2.jpg").convert("RGB").crop((0, 540, 1080, 1790)).save(C / "c_eng.jpg", quality=95)
p23 = Image.open(V / "p2_3.jpg").convert("RGB"); parts = [p23.crop((0, 120, 1080, 820)), p23.crop((0, 1050, 1080, 1810))]  # '남편 의식' 추측 댓글 뺌
st = Image.new("RGB", (1080, sum(x.height for x in parts)), "white"); y = 0
for x in parts: st.paste(x, (0, y)); y += x.height
st.save(C / "c_sil.jpg", quality=95)
S1 = "사진: 온라인 커뮤니티 확산 사진(12.12 공연)"; S2 = "출처: 온라인 커뮤니티(여초 카페) 갈무리(12.13)"
L = lambda out, cap, title, src, **k: dict(kind="single", theme="light", out=str(O / out), cap=str(cap), fit="contain", src=src, title=title, **k)
spec = [
 L("02.jpg", V / "p1_3.jpg", "어제 열린 다비치 콘서트,\n평소처럼 '원더우먼' 부르다가", S1, box_w=1000, cap_max_h=780),
 L("03.jpg", V / "p1_1.jpg", "2절 가사를 반대로 바꿔\n'남자 버전'으로 개사함", S1, box_w=1000, cap_max_h=780),
 L("04.jpg", V / "p2_1.jpg", "이를 두고 여초 커뮤니티에서\n'황당'하다는 반응과", S2, box_bg=[255, 255, 255], box_w=640, cap_max_h=860),
 L("05.jpg", C / "c_eng.jpg", "엥.... '입갤' ㅋㅋ", S2, box_bg=[255, 255, 255], box_w=700, cap_max_h=900),
 L("06.jpg", C / "c_sil.jpg", "대체로 '실망'했다는 의견", S2, box_bg=[255, 255, 255], box_w=660, cap_max_h=900),
 L("07.jpg", C / "c6.jpg", "'감다뒤'라면서\n신속 '롤백' 촉구 ㄷㄷ", S2, box_bg=[255, 255, 255], box_w=760, cap_max_h=860),
]
(O / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(O / "spec.json")], check=True)
ims = [Image.open(O / f"{k:02d}.jpg") for k in range(1, 8)]
sheet = Image.new("RGB", (4 * 432, 2 * 540), "white")
for k, im in enumerate(ims): sheet.paste(im.resize((432, 540)), ((k % 4) * 432, (k // 4) * 540))
sheet.save(O / "all.jpg", quality=85); print("ok")
