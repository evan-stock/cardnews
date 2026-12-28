"""20261228-hbmkey 표지 배경(누끼+그림자)과 안쪽 장 장면 자르기 + 렌더. 저장소 맨 위에서 실행."""
import json, os, subprocess, sys
from PIL import Image, ImageFilter
B = "media/20261228-hbmkey"; C = B + "/cand"
# 안쪽 장 장면(16:10): 방송 로고·원본 자막 제외
for n in ("03_1", "08_3", "11_2", "12_0", "12_1", "12_2"):
    Image.open(f"{C}/mf_{n}.png").crop((585, 50, 1575, 669)).resize((1080, 675), Image.LANCZOS).save(f"{C}/k_{n}.png")
Image.open(f"{C}/stage_wide_raw.jpg").crop((150, 110, 1188, 759)).resize((1080, 675), Image.LANCZOS).save(f"{C}/wide.png")
p = Image.open(f"{C}/stage_portrait.png").convert("RGB")
t = Image.open(f"{C}/two.png").convert("RGB").crop((0, 222, 940, 866)); tw = Image.new("RGB", (1030, 644))
tw.paste(t.crop((0, 0, 60, 644)).resize((150, 644), Image.LANCZOS), (0, 0)); tw.paste(t.crop((60, 0, 940, 644)), (150, 0))  # 로고가 얼굴에 안 닿게 왼쪽 빈 배경만 90px 늘림
tw.resize((1080, 675), Image.LANCZOS).save(f"{C}/two_c.png")
p.crop((60, 25, 1004, 615)).resize((1080, 675), Image.LANCZOS).save(f"{C}/hbm_talk.png")
# 표지: 무대 배경 어둡게 → 그림자 → 인물
if not os.path.exists(f"{C}/person.png"):
    from rembg import remove, new_session
    remove(p, session=new_session("isnet-general-use")).save(f"{C}/person.png")
W, H = 1080, 1350
def cover_bg(bgimg, scale, px, py, out):
    im = bgimg.convert("RGBA")
    per = Image.open(f"{C}/person.png"); per = per.resize((round(per.width * scale), round(per.height * scale)), Image.LANCZOS)
    lay = Image.new("RGBA", (W, H)); lay.paste(per, (px, py), per)
    a = lay.getchannel("A").point(lambda v: v * 3 // 4)
    sh = Image.new("L", (W, H)); sh.paste(a, (18, 14)); sh = sh.filter(ImageFilter.GaussianBlur(22))
    im.paste((0, 0, 0, 255), (0, 0), sh); im.alpha_composite(lay); im.convert("RGB").save(out)
s = Image.open(f"{C}/stage_slide.png").convert("RGB")
# A: 강연 화면 '한국이 할 수 있는 일' 앞에 인물(화면 제목이 읽히게 인물은 오른쪽)
a = s.crop((130, 215, 830, 800)); k = 1615 / a.height
a = a.resize((round(a.width * k), 1615), Image.LANCZOS)
bg = a.crop((90, 60, 1170, 1410)).filter(ImageFilter.GaussianBlur(1.5)).point(lambda v: int(v * .8))
cover_bg(bg, 1.18, 200, 250, f"{C}/cover_a.png")
# B: 무대 그대로(빈 남색 배경)
b = p.resize((1200, round(p.height * 1200 / p.width)), Image.LANCZOS)
blank = p.crop((640, 0, 1004, 360)).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(14))
cover_bg(blank, 1.32, -150, -20, f"{C}/cover_b.png")
T = ["'인류 멸망' 막을 열쇠", "'한국'이 쥐고 있는 이유", "“HBM 팔지 말라”"]
if len(sys.argv) > 1: subprocess.run([sys.executable, *sys.argv[1:]], check=True)
# 최종 표지는 cover3.py
for v, y, kx in (("a", "800", "70"), ("b", "560", None)):
    env = dict(os.environ, **({"KX": kx} if kx else {}))
    subprocess.run([sys.executable, "scripts/cover_lay_one.py", f"{C}/cover_{v}.png", f"{C}/01{v}.jpg", *T, y], check=True, env=env)
subprocess.run([sys.executable, "scripts/video_cap_card.py", B + "/spec4.json"], check=True)
subprocess.run([sys.executable, "scripts/graphic_cards.py", B + "/graphics.json"], check=True)
subprocess.run([sys.executable, "scripts/graphic_cards.py", B + "/react.json"], check=True)
