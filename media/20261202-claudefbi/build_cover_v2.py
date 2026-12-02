"""표지 v2(사용자 요청 12.2 22:21): 실제 MBC 영상 속 클로드 화면 + MBC 인스타 보도 제목 캡처 + 구어체 제목."""
import sys, shutil; sys.path.insert(0, ".")
from PIL import Image, ImageDraw, ImageFilter
from cardnews.render import render
D = "media/20261202-claudefbi/"
def portrait(src, x, out, y0=0, h=870):
    ph = Image.open(D + "cand/" + src); w = int(h * 0.8)
    ph.crop((x, y0, x + w, y0 + h)).save(D + "cand/" + out, quality=95)
portrait("g2.jpg", 330, "v2_welcome.jpg")
portrait("g7.jpg", 120, "v2_typing.jpg")
portrait("f86.jpg", 560, "v2_logo.jpg")
# MBC 인스타 게시물 제목 캡처(계정명 + 제목 두 줄)
cap = Image.open(D + "cand/mbc_ig_title.jpg").convert("RGB").crop((672, 250, 1400, 385))
cw = 900; ch = round(cap.height * cw / cap.width); cap = cap.resize((cw, ch), Image.LANCZOS)
def add_cap(path):
    im = Image.open(path).convert("RGB")
    pad = 22; bw, bh = cw + pad * 2, ch + pad * 2
    x, y = (1080 - bw) // 2, 985 - bh
    sh = Image.new("L", im.size, 0); ImageDraw.Draw(sh).rounded_rectangle((x, y + 8, x + bw, y + bh + 8), 26, fill=150)
    im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)))
    box = Image.new("RGB", (bw, bh), (37, 39, 43)); box.paste(cap, (pad, pad))
    m = Image.new("L", (bw, bh), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, bw - 1, bh - 1), 26, fill=255)
    im.paste(box, (x, y), m); im.save(path, quality=93)
C = {
 "A": ("v2_welcome2.jpg", "AI 답변에 빡쳐서 \"본사 폭파\" 쳤다가\n집에 '경찰' 왔다 ㄷㄷ"),
 "B": ("v2_logo2.jpg", "AI한테 \"본사 폭파하겠다\" 했다가\n진짜 '경찰' 옴 ㄷㄷ"),
 "C": ("v2_logo2.jpg", "AI한테 화풀이 한 줄 했다가\n'경찰'이 집까지 찾아옴"),
}
for k, (p, t) in C.items():
    f = render([{"t": t, "b": "", "lay": "one", "image": D + "cand/" + p}], D + "tmp_" + k)
    out = D + f"cand/v2cover_{k}.jpg"; shutil.copy(f[0], out); shutil.rmtree(D + "tmp_" + k); add_cap(out)
ims = [Image.open(D + f"cand/v2cover_{k}.jpg").resize((432, 540)) for k in C]
c = Image.new("RGB", (442 * 3 - 10, 540), (40, 40, 40))
for i, im in enumerate(ims): c.paste(im, (i * 442, 0))
c.save(D + "cand/v2cover_compare.jpg", quality=90)
