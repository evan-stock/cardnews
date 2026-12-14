"""6번(흰 배경 캡처 카드) 영상 장 만들기 — 20261214-muskt.
video_cap_card.py single(theme light)로 틀을 그리되 캡처 자리를 자홍색으로 채워 상자 위치를 찾고,
그 자리에 원본 영상(잘라서 맞춤) + 장면 안 한글 말자막을 얹어 mp4로 만든다.
python3 media/20261214-muskt/build6.py media/20261214-muskt/spec6.json [out 끝 일부]
spec: {"out","src","segs":[[a,b,[x,y,w,h]],...],"sub","title","box_h","subs":[[a,b,"자막"],...]}  자막 시각은 이은 영상 기준 초.
영상이 없는 장은 {"still":true, ...video_cap_card single spec}로 jpg만 만든다."""
import json, os, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import video_cap_card as vc  # noqa: E402


def card(s, cap_path):
    spec = {"kind": "single", "theme": "light", "cap": cap_path, "fit": "cover", "box_h": s.get("box_h", 563),
            "src": s.get("src", "영상: TomorrowX Summit(iConnections) 11.18"), "title": s.get("title", ""),
            "sub": s.get("sub", "")}
    for k in ("body", "title_size", "top", "box_w"):
        if k in s:
            spec[k] = s[k]
    return vc.single(spec)


def sub_png(text, w, h, path):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = vc.F("ExtraBold", 46)
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        y = h - 40 - 46 - (len(lines) - 1 - i) * 62
        vc.draw_rich_center(d, w / 2, y, ln, f, stroke=3)
    im.save(path)


def build(s):
    tmp = tempfile.mkdtemp()
    out = os.path.join(BASE, s["out"])
    if s.get("still"):
        im = card(s, os.path.join(BASE, s["cap"]))
        im.save(out, quality=93)
        print("ok", out); return
    mag = os.path.join(tmp, "mag.png")
    Image.new("RGB", (1000, s.get("box_h", 563)), (255, 0, 255)).save(mag)
    im = card(s, mag)
    a = np.array(im).astype(int)
    m = (abs(a[..., 0] - 255) < 8) & (a[..., 1] < 8) & (abs(a[..., 2] - 255) < 8)
    ys, xs = np.where(m)
    bx, by, bw, bh = xs.min(), ys.min(), xs.max() - xs.min() + 1, ys.max() - ys.min() + 1
    # 틀(자홍 자리 비움) + 마스크
    frame = im.convert("RGBA")
    fa = np.array(frame); fa[m, 3] = 0
    fp = os.path.join(tmp, "frame.png"); Image.fromarray(fa).save(fp)
    segs = s["segs"]
    dur = round(sum(b - a_ for a_, b, _ in segs), 3)
    pre = ""
    for i, (a_, b, (x, y, w, h)) in enumerate(segs):
        pre += (f"[0:v]trim={a_}:{b},setpts=PTS-STARTPTS,crop={w}:{h}:{x}:{y},"
                f"scale={bw}:{bh}:flags=lanczos,unsharp=5:5:0.5,fps=30,setsar=1[sv{i}];"
                f"[0:a]atrim={a_}:{b},asetpts=PTS-STARTPTS[sa{i}];")
    pre += "".join(f"[sv{i}][sa{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=1[v0][aud];"
    inputs = ["-i", os.path.join(BASE, s["src_video"]), "-i", fp]
    fc = pre + f"color=c=black:s=1080x1350:r=30:d={dur}[bg];[bg][v0]overlay={bx}:{by}:shortest=1[a0]"
    last = "a0"
    for i, (a_, b, txt) in enumerate(s.get("subs", [])):
        sp = os.path.join(tmp, f"sub{i}.png"); sub_png(txt, bw, bh, sp)
        inputs += ["-i", sp]
        fc += f";[{last}][{i + 2}:v]overlay={bx}:{by}:enable='between(t,{a_},{b})'[c{i}]"
        last = f"c{i}"
    fc += f";[{last}][1:v]overlay=0:0,format=yuv420p[o]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", fc, "-map", "[o]", "-map", "[aud]",
                    "-t", str(dur), "-c:v", "libx264", "-crf", "19", "-c:a", "aac", "-b:a", "128k",
                    "-movflags", "+faststart", out], check=True)
    print("ok", out, (bx, by, bw, bh), dur)


if __name__ == "__main__":
    for s in json.load(open(sys.argv[1])):
        if len(sys.argv) < 3 or s["out"].endswith(sys.argv[2]):
            build(s)
