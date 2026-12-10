"""20261210-pdcheat v2(사용자 12.10 17:24 "PD수첩 화면 그대로, 확대해서 자르지 말고 우리 자막도 넣지 말고").
4번 stack 배치(위아래 두 장면)는 유지하되 원본 1180x648 화면을 자르지 않고 가로 1080에 맞춰 통째로 넣는다(방송 자막·로고 그대로).
검정 바탕, 두 장면 붙여 세로 가운데, 위 띠 오른쪽에 출처, 아래 띠 가운데 로고. 표지(01)·CTA(13)는 v1 그대로."""
import os, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(__file__).resolve().parents[2]; os.chdir(R)
D = Path("media/20261210-pdcheat"); V1 = str(D / "video/v1.mp4"); V2 = str(D / "video/v2.mp4")
SRC = "영상: MBC 「PD수첩」 '시험 부정과 브로커들'(12.8 방송)"
CARDS = [("02", [(V1, 84.5), (V1, 86.3)]), ("03", [(V1, 88), (V1, 92.5)]),
         ("04", [(V1, 16.5), (V1, 20)]), ("05", [(V1, 27.5), (V1, 33.5)]),
         ("06", [(V1, 51.5), (V1, 62.5)]), ("07", [(V1, 68.5), (V1, 71)]),
         ("08", [(V2, 1), (V2, 13.5)]), ("09", [(V2, 10.5), (V2, 28.5)]),
         ("10", [(V2, 47), (V2, 49.5)]), ("11", [(V2, 72), (V2, 86.5)]),
         ("12", [(V2, 89), (V2, 91)])]
FONT = "fonts/Pretendard-SemiBold.otf"
if not os.path.exists(FONT):
    import glob; FONT = (glob.glob("**/Pretendard-SemiBold.*", recursive=True) or glob.glob("**/Pretendard*.otf", recursive=True))[0]
LOGO = Image.open("brand/logo_typo_A.png").convert("RGBA")
def frame(v, t):
    f = tempfile.mktemp(suffix=".png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", v, "-frames:v", "1", f], check=True)
    im = Image.open(f).convert("RGB"); return im.resize((1080, round(1080 * im.height / im.width)), Image.LANCZOS)
for n, fr in CARDS:
    a, b = frame(*fr[0]), frame(*fr[1]); h = a.height + b.height
    c = Image.new("RGB", (1080, 1350), (10, 10, 12)); y0 = (1350 - h) // 2
    c.paste(a, (0, y0)); c.paste(b, (0, y0 + a.height))
    d = ImageDraw.Draw(c); ft = ImageFont.truetype(FONT, 22)
    w = d.textlength(SRC, font=ft); d.text((1080 - 30 - w, y0 - 40), SRC, font=ft, fill=(150, 156, 164))
    lh = 34; lg = LOGO.resize((round(LOGO.width * lh / LOGO.height), lh), Image.LANCZOS)
    c.paste(lg, ((1080 - lg.width) // 2, y0 + h + ((1350 - y0 - h) - lh) // 2), lg)
    c.save(D / f"{n}.jpg", quality=92); print(n)
