"""영상 본문 장 만들기(20261214-muskt): 검정 4:5 바탕 + 위 노란 소제목·굵은 제목 + 가운데 영상 + 아래 한글 대사 자막 + 하단 로고.
python3 media/20261214-muskt/build_vid.py media/20261214-muskt/vid_spec.json
spec: [{"out":"cand/s2.mp4","src":"video/v2.mp4","start":..,"dur":..,"crop":[x,y,w,h],"sub":"..","t":"줄1\n줄2",
        "subs":[[시작,끝,"자막 '강조'"],...]}]  (자막 시각은 잘라낸 영상 기준 초)"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE = os.path.dirname(os.path.abspath(__file__))
BLACK = os.path.join(ROOT, "assets/fonts/Pretendard-Black.otf")
MED = os.path.join(ROOT, "assets/fonts/Pretendard-Medium.otf")
LOGO = os.path.join(ROOT, "brand/logo_typo_A.png")
Y = (255, 216, 77)
W, H = 1080, 1350
VY, VH = 300, 760  # 영상 상자 위치·높이


def rich(draw, x, y, text, font, base=(255, 255, 255), stroke=0, anchor_center=False):
    """'작은따옴표' 안은 노랑. 따옴표 자체는 지운다."""
    parts, cur, on = [], "", False
    for ch in text:
        if ch == "'":
            parts.append((cur, on)); cur = ""; on = not on
        else:
            cur += ch
    parts.append((cur, on))
    total = sum(draw.textlength(p, font=font) for p, _ in parts)
    if anchor_center:
        x = (W - total) / 2
    for p, hi in parts:
        draw.text((x, y), p, font=font, fill=Y if hi else base, stroke_width=stroke, stroke_fill=(0, 0, 0))
        x += draw.textlength(p, font=font)


def frame_png(s, path):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # 위: 노란 소제목 + 굵은 제목
    d.text((70, 62), s["sub"], font=ImageFont.truetype(MED, 36), fill=Y)
    f = ImageFont.truetype(BLACK, s.get("tsize", 62))
    for i, line in enumerate(s["t"].split("\n")):
        rich(d, 70, 118 + i * 80, line, f)
    # 영상 오른쪽 아래 출처
    fs = ImageFont.truetype(MED, 24)
    src = s.get("credit", "영상: TomorrowX Summit(iConnections)")
    d.text((W - 24 - d.textlength(src, font=fs), VY + VH - 40), src, font=fs, fill=(235, 235, 235),
           stroke_width=2, stroke_fill=(0, 0, 0))
    # 하단 로고
    lg = Image.open(LOGO).convert("RGBA")
    lh = 46; lg = lg.resize((int(lg.width * lh / lg.height), lh), Image.LANCZOS)
    im.alpha_composite(lg, ((W - lg.width) // 2, H - 80))
    im.save(path)


def sub_png(text, path):
    im = Image.new("RGBA", (W, 200), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(BLACK, 52)
    lines = text.split("\n")
    for i, line in enumerate(lines):
        rich(d, 0, 10 + i * 68, line, f, stroke=3, anchor_center=True)
    im.save(path)


def build(s):
    tmp = os.path.join(BASE, "cand", "_tmp"); os.makedirs(tmp, exist_ok=True)
    fp = os.path.join(tmp, os.path.basename(s["out"]) + "_frame.png")
    frame_png(s, fp)
    segs = s.get("segs") or [[s["start"], s["start"] + s["dur"], s["crop"]]]
    s["dur"] = round(sum(b - a for a, b, _ in segs), 3)
    src = os.path.join(BASE, s["src"])
    pre = ""
    for i, (a, b, (x, y, w, h)) in enumerate(segs):
        pre += (f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,crop={w}:{h}:{x}:{y},"
                f"scale={W}:{VH}:flags=lanczos,unsharp=5:5:0.5,fps=30,setsar=1[sv{i}];"
                f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[sa{i}];")
    pre += "".join(f"[sv{i}][sa{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=1[v][aud];"
    inputs = ["-i", src, "-i", fp]
    fc = (pre + f"color=c=black:s={W}x{H}:r=30:d={s['dur']}[bg];"
          f"[bg][v]overlay=0:{VY}:shortest=1[a0];[a0][1:v]overlay=0:0[b0]")
    last = "b0"
    for i, (a, b, txt) in enumerate(s.get("subs", [])):
        sp = os.path.join(tmp, f"{os.path.basename(s['out'])}_sub{i}.png")
        sub_png(txt, sp)
        inputs += ["-i", sp]
        fc += f";[{last}][{i + 2}:v]overlay=0:{VY + VH + 22}:enable='between(t,{a},{b})'[c{i}]"
        last = f"c{i}"
    fc += f";[{last}]format=yuv420p[o]"
    out = os.path.join(BASE, s["out"])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", fc, "-map", "[o]",
                    "-map", "[aud]", "-t", str(s["dur"]), "-c:v", "libx264", "-crf", "19", "-preset", "medium",
                    "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", out], check=True)
    print("ok", out)


if __name__ == "__main__":
    for s in json.load(open(sys.argv[1])):
        if len(sys.argv) < 3 or s["out"].endswith(sys.argv[2]):
            build(s)
