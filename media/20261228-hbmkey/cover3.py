"""표지 최종: 처음 A안 구도(강연 화면 앞 인물) 그대로, 인물과 배경 화면을 제미나이로 화질을 올린 것(cand/gemini_stage.png, gemini_slide1·2.png). 저장소 맨 위에서 실행.
상반신 아래쪽은 원본 강연 장면을 4배로 올린 것(cand/stage_up.jpg)을 이어 쓴다."""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageFilter
B = "media/20261228-hbmkey"; C = B + "/cand"; W, H = 1080, 1350; Z = 1.18  # 원본 캡처 1px → 표지 1.18px
base = Image.open(f"{C}/stage_up.jpg").convert("RGB")                    # 1185x1421
g = Image.open(f"{C}/gemini_stage.png").convert("RGB")
S = 929 / 560; ux, uy = 1920 / 1440 / S, 929 / 697 / S                   # 제미나이 1px → 원본 px
g = g.resize((round(1440 * ux * Z), round(697 * uy * Z)), Image.LANCZOS)
x0, y0 = round(-127.22 / S * Z), round(40 * Z)
# 몇 px 어긋난 것을 얼굴 둘레로 맞춘다
bl = np.asarray(base.convert("L").filter(ImageFilter.GaussianBlur(2)), float); gl = np.asarray(g.convert("L").filter(ImageFilter.GaussianBlur(2)), float)
def err(dx, dy):
    bx, by = 380, 100; w, h = 420, 520
    return np.abs(bl[by:by+h, bx:bx+w] - gl[by-y0-dy:by-y0-dy+h, bx-x0-dx:bx-x0-dx+w]).mean()
e, dx, dy = min((err(i, j), i, j) for i in range(-10, 11) for j in range(-10, 11)); print("맞춤", dx, dy, round(e, 2))
full = base.copy(); lay = base.copy(); lay.paste(g, (x0 + dx, y0 + dy))
end = y0 + dy + g.height; m = Image.new("L", base.size); yy = np.zeros((base.height, base.width), np.uint8)
yy[:end - 4] = 255; ramp = np.linspace(255, 0, 90).astype(np.uint8); yy[end - 94:end - 4] = ramp[:, None]; yy[:y0 + dy] = 0
full = Image.composite(lay, base, Image.fromarray(yy)); full.save(f"{C}/stage_hq.png")
if not os.path.exists(f"{C}/person_hq.png"):
    from rembg import remove, new_session
    remove(full, session=new_session("isnet-general-use")).save(f"{C}/person_hq.png")
per = Image.open(f"{C}/person_hq.png")
# 배경 강연 화면: 제미나이로 화질을 올린 위·아래 두 장(원본 x150, y232 / y452 에서 폭 510)을 처음 구도 자리에 놓는다
s = Image.open(f"{C}/stage_slide.png").convert("RGB"); k = 1615 / 585; ox, oy = 130 + 90 / k, 215 + 60 / k
old = s.crop((130, 215, 830, 800)).resize((round(700 * k), 1615), Image.LANCZOS).crop((90, 60, 1170, 1410))
def low(i): return np.asarray(i.resize((135, 169), Image.BOX).filter(ImageFilter.GaussianBlur(9)).resize((W, H), Image.BICUBIC), float)
def put(n, sy):
    q = Image.open(f"{C}/gemini_slide{n}.png"); z = 510 * k / q.width; q = q.resize((round(q.width * z), round(1016 * z)), Image.LANCZOS)
    c = old.copy(); c.paste(q, (round((150 - ox) * k), round((sy - oy) * k)))
    return np.asarray(c, float) + low(old) - low(c)   # 전체 밝기·색은 원본에 맞춤
y1, y2 = round((454 - oy) * k), round((462 - oy) * k)
w = np.clip((np.arange(H) - y1) / (y2 - y1), 0, 1)[:, None, None]
bg = put(1, 232) * (1 - w) + put(2, 452) * w
im = Image.fromarray((np.clip(bg, 0, 255) * .8).astype(np.uint8)).convert("RGBA")
L = Image.new("RGBA", (W, H)); L.paste(per, (200, 250), per)
sh = Image.new("L", (W, H)); sh.paste(L.getchannel("A").point(lambda v: v * 3 // 4), (18, 14)); sh = sh.filter(ImageFilter.GaussianBlur(22))
im.paste((0, 0, 0, 255), (0, 0), sh); im.alpha_composite(L); im.convert("RGB").save(f"{C}/cover_d.png")
subprocess.run([sys.executable, "scripts/cover_lay_one.py", f"{C}/cover_d.png", B + "/01.jpg",
                "'인류 멸망' 막을 열쇠", "'한국'이 쥐고 있는 이유", "“HBM 팔지 말라”", "800"], check=True, env=dict(os.environ, KX="70"))
