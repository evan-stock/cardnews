"""20261222-pnuduo 표지 2안(사용자 "너무 심심한데"): 피켓 든 총회 인파 앞에 두 사람 누끼 + 센 제목. 저장소 루트에서 실행."""
import subprocess, sys
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageChops
from rembg import remove, new_session
D = "media/20261222-pnuduo"; W, H = 1080, 1350
ses = new_session("isnet-general-use")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "141", "-i", "media/20261222-pnulee/video/sbs.mp4", "-frames:v", "1", "/tmp/crowd.png"], check=True)
bg = Image.open("/tmp/crowd.png").convert("RGB").crop((390, 178, 1130, 770)).resize((1080, 864), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2.5))
bg = ImageEnhance.Brightness(ImageEnhance.Color(bg).enhance(1.25)).enhance(0.88)
c = Image.new("RGB", (W, H), (8, 9, 14)); c.paste(bg, (0, 0))
def cut(p, bottom, s, bright):
    im = Image.open(p).convert("RGB").crop((0, 0, Image.open(p).width, bottom))
    a = remove(im, session=ses, only_mask=True, post_process_mask=True).convert("L")
    a = a.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.6))
    im = ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(bright)).enhance(1.08)
    im.putalpha(a); return im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
def put(im, cx, cy, tx, ty):
    x, y = round(tx - cx), round(ty - cy); lay = Image.new("RGBA", (W, H)); lay.paste(im, (x, y))
    a = lay.split()[3]
    for blur, op, col in ((34, 0.95, (0, 0, 0)), (9, 0.32, (255, 255, 255))):   # 뒤 그림자 + 얇은 역광
        g = a.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * op)); c.paste(col, (0, 0), g)
    c.paste(lay, (0, 0), lay)
# 사용자가 화질 개선해 준 사진(2026-12-22). 좌표는 가로 2012·2156 기준
def hq(p, base, podium, cx, cy, tx, ty, s, bright):
    k = Image.open(p).width / base
    put(cut(p, round(podium * k), s / k, bright), cx * s, cy * s, tx, ty)
hq(f"{D}/cand/leejh_hq.jpg", 2156, 1240, 1075, 560, 790, 400, 0.84, 1.12)
hq(f"{D}/cand/leesh_hq.jpg", 2012, 1392, 1055, 650, 300, 440, 0.82, 1.08)
m = Image.new("L", (1, H), 0)
for y in range(H): m.putpixel((0, y), max(0, min(255, int((y - 850) * 2.2))))
c.paste((8, 9, 14), (0, 0), m.resize((W, H))); c.save(f"{D}/cand/cover_bg2.png")
L1 = ["“판결이 마음에 안 들면", "판사를 바꾸면 되니까요”"]
T = {"D": ("당신들은 '민주화', 우린 '극우'?", "'운동권' 긁은 부산대생 둘", L1, ["“여러분,", "우리가 극우입니까?”"]),
     "E": ("'대법원장 탄핵' 제대로 비꼰", "'부산대생' 말빨 수준 ㄷㄷ", L1, ["“우리가 하는 학생 운동은", "그저 극우 운동입니까?”"]),
     "F": ("'운동권' 싹 다 긁어 버린", "'부산대생' 둘의 팩트폭행", L1, ["“우리가 하는 학생 운동은", "그저 극우 운동입니까?”"])}
f = ImageFont.truetype("assets/fonts/Pretendard-SemiBold.otf", 42)
for k, (a, b, l, r) in T.items():
    out = f"{D}/cand/{k}.jpg"
    subprocess.run([sys.executable, f"{D}/cover.py", f"{D}/cand/cover_bg2.png", out, a, b, "", "805", "0"], check=True)
    im = Image.open(out); d = ImageDraw.Draw(im)
    for cx, ls in ((280, l), (800, r)):
        w = max(d.textlength(t, font=f) for t in ls) + 48; cx = max(w / 2 + 28, min(W - 28 - w / 2, cx))
        d.rectangle((cx - w / 2, 800, cx + w / 2, 936), fill="white", outline=(226, 32, 32), width=7)
        for i, t in enumerate(ls): d.text((cx - w / 2 + 24, 816 + 53 * i), t, font=f, fill=(17, 17, 17))
    im.save(out, quality=93)
