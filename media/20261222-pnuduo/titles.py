"""20261222-pnuduo 표지 제목 후보 얹기(배경은 build_cover2.py 가 만든 cand/cover_bg2.png). 저장소 루트에서 실행."""
import subprocess, sys
from PIL import Image, ImageDraw, ImageFont
D = "media/20261222-pnuduo"; W, H = 1080, 1350
L1 = ["“판결이 마음에 안 들면", "판사를 바꾸면 되니까요”"]
L2 = ["“그 햄버거", "진짜 맛있었나 봅니다”"]
R1 = ["“우리가 하는 학생 운동은", "그저 극우 운동입니까?”"]
T = {"G": ("'극우·햄버거' 소리에 빡친", "'부산대생' 레전드 반격", L2, R1),
     "H": ("판결 맘에 안 들면 '판사 교체'?", "'부산대생' 비유 미쳤다 ㄷㄷ", L2, R1),
     "I": ("'마이크' 잡자마자 뼈 때린", "'부산대생' 노빠꾸 발언", L1, R1)}
f = ImageFont.truetype("assets/fonts/Pretendard-SemiBold.otf", 42)
for k, (a, b, l, r) in T.items():
    out = f"{D}/cand/{k}.jpg"
    subprocess.run([sys.executable, f"{D}/cover.py", f"{D}/cand/cover_bg2.png", out, a, b, "", "805", "0"], check=True)
    im = Image.open(out); d = ImageDraw.Draw(im)
    for cx, ls in ((280, l), (800, r)):
        w = max(d.textlength(t, font=f) for t in ls) + 48; cx = max(w / 2 + 28, min(W - 28 - w / 2, cx))
        d.rectangle((cx - w / 2, 800, cx + w / 2, 936), fill="white", outline=(226, 32, 32), width=7)
        for i, t in enumerate(ls): d.text((cx - w / 2 + 24, 816 + 53 * i), t, font=f, fill=(17, 17, 17))
    im.save(out, quality=93)
