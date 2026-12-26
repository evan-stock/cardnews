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
for n in ("adult", "qa", "warm", "push", "soft"): trim(n)
trim("expl", (60, 200, 1180, 720), lines=[(100, 545, 444), (553, 1098, 444), (100, 470, 496), (655, 1040, 600)])
Image.open(C + "selfie_src.png").convert("RGB").crop((15, 135, 1186, 1008)).save(C + "selfie_t.png")
# 3장 답글 욕설 둘째 글자만 모자이크(첫 글자는 남겨 뜻은 알 수 있게)
a = Image.open(C + "adult.png").convert("RGB"); b = (671, 598, 722, 660); w, h = b[2] - b[0], b[3] - b[1]
a.paste(a.crop(b).resize((4, 5), Image.BOX).resize((w, h), Image.NEAREST), b[:2]); a.save(C + "adult_m.png")
trim("adult_m")
S = "현우진 인스타그램"
rows = [("02", "selfie", 940, "", "수학 일타 '현우진' 셀카에\n조언 구하는 댓글이 달림"),
 ("03", "adult_m", 940, "", "'ㅂㅅ' 잘 피하라고..\n맞말이라 할 말이 없음"),
 ("04", "qa", 940, "", "꿈과 희망 대신\n'AI 대체' 통보ㄷㄷ"),
 ("05", "push", 900, "", "우리 다 같은 신세라며\n'꿈동산' 찾지 말라고ㅋㅋ"),
 ("06", "soft", 940, "", "사실 본인도 '혼란' 상태\n그래도 뭐라도 하긴 해야 함"),
 ("07", "expl", 980, "", "AI 걱정할 시간에\n'본인부터' 갈고닦기"),
 ("08", "warm", 860, "", "따뜻한 건 '손난로' 담당\n현우진 담당 아님ㅋㅋ")]
json.dump([{"theme": "light", "kind": "single", "fit": "contain", "box_w": w, "cap_max_h": 860, "box_bg": [255, 255, 255],
  "cap": C + n + "_t.png", "src": S, "sub": s, "title": t, "out": M + k + ".jpg"} for k, n, w, s, t in rows], open(M + "spec_light.json", "w"), ensure_ascii=False, indent=1)
json.dump([{"sub": "누리꾼 반응", "items": ["거짓된 희망 주는게 더 안 좋은듯", "조언 = 따뜻한 말이 아님",
  "현직 강사신데 이렇게 솔직하게\n말하시는게 개멋있네 ㄷㄷ", "ai를 유능하게 쓰는 역할도 ai가 담당할거라 무의미함"], "title": "", "note": "현우진 인스타그램 댓글(2026.12.26)", "out": M + "09.jpg"}], open(M + "react.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/video_cap_card.py", M + "spec_light.json"], check=True)
subprocess.run([sys.executable, "scripts/react_light.py", M + "react.json"], check=True)
