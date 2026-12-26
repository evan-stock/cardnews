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
for n in ("qa", "push", "soft", "warm", "parent"): trim(n)
trim("expl", (60, 200, 1180, 720), lines=[(553, 1098, 444), (100, 470, 496), (655, 1040, 600)])
Image.open(C + "selfie_src.png").convert("RGB").crop((15, 135, 1186, 1008)).save(C + "selfie_t.png")
S = "현우진 인스타그램"
rows = [("02", "selfie", 940, "발단은 12월 24일에 올린 연말 셀카", "댓글에 답글 달아 주던\n수학 일타 '현우진'"),
 ("03", "qa", 940, "그런데 예비 중1에게 조언을 부탁하자", "좋아요 '2,400개' 넘게 받은\n현우진식 '팩폭' 한 줄"),
 ("04", "push", 860, "그러자 님도 대체되겠다는 반격이 나왔는데", "우리 모두의 미래라며\n'모여라꿈동산' 소환함"),
 ("05", "soft", 940, "그래도 이런 말은 덧붙였다", "대체는 대체고\n뭐라도 '열심히'는 하라고"),
 ("06", "expl", 980, "반발이 이어지자 이틀 뒤 해명 글까지 등장", "우리 모두 대체되는 중이라\n'짧게' 답한 거라고"),
 ("07", "warm", 860, "해명 글에도 왜 따뜻한 말을 못 해주냐고 따지자", "따뜻한 건 '손난로'에서\n찾으라는 현우진"),
 ("08", "parent", 900, "게다가 처음 조언을 부탁한 사람은", "애초에 '학생'도\n아니었다는 '반전'")]
json.dump([{"theme": "light", "kind": "single", "fit": "contain", "box_w": w, "cap_max_h": 860, "box_bg": [255, 255, 255],
  "cap": C + n + "_t.png", "src": S, "sub": s, "title": t, "out": M + k + ".jpg"} for k, n, w, s, t in rows], open(M + "spec_light.json", "w"), ensure_ascii=False, indent=1)
json.dump([{"sub": "누리꾼 반응", "items": ["거짓된 희망 주는게 더 안 좋은듯", "조언 = 따뜻한 말이 아님",
  "현직 강사신데 이렇게 솔직하게\n말하시는게 개멋있네 ㄷㄷ", "ai를 유능하게 쓰는 역할도 ai가 담당할거라 무의미함",
  "미래를 모르는 상황에서 할수있는건\n현재의 최선을 퐁퐁하기"], "title": "", "note": "현우진 인스타그램 댓글(2026.12.26)", "out": M + "09.jpg"}], open(M + "react.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/video_cap_card.py", M + "spec_light.json"], check=True)
subprocess.run([sys.executable, "scripts/react_light.py", M + "react.json"], check=True)
