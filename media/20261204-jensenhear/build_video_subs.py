"""젠슨 황 상원 청문회 영상 장 v2(2026.12.04 사용자 지시 "아래 글자는 자막이었으면"):
6번 검은판 상자에 공식 영상 구간 + 상자 아래 굵은 글씨를 실제 말 시점(transcribe words.json)에 맞춰 바뀌는 자막으로."""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, "scripts")
import video_cap_card as V

M = Path("media/20261204-jensenhear")
SRC = "미 상원 은행위원회 공식 영상(12.3)"
TOP, BW, BH, BX = 300, 860, 484, 110
# (장, 영상, 시작, 끝, [(자막 시작초(원본 기준), 자막)], 정지화면에 쓸 자막 번호)
CL = [  # 2026.12.04 사용자: 화자 표시 빼고 번역을 자극적으로(뜻은 원문 그대로). 젠슨 황 말은 노랑.
 ("02", "v1", 25.6, 40.2, [(25.6, 0, "오른손 드세요."),
                           (28.5, 0, "오직 진실만 말하겠다고 맹세합니까?")], 1),
 ("03", "v2", 12.0, 29.8, [(12.0, 0, "칩 밀반입, 실제로 벌어지고 있다고 봅니까?"),
                           (22.2, 1, "네… 유감이지만 우리 칩이 밀수되고 있습니다.")], 1),
 ("04", "v3", 24.0, 62.0, [(24.0, 0, "자기 회사 1면 기사도 안 읽는 CEO, 세상에 당신 하나뿐이죠?"),
                           (33.4, 0, "칩 빼돌린 증거가 '전혀 없다'고 큰소리쳤죠?"),
                           (44.0, 0, "엔비디아 칩이 중국으로 샌다는 건 이미 1면 뉴스였어요."),
                           (51.1, 0, "칩이 중국으로 새는데 당신만 몰랐다? 말이 안 되죠."),
                           (58.5, 0, "당신은 국민과 투자자를 속였습니다.")], 4),
 ("05", "v4", 23.3, 45.4, [(23.3, 0, "앨리스 황과 성관계, 언제 시작해서 언제 끝났죠?"),
                           (32.8, 1, "2024년 말쯤… 끝난 건 2025년 말, 아니 2026년 초…")], 0),
 ("06", "v5", 25.9, 34.2, [(25.9, 0, "좋아요, 두 분이 미친 듯이 사랑했다고 쳐 드리죠."),
                           (31.6, 1, "…사랑하는 사이는 아니었습니다.")], 0),
 ("07", "v6", 21.9, 42.3, [(21.9, 0, "그렇게까지 순진하다고 믿으라고요?"),
                           (27.0, 0, "실례지만, 엘비스도 아직 살아 있다고 믿어요?"),
                           (33.3, 1, "25년 전 게임 칩 팔던 시절 습관이 그대로라…"),
                           (39.2, 0, "밤에 가면 태양에도 착륙할 수 있다고 생각하세요?")], 1),
 ("08", "v7", 31.3, 50.3, [(31.3, 0, "앨리스 황과의 관계, 정부에 신고는 했어요?"),
                           (36.4, 1, "서류에 앨리스를 적을 필요는 없다고 알았습니다."),
                           (46.3, 1, "변호사들이 그렇게 하라고 했습니다.")], 0),
 ("09", "v8", 30.0, 41.0, [(30.0, 1, "더 조심했어야 했습니다."),
                           (34.6, 1, "지금의 엔비디아는… 내가 세운 회사가 아닙니다.")], 1),
]
# 장 제목(영상 위, 가운데)
T = {"02": "오른손 들고 선서, 굴욕의 시작", "03": "\"우리 칩 밀수된다\" 스스로 자백",
     "04": "워런 \"국민을 속였다\" 맹폭", "05": "\"성관계 언제 끝났냐\" 대놓고 질문",
     "06": "\"미친 듯 사랑했다 쳐줄게\" 비꼬기", "07": "\"엘비스 살아있다 믿냐\" 대놓고 조롱",
     "08": "\"신고했냐\" 묻자 \"변호사가 하래서\"", "09": "결국 고개 숙여 \"더 조심했어야\""}
mask = Image.new("L", (BW, BH), 0)
ImageDraw.Draw(mask).rounded_rectangle((0, 0, BW - 1, BH - 1), 26, fill=255)
mask.save(M / "cand/vmask.png")
FS = V.F("ExtraBold", 50); FT = V.F("Black", 64)

def wrap(d, text, font, w):
    lines, cur = [], ""
    for x in text.split(" "):
        t = (cur + " " + x).strip()
        if d.textlength(t, font=font) > w and cur: lines.append(cur); cur = x
        else: cur = t
    return lines + [cur]

def sub_png(jensen, text, path):
    """실시간 자막: 상자 아래 가운데, 의원 흰색 / 젠슨 황 노랑."""
    im = Image.new("RGBA", (1080, 1350), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    col = V.YE if jensen else (255, 255, 255)
    for i, ln in enumerate(wrap(d, text, FS, BW)):
        d.text((540, TOP + BH + 110 + i * 70), ln, font=FS, fill=col, anchor="mm")
    im.save(path)

def title_on(img, text):
    d = ImageDraw.Draw(img)
    lines = wrap(d, text, FT, 960)
    for i, ln in enumerate(lines):
        d.text((540, TOP - 70 - (len(lines) - 1 - i) * 82), ln, font=FT, fill=(255, 255, 255), anchor="mm")
    return img

for n, v, a, b, subs, key in CL:
    src = M / f"video/{v}.mp4"
    fr = M / f"cand/vf_{n}.jpg"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(a + 0.5), "-i", str(src), "-frames:v", "1", "-vf", f"scale={BW}:{BH}", str(fr)], check=True)
    bg = V.single({"kind": "single", "theme": "dark", "cap": str(fr), "pad": 0, "src": SRC, "title": "", "fit": "cover", "box_h": BH, "top": TOP})
    bg = title_on(bg.convert("RGB"), T[n])
    bgp = M / f"cand/vbg_{n}.png"; bg.save(bgp)
    pngs = []
    for k, (t, who, txt) in enumerate(subs):
        p = M / f"cand/vsub_{n}_{k}.png"; sub_png(who, txt, p); pngs.append(p)
    # 정지 화면(모아보기·대체용) = 배경 + 대표 자막
    st = bg.convert("RGBA"); st.alpha_composite(Image.open(pngs[key])); st.convert("RGB").save(M / f"{n}.jpg", quality=92)
    ins = ["-loop", "1", "-i", str(bgp), "-i", str(src), "-loop", "1", "-i", str(M / "cand/vmask.png")]
    for p in pngs:
        ins += ["-loop", "1", "-i", str(p)]
    fc = (f"[1:v]trim={a}:{b},setpts=PTS-STARTPTS,scale={BW}:{BH},format=yuva420p[v];[2:v]format=gray[m];"
          f"[v][m]alphamerge[vm];[0:v][vm]overlay={BX}:{TOP}:shortest=1[s0];")
    last = "s0"
    for k, (t, _, _) in enumerate(subs):
        s0 = t - a; s1 = (subs[k + 1][0] - a) if k + 1 < len(subs) else (b - a + 1)
        fc += f"[{last}][{3 + k}:v]overlay=0:0:enable='between(t,{s0:.2f},{s1:.2f})'[s{k + 1}];"
        last = f"s{k + 1}"
    fc += f"[{last}]fps=30,format=yuv420p[o];[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000[au]"
    out = M / f"{n}.mp4"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex", fc, "-map", "[o]", "-map", "[au]", "-t", f"{b - a:.2f}",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
                    "-use_editlist", "0", "-movflags", "+faststart", str(out)], check=True)
    print(out, f"{b - a:.1f}s", len(subs), "자막")
