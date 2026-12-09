"""20261209-signal2 표지 v3 (사용자 12.09: 얼굴이 글씨에 가리게 크게 넣지 말 것). 가로 방송 화면을 위에서부터 폭 맞춤 + 아래 페이드 + 누끼 그림자."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
from PIL import Image, ImageFilter, ImageDraw
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
from rembg import remove, new_session
D = Path('media/20261209-signal2'); S = D / 'src'
X0, X1 = int(os.environ.get("X0", 380)), int(os.environ.get("X1", 1480))
im = Image.open(D / 'cand/seoul_clean.png').convert('RGB')  # tvN 방송 화면(서울신문 보도), 로고 밖으로 자름
c = im.crop((X0, 0, X1, 1080)); c = c.resize((1080, round(1080 * c.height / c.width)), Image.LANCZOS)
W, H = 1080, 1350; ch = c.height
base = Image.new('RGB', (W, H)); base.paste(c, (0, 0))
fade = Image.new('L', (W, H), 0); d = ImageDraw.Draw(fade)
for y in range(ch - 260, ch): d.line([(0, y), (W, y)], fill=int(255 * (y - ch + 260) / 260))
d.rectangle((0, ch, W, H), fill=255)
base = Image.composite(Image.new('RGB', (W, H)), base, fade)
person = remove(base, session=new_session('u2net_human_seg'))
a = person.split()[3]
sh = Image.new('L', (W, H), 0); sh.paste(a.point(lambda v: int(v * 0.75)), (18, 14))
base.paste(Image.new('RGB', (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(22)))
base.paste(person, (0, 0), person)
base.save(S / 'cover_bg3.jpg', quality=95)
f = render([{"t": "'시그널2' 보던 시청자들이\n바로 TV '꺼버린' 이유", "b": "", "lay": "one", "image": str(S / 'cover_bg3.jpg')},
            {"t": "x", "b": "", "image": str(S / 'cover_bg3.jpg')}], str(D / '_r'))
Path(f[0]).replace(D / 'v3/01.jpg'); Path(f[1]).unlink(); (D / '_r').rmdir(); print('ok')
