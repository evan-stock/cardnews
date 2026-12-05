"""젠슨 황 디커플링 발언(12.3 상원 은행위 브리트 의원 질의) 영상 캐러셀, 4번 양식 영상 장.
기준 = media/20261204-jensenhear/build_v4form.py·build_cover_cta_video.py. 저장소 루트에서 실행.
원본 v1.mp4(1920x1080, C-SPAN 중계)는 a4.mp3(jensenhear) 37:22.16 지점과 같음(음성 상관으로 맞춤) → 자막 시각은 a4.srt 기준."""
import subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, "scripts")
import video_cap_card as V

M = Path("media/20261205-jensendecouple"); O = M; SRCV = M / "video/v1.mp4"
VY, VH = 470, 608
SRC = "영상: 미 상원 은행위원회 공식 중계(12.3)"
CROP = "crop=1400:788:100:0"  # 오른쪽 위 방송 딱지·아래 자막띠 잘라냄
ENC = ["-c:v", "libx264", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-use_editlist", "0", "-movflags", "+faststart"]

# (장, 시작, 끝, 위 작은 줄, 제목, [(시각, 젠슨 여부, 자막)], 썸네일 기준 자막 번호)
CL = [
    ("02", 0.0, 15.6, "공화당 케이티 브리트 상원의원", "\"20초 안에 장단점만\" '속사포 질문'",
     [(0.0, 0, "20초 안에, 아주 짧게 장점과 단점만 말해 주세요."),
      (6.7, 1, "전 세계가 미국 기술 위에서 산업을 돌리는 것, 그게 미국에 이득입니다.")], 1),
    ("03", 15.9, 36.2, "\"그럼 반대는요?\" 묻자", "'세계 절반을 중국에' 내준다",
     [(15.9, 0, "그럼 그 반대는요?"),
      (19.0, 1, "반대는 디커플링, 중국과 끊는 겁니다."),
      (21.7, 1, "중국 같은 나라와 끊는 순간"),
      (25.7, 1, "세계 시장 40, 50, 60%를 바로 중국에 내줍니다."),
      (31.9, 1, "세계 절반을 내주면 다시는 못 찾아옵니다.")], 3),
]


def bg(sub, title):
    im = Image.new("RGB", (1080, 1350), (13, 13, 14)); d = ImageDraw.Draw(im)
    ft = V.F("Black", 54); fs = V.F("SemiBold", 32)
    tl = V.fix_quotes(V.wrap(d, title, ft, 960))
    ty = VY - 70 - 73 * (len(tl) - 1) - 52
    w = d.textlength(sub, font=fs); d.text((540 - w / 2, ty - 64), sub, font=fs, fill=V.YE)
    for i, ln in enumerate(tl):
        V.draw_rich_center(d, 540, ty + i * 73, ln, ft)
    f2 = V.F("Medium", 22); w = d.textlength(SRC, font=f2)
    d.text((1080 - 30 - w, VY + VH + 14), SRC, font=f2, fill=V.MU)
    V.logo(im, 0, 1350 - 78, 40, center=True)
    return im


def sub_layer(jensen, text, p):
    im = Image.new("RGBA", (1080, VH), (0, 0, 0, 0))
    V.subtitle(im, f"'{text}'" if jensen else text, VH - 40, size=50)  # 젠슨 황 말은 노랑
    full = Image.new("RGBA", (1080, 1350), (0, 0, 0, 0)); full.alpha_composite(im, (0, VY)); full.save(p)


def thumb(out, st):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{st:.2f}", "-i", str(out), "-frames:v", "1", "-q:v", "2",
                    str(out.with_suffix(".jpg"))], check=True)


T = M / "tmp"; T.mkdir(exist_ok=True)
for n, a, b, sub, title, subs, key in CL:
    bp = T / f"bg_{n}.png"; bg(sub, title).save(bp)
    pngs = []
    for k, (t, j, txt) in enumerate(subs):
        p = T / f"sub_{n}_{k}.png"; sub_layer(j, txt, p); pngs.append(p)
    ins = ["-loop", "1", "-i", str(bp), "-i", str(SRCV)]
    for p in pngs:
        ins += ["-loop", "1", "-i", str(p)]
    fc = f"[1:v]trim={a}:{b},setpts=PTS-STARTPTS,{CROP},scale=1080:{VH}[v];[0:v][v]overlay=0:{VY}:shortest=1[s0];"
    last = "s0"
    for k, (t, _, _) in enumerate(subs):
        s0 = t - a; s1 = (subs[k + 1][0] - a) if k + 1 < len(subs) else (b - a + 1)
        fc += f"[{last}][{2 + k}:v]overlay=0:0:enable='between(t,{s0:.2f},{s1:.2f})'[s{k + 1}];"; last = f"s{k + 1}"
    fc += f"[{last}]fps=30,format=yuv420p[o];[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000[au]"
    out = O / f"{n}.mp4"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex", fc, "-map", "[o]", "-map", "[au]",
                    "-t", f"{b - a:.2f}", *ENC, str(out)], check=True)
    thumb(out, subs[key][0] - a + 3.5)
    print(out)

# 표지: 젠슨 황 발언 장면 세로 크롭 + 문구
ov = Image.new("RGBA", (1080, 1350), (0, 0, 0, 0))
g = np.zeros((1350, 1080, 4), np.uint8)
for y in range(650, 1350):
    g[y, :, 3] = int(min(1, (y - 650) / 450) * 235)
ov = Image.alpha_composite(ov, Image.fromarray(g)); d = ImageDraw.Draw(ov)
f1, f2 = V.F("Medium", 54), V.F("Black", 90)
d.text((540, 1060), "세계 절반을 중국에 내주면", font=f1, fill=(255, 255, 255), anchor="mm")
parts = [("다시는 ", (255, 255, 255)), ("못 찾아와요", V.YE)]
w = sum(d.textlength(t, font=f2) for t, _ in parts); x = 540 - w / 2
for t, c in parts:
    d.text((x, 1160), t, font=f2, fill=c, anchor="lm"); x += d.textlength(t, font=f2)
logo = Image.open("brand/logo_typo_A.png"); lw = 330; logo = logo.resize((lw, int(logo.height * lw / logo.width)))
ov.alpha_composite(logo, (540 - lw // 2, 1262 - logo.height // 2))
ov.save(T / "cover_ov.png")

# CTA 글자판
ov = Image.new("RGBA", (1080, 1350), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
fb, fm, fp = V.F("Black", 64), V.F("Medium", 34), V.F("Medium", 32)
d.text((540, 560), "팔아서 묶어 둘까", font=fb, fill=(255, 255, 255), anchor="mm")
parts = [("막아서 늦출까", V.YE), ("?", (255, 255, 255))]
w = sum(d.textlength(t, font=fb) for t, _ in parts); x = 540 - w / 2
for t, c in parts:
    d.text((x, 650), t, font=fb, fill=c, anchor="lm"); x += d.textlength(t, font=fb)
d.text((540, 742), "반도체 주식 있는 친구에게 보내주세요", font=fm, fill=(225, 225, 225), anchor="mm")
pt = "+ 팔로우  @today.worthy"; pw = d.textlength(pt, font=fp) + 96
d.rounded_rectangle((540 - pw / 2, 800, 540 + pw / 2, 884), radius=42, outline=(255, 255, 255), width=3)
d.text((540, 842), pt, font=fp, fill=(255, 255, 255), anchor="mm")
ov.alpha_composite(logo, (540 - lw // 2, 1262 - logo.height // 2))
ov.save(T / "cta_ov.png")


def run(a0, a1, vf, ovp, out, st=2.5):
    fc = (f"[0:v]trim={a0}:{a1},setpts=PTS-STARTPTS,{vf}[b];[b][1:v]overlay=0:0:shortest=1,fps=30,format=yuv420p[o];"
          f"[0:a]atrim={a0}:{a1},asetpts=PTS-STARTPTS,aresample=48000[au]")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(SRCV), "-loop", "1", "-i", str(ovp), "-filter_complex", fc,
                    "-map", "[o]", "-map", "[au]", "-t", f"{a1 - a0:.2f}", *ENC, str(out)], check=True)
    thumb(out, st)


run(25.7, 36.2, "crop=630:788:690:0,scale=1080:1350:flags=lanczos", T / "cover_ov.png", O / "01.mp4", 1.0)
run(8.5, 15.5, "crop=630:788:690:0,scale=1080:1350,gblur=sigma=28,eq=brightness=-0.22", T / "cta_ov.png", O / "04.mp4")
print("ok")
