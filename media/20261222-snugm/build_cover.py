"""20261222-snugm 표지: 총회 인파 앞에 두 사람 누끼(20261222-pnuduo 표지와 같은 틀). 저장소 루트에서 실행.
사용: python media/20261222-snugm/build_cover.py <인파 이미지>"""
import subprocess, sys
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont
from rembg import remove, new_session
D = "media/20261222-snugm"; W, H = 1080, 1350
ses = new_session("isnet-general-use")
bg = Image.open(sys.argv[1]).convert("RGB"); s = max(W / bg.width, 900 / bg.height)
bg = bg.resize((round(bg.width * s), round(bg.height * s)), Image.LANCZOS).crop((0, 0, W, 900)).filter(ImageFilter.GaussianBlur(2.5))
bg = ImageEnhance.Brightness(ImageEnhance.Color(bg).enhance(1.2)).enhance(0.9)
c = Image.new("RGB", (W, H), (8, 9, 14)); c.paste(bg, (0, 0))
def cut(p, s, bright):
    im = Image.open(p).convert("RGB").crop((500, 172, 1440, 748))  # 배너·이름표 제외
    im = im.resize((round(im.width * 2), round(im.height * 2)), Image.LANCZOS)
    a = remove(im, session=ses, only_mask=True, post_process_mask=True).convert("L")
    if "yun" in p:  # 모자 뒤에 남은 배경 교표 조각 지우기
        g = im.convert("L").point(lambda v: 255 if v > 120 else 0).filter(ImageFilter.MaxFilter(9)); z = (1160, 300, 1420, 520)
        a.paste(0, z[:2], g.crop(z))
    a = a.filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(1.6))
    im = ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(bright)).enhance(1.06).filter(ImageFilter.UnsharpMask(3, 70, 2))
    im.putalpha(a); im.save(p.replace(".png", "_cut.png"))
    return im.resize((round(im.width * s / 2), round(im.height * s / 2)), Image.LANCZOS)
def put(im, cx, cy, tx, ty):
    lay = Image.new("RGBA", (W, H)); lay.paste(im, (round(tx - cx), round(ty - cy)))
    a = lay.split()[3]
    for blur, op, col in ((34, 0.95, (0, 0, 0)), (9, 0.32, (255, 255, 255))):  # 뒤 그림자 + 얇은 역광
        c.paste(col, (0, 0), a.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * op)))
    c.paste(lay, (0, 0), lay)
S = 1.42
put(cut(f"{D}/cand/yun.png", S, 1.1), 430 * S, 220 * S, 790, 360)
put(cut(f"{D}/cand/sin.png", S, 1.06), 430 * S, 250 * S, 292, 420)
m = Image.new("L", (1, H), 0)
for y in range(H): m.putpixel((0, y), max(0, min(255, int((y - 790) * 2.6))))
c.paste((8, 9, 14), (0, 0), m.resize((W, H))); c.save(f"{D}/cand/cover_bg.png")
L = ["“진짜 그 6가지 때문에", "탄핵했습니까?”"]; R = ["“국민들의 절반은", "극우 세력이라는 겁니까?”"]
T = {"A": ("'대법원장 탄핵' 뼈 때린", "'서울대생' 노빠꾸 발언"),
     "B": ("'김민석' 선배까지 소환한", "'서울대생' 노빠꾸 발언"),
     "C": ("'정치인 어록' 싹 돌려준", "'서울대생' 레전드 발언")}
f = ImageFont.truetype("assets/fonts/Pretendard-SemiBold.otf", 42)
for k, (a, b) in T.items():
    out = f"{D}/cand/{k}.jpg"
    subprocess.run([sys.executable, f"{D}/cover.py", f"{D}/cand/cover_bg.png", out, a, b, "", "805", "0"], check=True)
    im = Image.open(out); d = ImageDraw.Draw(im)
    for cx, ls in ((270, L), (800, R)):
        w = max(d.textlength(t, font=f) for t in ls) + 48; cx = max(w / 2 + 28, min(W - 28 - w / 2, cx))
        d.rectangle((cx - w / 2, 800, cx + w / 2, 936), fill="white", outline=(226, 32, 32), width=7)
        for i, t in enumerate(ls): d.text((cx - w / 2 + 24, 816 + 53 * i), t, font=f, fill=(17, 17, 17))
    im.save(out, quality=93)
