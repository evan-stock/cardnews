"""20261218-kbonus 표지: 조국 사진(오마이뉴스 게재, 11.29 창당 1000일 기념식) 꽉 + 실제 페이스북 글 제목 카드 + lay one 제목.
참고 bythepulse 표지(조국 사진 + 작은 인용 카드 + 두 줄 제목)를 우리 lay one 으로 옮김. 저장소 루트에서 실행.
사용: python media/20261218-kbonus/cover.py <출력>  (THIN, BOLD 환경변수로 문구 바꿈)"""
import sys, os, subprocess
from PIL import Image, ImageDraw, ImageFilter
D = "media/20261218-kbonus"; W, H = 1080, 1350
out = sys.argv[1]
ph = Image.open(f"{D}/cand/cho_photo.jpg").convert("RGB")
s = H / ph.height; ph = ph.resize((round(ph.width * s), H), Image.LANCZOS)
x0 = int(os.environ.get("CX", (ph.width - W) // 2)); ph = ph.crop((x0, 0, x0 + W, H))
ph = ph.filter(ImageFilter.UnsharpMask(radius=2, percent=50, threshold=2))
bgp = "/tmp/kb_bg.jpg"; ph.save(bgp, quality=95)
tmp = "/tmp/kb_lay.jpg"
subprocess.run([sys.executable, f"{D}/cover_lay.py", bgp, tmp, os.environ.get("THIN", "반도체 초과세수 '국민배당'"),
                os.environ.get("BOLD", "조국·친명까지 '반대한 이유'"), "", "0", "0"], check=True)
im = Image.open(tmp).convert("RGBA")
cap = Image.open(f"{D}/cand/fb_cover.png").convert("RGB")
cw = int(os.environ.get("CW", 900)); k = (cw - 40) / cap.width
cap = cap.resize((cw - 40, round(cap.height * k)), Image.LANCZOS)
card = Image.new("RGBA", (cw, cap.height + 30), (255, 255, 255, 255)); card.paste(cap, (20, 15))
m = Image.new("L", card.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, card.width - 1, card.height - 1), 26, fill=255)
card.putalpha(m)
cx = int(os.environ.get("KX", (W - cw) // 2)); cy = int(os.environ.get("KY", 1000 - card.height))
sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
ImageDraw.Draw(sh).rounded_rectangle((cx + 6, cy + 12, cx + cw + 6, cy + card.height + 12), 26, fill=(0, 0, 0, 150))
im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(16)))
im.alpha_composite(card, (cx, cy))
im.convert("RGB").save(out, quality=93)
print("saved", out, card.size, cy)
