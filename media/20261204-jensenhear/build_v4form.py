"""4번 양식 영상 장(2026.12.04 사용자 "4번 양식으로 바꿔"). 기준 = gpsign 03장:
검은 바탕 + 위 노란 작은 줄·흰 굵은 제목(가운데) + 가로 꽉 찬 영상(1080x608, y=470) + 영상 안 실시간 말자막 + 오른쪽 아래 출처 + 하단 로고."""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, "scripts"); sys.path.insert(0, "media/20261204-jensenhear")
import video_cap_card as V
import importlib.util
spec = importlib.util.spec_from_file_location("bs", "media/20261204-jensenhear/build_video_subs.py")
src = open("media/20261204-jensenhear/build_video_subs.py").read()
ns = {}; exec(src[src.index("CL = ["):src.index("mask = Image.new")], ns)
CL = ns["CL"]
M = Path("media/20261204-jensenhear"); O = M / "v4f"; O.mkdir(exist_ok=True)
VY, VH = 470, 608
SRC = "영상: 미 상원 은행위원회 공식 중계(12.3)"
HEAD = {"02": ("12.3 미 상원 은행위원회 청문회", "오른손 들고 선서, '굴욕의 시작'"),
        "03": ("칩 밀반입 질문에", "\"우리 칩 밀수된다\" '스스로 자백'"),
        "04": ("엘리자베스 워런 의원", "\"국민을 속였다\" '맹폭'"),
        "05": ("크리스 밴 홀런 의원", "'성관계 언제 끝났냐' 대놓고 질문"),
        "06": ("케빈 크레이머 의원", "\"미친 듯 사랑했다 쳐줄게\" '비꼬기'"),
        "07": ("존 케네디 의원", "\"엘비스 살아있다 믿냐\" '대놓고 조롱'"),
        "08": ("캐서린 코르테즈 마스토 의원", "\"신고했냐\" 묻자 '변호사가 하래서'"),
        "09": ("청문회 마지막 발언", "결국 고개 숙여 '더 조심했어야'")}

def bg(n):
    im = Image.new("RGB", (1080, 1350), (13, 13, 14)); d = ImageDraw.Draw(im)
    sub, title = HEAD[n]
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
    t = f"'{text}'" if jensen else text  # 젠슨 황 말은 노랑
    V.subtitle(im, t.replace("'…", "…").replace("''", "'"), VH - 40, size=50)
    full = Image.new("RGBA", (1080, 1350), (0, 0, 0, 0)); full.alpha_composite(im, (0, VY)); full.save(p)

for n, v, a, b, subs, key in CL:
    srcv = M / f"video/{v}.mp4"
    b0 = bg(n); bp = O / f"bg_{n}.png"; b0.save(bp)
    pngs = []
    for k, (t, j, txt) in enumerate(subs):
        p = O / f"sub_{n}_{k}.png"; sub_layer(j, txt.replace("'", "’"), p); pngs.append(p)
    ins = ["-loop", "1", "-i", str(bp), "-i", str(srcv)]
    for p in pngs: ins += ["-loop", "1", "-i", str(p)]
    fc = f"[1:v]trim={a}:{b},setpts=PTS-STARTPTS,scale=1080:{VH}[v];[0:v][v]overlay=0:{VY}:shortest=1[s0];"
    last = "s0"
    for k, (t, _, _) in enumerate(subs):
        s0 = t - a; s1 = (subs[k + 1][0] - a) if k + 1 < len(subs) else (b - a + 1)
        fc += f"[{last}][{2 + k}:v]overlay=0:0:enable='between(t,{s0:.2f},{s1:.2f})'[s{k + 1}];"; last = f"s{k + 1}"
    fc += f"[{last}]fps=30,format=yuv420p[o];[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000[au]"
    out = O / f"{n}.mp4"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex", fc, "-map", "[o]", "-map", "[au]", "-t", f"{b - a:.2f}",
                    "-c:v", "libx264", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
                    "-use_editlist", "0", "-movflags", "+faststart", str(out)], check=True)
    st = (subs[key][0] - a) + 1.0
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{st:.2f}", "-i", str(out), "-frames:v", "1", "-q:v", "2", str(O / f"{n}.jpg")], check=True)
    print(out)
