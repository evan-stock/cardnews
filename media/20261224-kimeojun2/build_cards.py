"""20261224-kimeojun2 김어준 청년 발언 — 안쪽 영상 장. 20261224-hostspeech/build_cards.py를 4번 검은 바탕 single로 바꾼 것, 장 내용은 slides.json."""
import json, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageChops
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R)); sys.path.insert(0, str(R / "scripts"))
import video_cap_card as V
D = Path(__file__).resolve().parent
VD = D / "video"  # b.mp4 = 20261224-kimeojun2-b/video/y1.mp4(27:15~29:10 구간)
BW = 920

CROP = (966, 146, 1920, 996)  # 두 화면 중 김어준 쪽만, 위 프로그램 로고·아래 명패 제외
SRC = "영상: 김어준의 겸손은힘들다 뉴스공장(12.24)"
SLIDES = json.load(open(D / "slides.json"))


def slide_bg(src, sub, title, bh):
    ph = Image.new("RGB", (BW, bh), (255, 0, 255)); ph.save("/tmp/kim_ph.png")
    s = {"kind": "single", "cap": "/tmp/kim_ph.png", "fit": "cover", "box_w": BW, "box_h": bh,
         "src": src, "sub": sub, "title": title}
    im = V.single(s)
    px = im.load(); xs, ys = [], []
    for y in range(0, im.height, 2):
        for x in range(0, im.width, 2):
            r, g, b = px[x, y]
            if r > 200 and g < 60 and b > 200: xs.append(x); ys.append(y)
    box = (min(xs), min(ys), max(xs) + 2, max(ys) + 2)
    Image.new("RGB", (BW, bh), (20, 20, 22)).save("/tmp/kim_ph.png")  # 모서리에 분홍이 남지 않게 어두운 바탕으로 다시
    return V.single(s), box


def sub_png(box, who, text, path):
    im = Image.new("RGBA", (1080, 1350), (0, 0, 0, 0))
    x0, y0, x1, y1 = box; hh = y1 - y0
    g = Image.new("L", (1, hh), 0)
    for y in range(hh):
        g.putpixel((0, y), 0 if y < hh * 0.5 else int(150 * ((y - hh * 0.5) / (hh * 0.5)) ** 1.3))
    g = g.resize((x1 - x0, hh))
    mask = Image.new("L", (x1 - x0, hh), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, x1 - x0 - 1, hh - 1), 18, fill=255)
    im.paste(Image.new("RGBA", (x1 - x0, hh), (0, 0, 0, 255)), (x0, y0), ImageChops.multiply(g, mask))
    txt = Image.new("RGBA", (x1 - x0, hh), (0, 0, 0, 0))
    V.subtitle(txt, text, hh - 34, size=46)
    if who:
        d = ImageDraw.Draw(txt); f = V.F("ExtraBold", 30); f48 = V.F("ExtraBold", 48)
        n = len(V.wrap(d, V.plain(text), f48, txt.width - 140))
        pitch = round(48 * 78 / 58)
        top = hh - 34 - f48.getbbox("가")[3] - pitch * (n - 1)
        w = d.textlength(who, font=f); cx = txt.width / 2
        d.rounded_rectangle((cx - w / 2 - 16, top - 60, cx + w / 2 + 16, top - 14), 10, fill=(255, 255, 255, 255))
        d.text((cx - w / 2, top - 56), who, font=f, fill=(12, 12, 14, 255))
    im.alpha_composite(txt, (x0, y0)); im.save(path)


def build(sl):
    out, srcf, t0, t1, crop, src, sub, title, subs = sl
    cw, ch = crop[2] - crop[0], crop[3] - crop[1]
    bh = round(BW * ch / cw / 2) * 2
    bg, box = slide_bg(src, sub, title, bh)
    x0, y0, x1, y1 = box; bw, bh = (x1 - x0) // 2 * 2, (y1 - y0) // 2 * 2
    bg.save(D / "_bg.png")
    mask = Image.new("L", (bw, bh), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, bw - 1, bh - 1), 18, fill=255)
    mask.save(D / "_mask.png")
    ins = ["-loop", "1", "-i", str(D / "_bg.png"), "-ss", str(t0), "-t", str(t1 - t0), "-i", str(VD / srcf), "-loop", "1", "-i", str(D / "_mask.png")]
    fc = [f"[1:v]crop={cw}:{ch}:{crop[0]}:{crop[1]},scale={bw}:{bh}:flags=lanczos,format=rgba[v]",
          "[2:v]format=gray[m]", "[v][m]alphamerge[vm]", f"[0:v][vm]overlay={x0}:{y0}:shortest=1[b0]"]
    last = "b0"
    rel = [(max(a, t0) - t0, min(b, t1) - t0, w, t) for a, b, w, t in subs if b > t0 and a < t1]
    for i, (a, b, who, t) in enumerate(rel):
        p = D / f"_sub{i}.png"; sub_png((x0, y0, x0 + bw, y0 + bh), who, t, p)
        ins += ["-loop", "1", "-i", str(p)]
        fc.append(f"[{last}][{3+i}:v]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})'[s{i}]"); last = f"s{i}"
    fc.append(f"[{last}]fps=30,format=yuv420p[o]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(fc), "-map", "[o]", "-map", "1:a",
                    "-c:v", "libx264", "-preset", "veryfast", "-profile:v", "high", "-crf", "20", "-c:a", "aac", "-ar", "48000", "-b:a", "160k",
                    "-movflags", "+faststart", "-t", str(round(t1 - t0 - 0.05, 2)), str(D / out)], check=True)
    # 미리보기용 정지 화면(첫 말자막 시점)
    tt = (rel[0][0] + 0.8) if rel else 3
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{tt:.2f}", "-i", str(D / out), "-frames:v", "1", "-q:v", "3",
                    str(D / out.replace(".mp4", "_still.jpg"))], check=True)
    for f in list(D.glob("_sub*.png")) + [D / "_bg.png", D / "_mask.png"]: f.unlink()


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    for s in SLIDES:
        if what in ("all", s["out"][:2]):
            build((s["out"], s.get("src", "y1.mp4"), s["t0"], s["t1"], tuple(s.get("crop", CROP)), SRC, s["sub"], s["title"], [(a, b, "", t) for a, b, t in s["subs"]])); print("ok", s["out"])
