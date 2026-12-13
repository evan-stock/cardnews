"""표지: 대통령 연설 사진(파이낸셜뉴스·청와대통신사진기자단 12.11, 화질 개선) + 엑스 글 '명예훼손 범죄' 한 줄 카드(인물 뒤, 왼쪽 입·턱 높이).
지침 '인물 + 직접 쓴 발언 캡처 카드' 구도. BG(배경 파일), CW(카드 가로), CX0·CTOP(카드 위치), OUT, T(제목)로 조절."""
import os, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
from playwright.sync_api._generated import BrowserType
_o = BrowserType.launch
BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path("media/20261213-bundang"); C = D / "cand"; W, H = 1080, 1350
E = os.environ.get

base = Image.open(C / E("BG", "bg_up.jpg")).convert("RGB").resize((W, H), Image.LANCZOS)

# 인물 마스크(rembg isnet-general-use, 한 번 만들어 저장)
mp = C / ("mask_" + E("BG", "bg_up.jpg").rsplit(".", 1)[0] + ".png")
if not mp.exists():
    from rembg import remove, new_session
    m = remove(base, session=new_session(E("MODEL", "isnet-general-use")), only_mask=True)
    m.save(mp)
pm = Image.open(mp).convert("L").resize((W, H)).filter(ImageFilter.GaussianBlur(1.5))

# 카드: 엑스 머리(사진·이름·아이디) + '명예훼손 범죄에도 해당할 수 있습니다.' 한 줄(본인 글만)
px = Image.open(C / "raw_pres_x.png").convert("RGB")
head = px.crop((10, 18, 360, 106))
seg = px.crop((632, 836, 1070, 878)); da = px.crop((26, 880, 66, 922))
line = Image.new("RGB", (seg.width + da.width - 1, seg.height), (255, 255, 255))
line.paste(seg, (0, 0)); line.paste(da, (seg.width - 1, 0))
PAD = 30
cw0 = max(head.width, line.width) + PAD * 2
card = Image.new("RGB", (cw0, PAD + head.height + 18 + line.height + PAD), (255, 255, 255))
card.paste(head, (PAD - 6, PAD - 6)); card.paste(line, (PAD, PAD + head.height + 18))
d = ImageDraw.Draw(card)  # 밑줄(빨강, 다른 장과 같은 굵기)
a = np.asarray(line.convert("L")) < 120; ys = np.where(a.any(1))[0]; xs = np.where(a.any(0))[0]
yb = PAD + head.height + 18 + ys[-1] + 6
d.rectangle((PAD + xs[0], yb, PAD + xs[-1], yb + 4), fill=(226, 32, 32))
cw = int(E("CW", 520)); card = card.resize((cw, round(card.height * cw / card.width)), Image.LANCZOS); ch = card.height
cx0, cy0 = int(E("CX0", 30)), int(E("CTOP", 560))

out = base.copy()
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx0, cy0 + 14, cx0 + cw, cy0 + ch + 14), radius=22, fill=170)
out.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
cm = Image.new("L", (cw, ch), 0); ImageDraw.Draw(cm).rounded_rectangle((0, 0, cw - 1, ch - 1), radius=22, fill=255)
out.paste(card, (cx0, cy0), cm)
ps = Image.new("L", (W, H), 0); ps.paste(pm.point(lambda v: int(v * 0.75)), (18, 14))
out.paste(Image.new("RGB", (W, H)), (0, 0), ps.filter(ImageFilter.GaussianBlur(22)))
out.paste(base, (0, 0), pm)
name = E("OUT", "cover_a.jpg")
out.save(C / ("card_" + name), quality=95)
T = E("T", "'17억 근저당' 비판에 대통령이 꺼낸 말\n\"'명예훼손 범죄'\"")
f = render([{"t": T, "b": "", "lay": "one", "image": str(C / ("card_" + name))}], str(D / "_r"))[0]
Path(f).replace(C / name); (D / "_r").rmdir()
print(C / name)
