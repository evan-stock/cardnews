"""블라인드 캡처 잘라 붙이기 + 닉네임 흐림. 저장소 루트 아무 데서나 실행."""
from pathlib import Path
from PIL import Image, ImageFilter
C = Path(__file__).resolve().parent / "cand"
def blk(src, y0, y1, blurs=(), x0=0, x1=None):
    im = Image.open(C / f"{src}.png").convert("RGB")
    for (a, b, c, d) in blurs:
        r = im.crop((a, b, c, d)).filter(ImageFilter.GaussianBlur(9)); im.paste(r, (a, b))
    return im.crop((x0, y0, x1 or 1035, y1))
def stack(parts, name, gap=0):
    w = max(p.width for p in parts); h = sum(p.height for p in parts) + gap * (len(parts) - 1)
    bg = parts[0].getpixel((5, 5)); out = Image.new("RGB", (w, h), bg); y = 0
    for p in parts: out.paste(p, (0, y)); y += p.height + gap
    out.save(C / f"{name}.jpg", quality=95); print(name, out.size)
# 2장: 공항 배웅 인파 사진 글
stack([blk("b0_post", 240, 1362)], "c2_post")
# 3장: 망시놈들
stack([blk("b7_mangsinom", 160, 560, [(330, 222, 480, 272)])], "c3_mangsinom")
# 4장: 망시 수칙
stack([blk("b10_mangsi", 160, 970, [(330, 212, 480, 262)], x1=1148)], "c4_mangsi")
# 5장: 배웅 인파·가족 조롱
stack([blk("b2_ddeol", 270, 460, [(180, 278, 300, 312)]),
       blk("b2_ddeol", 795, 995, [(180, 805, 360, 848)]),
       blk("b4_gugyeong", 330, 530, [(170, 340, 340, 380)])], "c5_ddeol")
# 6장: 판다 비유
stack([blk("b1_panda", 740, 1585, [(170, 755, 300, 795), (840, 1465, 1075, 1535)])], "c6_panda")
# 7장: 승무원 눈물 조롱
stack([blk("b16_show", 330, 590, [(185, 338, 270, 372)]),
       blk("b16_show", 655, 860, [(185, 672, 350, 708)])], "c7_show")
# 8장: 대한항공 직원 입장 글
stack([blk("b9_last", 240, 345, [(135, 285, 230, 335)], x1=1148), blk("b9_last", 400, 1075, x1=1148)], "c8_last")
# 9장: 내부 반박
stack([blk("b4_gugyeong", 590, 905, [(170, 600, 290, 640)]),
       blk("b4_gugyeong", 975, 1225, [(170, 985, 290, 1025)]),
       blk("b16_show", 55, 250, [(185, 62, 355, 100)])], "c9_counter")
