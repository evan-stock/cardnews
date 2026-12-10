"""20261210-pdcheat2 PD수첩 '시험 부정과 브로커들'(12.8) — 사용자 지시(12.10 18:06): 엑스 게시물에 올라온 방송 캡처 7장을 그대로 쓴다(새로 캡처·자르기 안 함).
4:5인 캡처는 그대로, 짧은 캡처는 검정 1080x1350 가운데에 두고 아래 여백에 출처·로고. 표지·CTA는 lay one."""
import os, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
from playwright.sync_api._generated import BrowserType
_o = BrowserType.launch
if os.path.exists("/opt/pw-browsers/chromium"):
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path("media/20261210-pdcheat2"); V = D / "video"
import glob
FONT = (glob.glob("**/Pretendard-SemiBold.*", recursive=True) or glob.glob("**/Pretendard*.otf", recursive=True))[0]
LOGO = Image.open("brand/logo_typo_A.png").convert("RGBA")
SRC = "영상: MBC 「PD수첩」 '시험 부정과 브로커들'(12.8 방송)"
for i in range(1, 8):
    im = Image.open(V / f"v{i}.jpg").convert("RGB")
    if im.size == (1080, 1350):
        im.save(D / f"{i+1:02d}.jpg", quality=95); continue
    im = im.resize((1080, round(1080 * im.height / im.width)), Image.LANCZOS)
    c = Image.new("RGB", (1080, 1350), (10, 10, 12)); y0 = (1350 - im.height) // 2; c.paste(im, (0, y0))
    d = ImageDraw.Draw(c); ft = ImageFont.truetype(FONT, 22)
    d.text((1080 - 30 - d.textlength(SRC, font=ft), y0 - 40), SRC, font=ft, fill=(150, 156, 164))
    lh = 34; lg = LOGO.resize((round(LOGO.width * lh / LOGO.height), lh), Image.LANCZOS)
    c.paste(lg, ((1080 - lg.width) // 2, y0 + im.height + (1350 - y0 - im.height - lh) // 2), lg)
    c.save(D / f"{i+1:02d}.jpg", quality=95)
COVER = os.environ.get("COVER", "PD수첩 전화 받은 부정행위 학생\n\"대학 어디 나왔어?\"")
CTA = "돈으로 산 시험 점수\n'여러분 생각은?'"
CTA_B = "다음엔 PD수첩이 밝힌 브로커 수법을 이어서 올립니다"
files = render([{"t": COVER, "b": "", "lay": "one", "image": str(V / "v5.jpg")},
                {"t": CTA, "b": CTA_B, "image": str(V / "v5.jpg")}], str(D / "_r"))
Path(files[0]).replace(D / "01.jpg"); Path(files[1]).replace(D / "09.jpg"); (D / "_r").rmdir()
a = Image.new("RGB", (360 * 5, 450 * 2), "white")
for k in range(1, 10): a.paste(Image.open(D / f"{k:02d}.jpg").resize((360, 450)), (((k - 1) % 5) * 360, ((k - 1) // 5) * 450))
a.save(D / "all.jpg", quality=85)
