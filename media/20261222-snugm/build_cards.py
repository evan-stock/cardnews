"""20261222-snugm 서울대 학생총회 하이라이트 — 안쪽 영상 장(6번 흰 배경 single 틀 + 말자막, 원본 소리) + 반응 장(react_light).
20261221-caugm·20261222-pnuduo(같은 시리즈, 사용자 승인본)와 같은 틀.
사용: python media/20261222-snugm/build_cards.py [02|03|...|react]"""
import json, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageChops
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R)); sys.path.insert(0, str(R / "scripts"))
import video_cap_card as V
D = Path(__file__).resolve().parent
VD = D / "video"
BW = 1000
TG = sys.argv[1] if len(sys.argv) > 1 else ""  # 장별 임시 파일 이름(같이 돌려도 안 섞이게)

from slides import SLIDES, REACT


def slide_bg(src, sub, title, bh):
    ph = Image.new("RGB", (BW, bh), (255, 0, 255)); ph.save(f"/tmp/pnd_ph{TG}.png")
    s = {"kind": "single", "theme": "light", "cap": f"/tmp/pnd_ph{TG}.png", "fit": "cover", "box_w": BW, "box_h": bh,
         "src": src, "sub": sub, "title": title}
    im = V.single(s)
    px = im.load(); xs, ys = [], []
    for y in range(0, im.height, 2):
        for x in range(0, im.width, 2):
            r, g, b = px[x, y]
            if r > 200 and g < 60 and b > 200: xs.append(x); ys.append(y)
    box = (min(xs), min(ys), max(xs) + 2, max(ys) + 2)
    Image.new("RGB", (BW, bh), (20, 20, 22)).save(f"/tmp/pnd_ph{TG}.png")  # 모서리에 분홍이 남지 않게 어두운 바탕으로 다시
    return V.single(s), box


def sub_png(box, who, text, path, band=True):
    im = Image.new("RGBA", (1080, 1350), (0, 0, 0, 0))
    x0, y0, x1, y1 = box; hh = y1 - y0
    g = Image.new("L", (1, hh), 0)
    for y in range(hh):
        g.putpixel((0, y), (0 if y < hh * 0.5 else int(150 * ((y - hh * 0.5) / (hh * 0.5)) ** 1.3)) if not band else 0 if y < hh * 0.52 else min(255, int(255 * (y - hh * 0.52) / (hh * 0.17))))
    g = g.resize((x1 - x0, hh))
    mask = Image.new("L", (x1 - x0, hh), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, x1 - x0 - 1, hh - 1), 18, fill=255)
    im.paste(Image.new("RGBA", (x1 - x0, hh), (0, 0, 0, 255)), (x0, y0), ImageChops.multiply(g, mask))
    txt = Image.new("RGBA", (x1 - x0, hh), (0, 0, 0, 0))
    V.subtitle(txt, text, hh - 34, size=48)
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
    bg.save(D / f"_{TG}bg.png")
    mask = Image.new("L", (bw, bh), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, bw - 1, bh - 1), 18, fill=255)
    mask.save(D / f"_{TG}mask.png")
    ins = ["-loop", "1", "-i", str(D / f"_{TG}bg.png"), "-ss", str(t0), "-t", str(t1 - t0), "-i", str(VD / srcf), "-loop", "1", "-i", str(D / f"_{TG}mask.png")]
    fc = [f"[1:v]crop={cw}:{ch}:{crop[0]}:{crop[1]},scale={bw}:{bh}:flags=lanczos,format=rgba[v]",
          "[2:v]format=gray[m]", "[v][m]alphamerge[vm]", f"[0:v][vm]overlay={x0}:{y0}:shortest=1[b0]"]
    last = "b0"
    rel = [(max(a, t0) - t0, min(b, t1) - t0, w, t) for a, b, w, t in subs if b > t0 and a < t1]
    if rel and "full.mp4" in srcf:  # 말자막 사이에도 원본 자막이 비치지 않게 띠를 계속 깐다
        edges = [r[0] for r in rel[1:]] + [t1 - t0]
        rel = [(0 if i == 0 else a, edges[i], w, t) for i, (a, b, w, t) in enumerate(rel)]
    for i, (a, b, who, t) in enumerate(rel):
        p = D / f"_{TG}sub{i}.png"; sub_png((x0, y0, x0 + bw, y0 + bh), who, t, p, "full.mp4" in srcf)
        ins += ["-loop", "1", "-i", str(p)]
        fc.append(f"[{last}][{3+i}:v]overlay=0:0:enable='gte(t,{a:.2f})*lt(t,{b:.2f})'[s{i}]"); last = f"s{i}"
    fc.append(f"[{last}]fps=30,format=yuv420p[o]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(fc), "-map", "[o]", "-map", "1:a",
                    "-c:v", "libx264", "-preset", "veryfast", "-profile:v", "high", "-crf", "20", "-c:a", "aac", "-ar", "48000", "-b:a", "160k",
                    "-movflags", "+faststart", "-t", str(round(t1 - t0 - 0.05, 2)), str(D / out)], check=True)
    # 미리보기용 정지 화면(첫 말자막 시점)
    tt = (rel[0][0] + 0.8) if rel else 3
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{tt:.2f}", "-i", str(D / out), "-frames:v", "1", "-q:v", "3",
                    str(D / out.replace(".mp4", "_still.jpg"))], check=True)
    for f in list(D.glob(f"_{TG}sub*.png")) + [D / f"_{TG}bg.png", D / f"_{TG}mask.png"]: f.unlink()


def react():
    json.dump(REACT, open(D / "react.json", "w"), ensure_ascii=False, indent=1)
    subprocess.run([sys.executable, str(R / "scripts/react_light.py"), str(D / "react.json")], check=True, cwd=R)


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    for sl in SLIDES:
        if what in ("all", sl[0][:2]): build(sl); print("ok", sl[0])
    if what in ("all", "react"): react(); print("ok react")
