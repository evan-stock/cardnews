"""세로 원본(686x1280)을 4번 stack 장면 칸(1080x675)에 과하게 자르지 않고 넣기:
장면은 위 y0~y1만 살짝 잘라 높이 675에 맞추고, 양옆은 같은 장면을 흐리고 어둡게 깐다."""
import subprocess, sys, json
from pathlib import Path
from PIL import Image, ImageFilter, ImageEnhance, ImageOps
D = Path(__file__).resolve().parent
V = D / "video" / "v1.mp4"
W, H = 1080, 675
def grab(t):
    p = D / "sc" / f"raw_{t}.png"
    if not p.exists():
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(V), "-frames:v", "1", str(p)], check=True)
    return Image.open(p).convert("RGB")
def slot(t, y0=0, y1=1040, name=None):
    im = grab(t)
    fg = im.crop((0, y0, im.width, y1))
    fg = fg.resize((round(fg.width * H / fg.height), H), Image.LANCZOS)
    bg = ImageOps.fit(im, (W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(30))
    bg = ImageEnhance.Brightness(bg).enhance(0.45)
    bg.paste(fg, ((W - fg.width) // 2, 0))
    out = D / "sc" / (name or f"s_{t}.jpg")
    bg.save(out, quality=94)
    return out
if __name__ == "__main__":
    for a in json.loads(sys.argv[1]):
        print(slot(*a) if isinstance(a, list) else slot(a))
