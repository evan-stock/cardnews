"""20261209-signal2 표지 v4 (사용자 12.09: AI로 하단 채우고 얼굴 너무 크지 않게, 인물사진 표지(누끼+그림자) 적용).
바탕 = tvN 방송 화면(로고 지움)을 작게 두고 gemini-3.1-flash-image로 아래·양옆 이어 그림(cand/ai_outpaint.jpg)."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
from PIL import Image, ImageFilter
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
from rembg import remove, new_session
D = Path('media/20261209-signal2'); S = D / 'src'
W, H = 1080, 1350
ai = Image.open(D / 'cand/ai_outpaint.jpg').convert('RGB')
ai = ai.resize((1130, round(1130 * ai.height / ai.width)), Image.LANCZOS).crop((25, 62, 25 + W, 62 + H))  # 얼굴 작게 + 머리 위 잘린 선은 화면 위 끝으로
person = remove(ai, session=new_session('u2net_human_seg')); person.save(S / 'person_v4.png')
# 배경은 흐리고 어둡게 → 원본·AI 이음새가 안 보이게, 인물만 또렷하게
from PIL import ImageEnhance
base = ImageEnhance.Brightness(ai.filter(ImageFilter.GaussianBlur(14))).enhance(0.7)
a = person.split()[3]
sh = Image.new('L', (W, H), 0); sh.paste(a.point(lambda v: int(v * 0.75)), (18, 14))
base.paste(Image.new('RGB', (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(22)))
base.paste(person, (0, 0), person)
base.save(S / 'cover_bg4.jpg', quality=95)
f = render([{"t": "'시그널2' 보던 시청자들이\n바로 TV '꺼버린' 이유", "b": "", "lay": "one", "image": str(S / 'cover_bg4.jpg')},
            {"t": "x", "b": "", "image": str(S / 'cover_bg4.jpg')}], str(D / '_r'))
Path(f[0]).replace(D / 'v3/01.jpg'); Path(f[1]).unlink(); (D / '_r').rmdir(); print('ok')
