"""안쪽 장(6번 흰 배경). 캡처 여백 자르기 + 빨간 밑줄 → spec_light.json·react.json. 저장소 맨 위에서 실행."""
import json, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
M = "media/20261226-hwjai/"; C = M + "cand/"
def trim(n, box=None, pad=44, lines=()):
    im = Image.open(C + n + ".png").convert("RGB"); d = ImageDraw.Draw(im)
    for x0, x1, y in lines: d.line((x0, y, x1, y), fill=(226, 32, 32), width=5)
    if box: im = im.crop(box)
    a = np.asarray(im.convert("L")) < 235; ys, xs = np.where(a)
    im = im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    o = Image.new("RGB", (im.width + 2 * pad, im.height + 2 * pad), "white"); o.paste(im, (pad, pad)); o.save(C + n + "_t.png")
for n in ("qa", "warm"): trim(n)
trim("push", (0, 0, 1130, 680))
trim("expl", (60, 200, 1180, 720), lines=[(100, 545, 444), (553, 1098, 444), (100, 470, 496), (655, 1040, 600)])
Image.open(C + "selfie_src.png").convert("RGB").crop((15, 135, 1186, 1008)).save(C + "selfie_t.png")
S = "현우진 인스타그램"
rows = [("02", "selfie", 940, "수학 일타강사 현우진이 인스타에 올린 셀카", "여기에 누군가 댓글로\n'조언'을 부탁했다"),
 ("03", "qa", 940, "예비 중1에게 해 줄 말을 묻자", "공부하라는 말 대신\n'AI에 대체된다'고 답했다"),
 ("04", "push", 940, "그러자 강사님도 대체되겠다는 댓글이 달렸고", "대체되는 건\n'우리 모두의 미래'라고 답했다"),
 ("05", "expl", 980, "논란이 되자 이틀 뒤 직접 이유를 설명했다", "6~7년 뒤는 모르는 일이니\n불안 전에 '나부터' 갈고닦자"),
 ("06", "warm", 860, "그래도 아이에게 너무 차갑다는 지적에는", "따뜻한 건 '손난로'에서\n찾으라고 받아쳤다")]
json.dump([{"theme": "light", "kind": "single", "fit": "contain", "box_w": w, "cap_max_h": 860, "box_bg": [255, 255, 255],
  "cap": C + n + "_t.png", "src": S, "sub": s, "title": t, "out": M + k + ".jpg"} for k, n, w, s, t in rows], open(M + "spec_light.json", "w"), ensure_ascii=False, indent=1)
json.dump([{"sub": "누리꾼 반응", "items": ["거짓된 희망 주는게 더 안 좋은듯", "조언 = 따뜻한 말이 아님",
  "현직 강사신데 이렇게 솔직하게\n말하시는게 개멋있네 ㄷㄷ", "ai를 유능하게 쓰는 역할도 ai가 담당할거라 무의미함"], "title": "", "note": "현우진 인스타그램 댓글(2026.12.26)", "out": M + "07.jpg"}], open(M + "react.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/video_cap_card.py", M + "spec_light.json"], check=True)
subprocess.run([sys.executable, "scripts/react_light.py", M + "react.json"], check=True)
