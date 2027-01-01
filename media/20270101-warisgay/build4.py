"""이근 전쟁 발언 4번 양식(장면 두 개 위아래). 원본에 박힌 자막은 지우고 그 자리에 우리 말자막을 얹는다. 저장소 맨 위에서 실행."""
import json, subprocess, sys
import cv2, numpy as np
D = "media/20270101-warisgay/"; SRC = "영상: 유튜브 피지컬갤러리(12.29)"
def shot(name, k, t, x, y, w=1600):
    p = f"/tmp/w/{name}.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", f"media/20270101-warisgay-{k}/video/y1.mp4", "-frames:v", "1", p], check=True)
    im = cv2.imread(p); box = BOX[name]
    if box:  # 흰 자막 글자만 찾아 주변 천 무늬로 메운다
        a, b, c, d = box; r = im[b:d, a:c]; g = r.min(2)
        m = cv2.dilate((g > 165).astype(np.uint8) * 255, np.ones((17, 17), np.uint8))
        im[b:d, a:c] = cv2.inpaint(r, m, 7, cv2.INPAINT_TELEA)
    h = round(w * 675 / 1080); cv2.imwrite(D + f"cand/{name}.png", im[y:y + h, x:x + w])
    return {"img": D + f"cand/{name}.png"}
BOX = {"s2a": (100, 900, 620, 1020), "s2b": (40, 790, 1060, 910), "s3a": (120, 790, 980, 900), "s3b": (220, 790, 860, 900),
       "s4a": (160, 740, 960, 980), "s4b": (160, 740, 960, 980), "s5a": (120, 790, 1000, 900), "s5b": (160, 790, 1000, 900),
       "s6a": (200, 750, 920, 900), "s6b": (40, 900, 660, 1080), "s7a": (40, 880, 660, 1200), "s7b": (1900, 880, 2440, 1100)}
S = [
 ("02", ("s2a", "a", 7.2, 0, 50, "“근데 요새는\n'교전'이 많이 없어”"), ("s2b", "a", 12.6, 50, 20, "“내 친구들하고도 많이 소통을 해\n지금 '(전쟁터에) 가 있는' 친구들”")),
 ("03", ("s3a", "a", 16.1, 50, 20, "“'War is Gay'라고 표현했어”"), ("s3b", "a", 17.4, 50, 20, "“전쟁이 '게이'가 됐다”")),
 ("04", ("s4a", "b", 4.0, 50, 20, "“예전에 '드론'이\n그렇게 많이 없었을 때”"), ("s4b", "b", 6.0, 50, 20, "“멋있는 작전들,\n'영화'에서 보는 것처럼”")),
 ("05", ("s5a", "b", 12.1, 0, 20, "“건물 들어와서\n'근접 교전'도 있고 그렇지만”"), ("s5b", "b", 14.5, 50, 20, "“'드론 위협'이 너무 크니까\n이제 나오기가 힘든 거야”")),
 ("06", ("s6a", "c", 5.4, 50, 20, "“다 각자 자기 '벙커' 있고\n벙커에서 드론을 컨트롤하는 거지”"), ("s6b", "c", 9.9, 0, 190, "“그래서 '드론만'\n서로 보내는 거야”")),
 ("07", ("s7a", "c", 11.0, 0, 50, "“그래서 'War is Gay'라고\n표현하는 거지”"), ("s7b", "c", 12.6, 960, 190, "“'기계대전'이 됐구나”")),
]
spec = [{"kind": "stack", "out": D + n + ".jpg", "src": SRC, "logo_dark": n in ("02", "05", "07"), "frames": [dict(shot(*f[:5]), sub=f[5]) for f in fr]} for n, *fr in S]
json.dump(spec, open(D + "spec4.json", "w"), ensure_ascii=False, indent=1)
r = json.load(open(D + "react.json"))[0]
r.update(kind="reactions", bg=D + "cand/cover_bg.png", out=D + "08.jpg")
json.dump([r], open(D + "react4.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/video_cap_card.py", D + "spec4.json"], check=True)
subprocess.run([sys.executable, "scripts/graphic_cards.py", D + "react4.json"], check=True)
