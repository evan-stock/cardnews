"""4번 stack(위아래 두 장면) 영상 장(2026.12.04 사용자 "4번 양식 위아래로").
위 = 앞 구간(주로 질문), 아래 = 뒤 구간(주로 답). 위가 재생되는 동안 아래는 첫 장면 정지·어둡게, 끝나면 위 정지·어둡게 + 아래 재생.
말자막은 장면마다 아래 55px 위(규칙), 젠슨 황 말 노랑. 출처는 위 장면 오른쪽 아래, 로고 왼쪽 위."""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, "scripts")
import video_cap_card as V
src = open("media/20261204-jensenhear/build_video_subs.py").read()
ns = {}; exec(src[src.index("CL = ["):src.index("mask = Image.new")], ns); CL = ns["CL"]
M = Path("media/20261204-jensenhear"); O = M / "stk"; O.mkdir(exist_ok=True)
FW, FH = 1080, 675
SPLIT = {"02": 28.5, "03": 22.2, "04": 51.1, "05": 32.8, "06": 31.6, "07": 33.3, "08": 36.4, "09": 34.6}
SRC = "미 상원 은행위원회 공식 중계(12.3)"

# 고정 덧판: 두 장면 아래 그라데이션 + 출처 + 로고
ov = Image.new("RGBA", (1080, 1350), (0, 0, 0, 0))
g = Image.new("L", (1, FH), 0)
for y in range(FH):
    g.putpixel((0, y), 0 if y < FH * 0.55 else int(150 * ((y - FH * 0.55) / (FH * 0.45)) ** 1.3))
g = g.resize((FW, FH)); blk = Image.new("RGBA", (FW, FH), (0, 0, 0, 255)); blk.putalpha(g)
ov.alpha_composite(blk, (0, 0)); ov.alpha_composite(blk, (0, FH))
d = ImageDraw.Draw(ov); fs = V.F("SemiBold", 22); tw = d.textlength(SRC, font=fs)
d.text((FW - 30 - tw, 655 - fs.getbbox("가")[3]), SRC, font=fs, fill=(255, 255, 255, 180), stroke_width=1, stroke_fill=(0, 0, 0, 120))
V.logo(ov, 44, 40, 34)
ov.save(O / "ov.png")
dim = Image.new("RGBA", (FW, FH), (0, 0, 0, 120)); dim.save(O / "dim.png")

def sub_png(jensen, text, panel, p):
    im = Image.new("RGB", (FW, FH), (0, 0, 0)); m = Image.new("L", (FW, FH), 0)
    # 검은 바탕에 그린 뒤, 밝기로 투명도 대신 → 정확한 외곽선 위해 RGBA 직접
    lay = Image.new("RGBA", (FW, FH), (0, 0, 0, 0))
    t = text.replace("'", "’"); t = f"'{t}'" if jensen else t
    V.subtitle(lay, t, FH - 55, size=58)
    full = Image.new("RGBA", (1080, 1350), (0, 0, 0, 0)); full.alpha_composite(lay, (0, panel * FH)); full.save(p)

for n, v, a, b, subs, key in CL:
    sp = SPLIT[n]; d1, d2 = sp - a, b - sp
    sv = str(M / f"video/{v}.mp4")
    ins = ["-i", sv, "-i", sv, "-loop", "1", "-i", str(O / "ov.png"), "-loop", "1", "-i", str(O / "dim.png")]
    pngs = []
    for k, (t, j, txt) in enumerate(subs):
        p = O / f"sub_{n}_{k}.png"; sub_png(j, txt, 0 if t < sp else 1, p); pngs.append(p)
        ins += ["-loop", "1", "-i", str(p)]
    crop = "crop=1152:720:64:0,scale=1080:675"
    fc = (f"color=c=black:s=1080x1350:r=30:d={b - a:.2f}[base];"
          f"[0:v]trim={a}:{sp},setpts=PTS-STARTPTS,{crop},fps=30,tpad=stop_mode=clone:stop_duration={d2 + 0.5:.2f}[top];"
          f"[1:v]trim={sp}:{b},setpts=PTS-STARTPTS,{crop},fps=30,tpad=start_mode=clone:start_duration={d1:.2f}[bot];"
          f"[base][top]overlay=0:0[x1];[x1][bot]overlay=0:{FH}[x2];[x2][2:v]overlay=0:0[x3];"
          f"[x3][3:v]overlay=0:{FH}:enable='lt(t,{d1:.2f})'[x4];[x4][3:v]overlay=0:0:enable='gte(t,{d1:.2f})'[s0];")
    last = "s0"
    for k, (t, j, _) in enumerate(subs):
        panel_end = sp if t < sp else b
        nxt = [s[0] for s in subs[k + 1:] if (s[0] < sp) == (t < sp)]
        s1 = (nxt[0] - a) if nxt else (b - a + 1)  # 위 장면 마지막 자막은 아래 장면 재생 중에도 남긴다
        fc += f"[{last}][{4 + k}:v]overlay=0:0:enable='between(t,{t - a:.2f},{s1:.2f})'[s{k + 1}];"; last = f"s{k + 1}"
    fc += f"[{last}]format=yuv420p[o];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000[au]"
    out = O / f"{n}.mp4"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex", fc, "-map", "[o]", "-map", "[au]", "-t", f"{b - a:.2f}",
                    "-c:v", "libx264", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
                    "-use_editlist", "0", "-movflags", "+faststart", str(out)], check=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{d1 + 1.5:.2f}", "-i", str(out), "-frames:v", "1", "-q:v", "2", str(O / f"{n}.jpg")], check=True)
    print(out, round(b - a, 1))
