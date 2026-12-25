"""스승 글을 사진 위에 순서대로 옮기는 8장(1번 양식 lay one 본문 장 = renderer.html oneBody 수치). 저장소 루트에서 실행."""
import json, subprocess, sys
sys.path.insert(0, "scripts")
from PIL import Image, ImageDraw, ImageFilter, ImageFont
D = "media/20261226-prepay/"; C = D + "cand/"; W, H = 1080, 1350
o = lambda n: Image.open(C + n).convert("RGB")
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
def up(im):
    im.save("/tmp/u.png"); subprocess.run([sys.executable, "scripts/cover_upscale.py", "/tmp/rg.pth", "/tmp/u.png", "/tmp/u4.png"], check=True, stdout=subprocess.DEVNULL)
    s = (im.width * 2, im.height * 2)
    return Image.blend(im.resize(s, Image.LANCZOS), Image.open("/tmp/u4.png").convert("RGB").resize(s, Image.LANCZOS), .5)
def mosaic(im, box, n=14):  # 일반인인 스승 눈가 모자이크
    r = im.crop(box); w = max(1, r.width // n); im.paste(r.resize((w, max(1, r.height // n)), Image.BOX).resize(r.size, Image.NEAREST), box[:2]); return im
def place(im, fade=170):  # 가로 꽉 채워 위에 붙이고 아래는 검정으로
    im = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS); bg = Image.new("RGB", (W, H), (8, 8, 10)); m = Image.new("L", im.size, 255); d = ImageDraw.Draw(m)
    if im.height < H:
        for y in range(fade): d.line((0, im.height - fade + y, W, im.height - fade + y), fill=round(255 * (1 - y / (fade - 1))))
    bg.paste(im, (0, 0), m); return bg
def body(bg, out, sub, t, src=""):
    ls = t.split("\n"); ts = 62; d = ImageDraw.Draw(bg); q = lambda l: l.replace("'", "")
    while any(d.textlength(q(l), font=F("Black", ts)) > W - 180 for l in ls): ts -= 2
    y0 = y = H - 140 - round(len(ls) * ts * 1.2) - 58; gt = max(0, y - 300); g = Image.new("L", (1, H), 0)
    for k in range(gt, H):
        p = (k - gt) / (H - gt); g.putpixel((0, k), int(255 * (.75 * p / .45 if p < .45 else .75 + .2 * (p - .45) / .55)))
    bg.paste((0, 0, 0), (0, 0), g.resize((W, H))); lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay)
    d.text((90, y + 36), sub, font=F("Medium", 36), fill=(255, 216, 77), anchor="ls"); y += 58; f = F("Black", ts); hi = False
    for k, l in enumerate(ls):
        x = 90
        for i, s in enumerate(l.split("'")):
            if i: hi = not hi
            d.text((x, y + ts + k * ts * 1.2), s, font=f, fill=(255, 216, 77) if hi else (255, 255, 255), anchor="ls"); x += d.textlength(s, font=f)
    if src: d.text((W - 36, 52), src, font=F("Medium", 22), fill=(255, 255, 255, 190), anchor="rs")
    sh = Image.new("RGBA", (W, H)); sh.putalpha(lay.split()[3].filter(ImageFilter.GaussianBlur(8)).point(lambda v: int(v * .6)))
    im = Image.alpha_composite(Image.alpha_composite(bg.convert("RGBA"), sh), lay)
    lg = Image.open("brand/logo_typo_A.png").convert("RGBA"); lg = lg.resize((round(lg.width * 40 / lg.height), 40), Image.LANCZOS); lg.putalpha(lg.split()[3].point(lambda v: int(v * .75)))
    im.alpha_composite(lg, ((W - lg.width) // 2, H - 102)); im.convert("RGB").save(D + out, quality=93)
grad = mosaic(up(o("grad.png")), (1670, 500, 2460, 770), 42)
place(grad.crop((150, 20, 2620, 1680))).save(C + "cover_v3.png")
st = o("stage.png"); st.paste(st.crop((722, 278, 778, 348)), (662, 278)); st = up(st.crop((385, 325, 942, 896))); st = mosaic(st, (220, 300, 540, 410), 22)
FB = "사진: 아이유 고등학교 스승 페이스북"
body(place(o("iu_nocmt.png").crop((8, 8, 1290, 916))), "02.jpg", "아이유와 소녀시대 유리에게 선결제 요구가 쏟아지자", "23일 아이유 '댓글창'이 닫혔고\n24일 유리 측은 '고소'를 예고했다", "화면: 아이유 인스타그램")
body(place(st), "03.jpg", "25일, 이번엔 아이유의 고등학교 스승이 나섰다", "“나의 '제자 아이유'에게\n탄핵에 반대하는 대학생들에게\n선결제하지 않았다고 비난하는\n거지XX들은 보거라”", FB)
body(place(grad.crop((40, 24, 1540, 1680))), "04.jpg", "대학 생활을 권했더니 아이유는 이렇게 답했다고 한다", "“선생님 저는 '가수'인데요 뭐.\n지금은 대학에 갈 필요가\n없다고 생각해요”", FB)
body(place(up(o("jin.png").crop((522, 35, 1038, 619)))), "05.jpg", "2년 전, 집회 가는 팬들에게 선결제한 일을 두고는", "“얼마나 '아름다운 소신'이냐”", "사진: 스타뉴스")
body(place(grad.crop((1540, 60, 2800, 1635))), "06.jpg", "그러고는 선결제를 요구하는 사람들에게", "“남에게 기부를 강요하기 전에\n하고 싶으면 네놈들이\n벌어서 '직접' 해라”", FB)
b = o("fbfull.png")
for x in ((258, 54, 322, 90), (582, 454, 794, 490)): b.paste(b.crop(x).filter(ImageFilter.GaussianBlur(9)), x[:2])
d = ImageDraw.Draw(b)
for l in ((386, 448, 814, 448), (18, 488, 456, 488)): d.line(l, fill=(226, 32, 32), width=4)
f = Image.new("RGB", (894, 780), (255, 255, 255)); f.paste(b, (30, 25)); f.save(C + "s7.png")
R = ["구걸하는 것이 아니고 형평성을 비유", "그게 진짜 공짜 좋아서 그러겠어요.", "참 된 선생님, 아이유가 뭘 하든 아이유 맘이지.", "그런데 김흥국이나 최시원,정용진한테는 아무소리 안하면서 왜 아이유한데 밥사달라고 구걸하고 있는거예요?"]
json.dump([dict(kind="capture", bg=C + "cover_v3.png", out=D + "07.jpg", sub="스승의 글 원문", cap=C + "s7.png", cap_w=920, cap_max_h=850, title="마지막 줄은 '#아이유건들지마라'", note="아이유 고등학교 스승 페이스북(2026.12.25)"),
  dict(kind="reactions", bg=C + "cover_v3.png", out=D + "08.jpg", sub="그런데 반응은 갈렸다", items=R, title="'강요'일까 '이중잣대' 지적일까", note="스승 페이스북 글 댓글(2026.12.25)")], open(D + "graphics.json", "w"), ensure_ascii=False, indent=1)
