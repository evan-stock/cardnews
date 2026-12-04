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
CL = [
 ("02", "v1", 25.6, 40.2, [(25.6, "스콧 위원장", "오른손을 들어 주십시오."),
                           (28.5, "스콧 위원장", "이 위원회에서 할 증언이 진실이며, 오직 진실임을 맹세합니까?")], 1),
 ("03", "v2", 12.0, 29.8, [(12.0, "의원", "메가스피드든 누구든, 칩 밀반입이 일어나고 있다고 믿습니까?"),
                           (22.2, "젠슨 황", "유감스럽게도 우리 칩이 든 컴퓨터가 밀수되고 있다고 믿습니다.")], 1),
 ("04", "v3", 24.0, 62.0, [(24.0, "워런", "자기 회사 1면 기사도 안 읽는 CEO는 세상에 당신 하나뿐입니까?"),
                           (33.4, "워런", "칩을 빼돌린 증거는 전혀 없다고 그렇게 단언했을 때,"),
                           (44.0, "워런", "엔비디아 첨단 칩이 중국으로 흘러간다는 건 이미 1면 뉴스였습니다."),
                           (51.1, "워런", "칩이 중국으로 밀반입되고 있었고, 당신이 몰랐을 리 없습니다."),
                           (58.5, "워런", "당신은 대중과 투자자에게 거짓말했습니다.")], 4),
 ("05", "v4", 23.3, 45.4, [(23.3, "밴 홀런", "앨리스 황과의 성관계는 언제 시작해 언제 끝났습니까?"),
                           (32.8, "젠슨 황", "2024년 하반기, 2024년 말… 2025년 말, 아니 2026년 초쯤입니다.")], 1),
 ("06", "v5", 25.9, 34.2, [(25.9, "크레이머", "일단 두 분이 미친 듯이 사랑했다고 쳐 드리죠."),
                           (31.6, "젠슨 황", "우리는 사랑하는 사이가 아니었습니다.")], 1),
 ("07", "v6", 21.9, 42.3, [(21.9, "케네디", "그렇게까지 순진하다고 믿어 달라는 겁니까?"),
                           (27.0, "케네디", "무례하려는 건 아니지만, 엘비스가 아직 살아 있다고 믿습니까?"),
                           (33.3, "젠슨 황", "25년 전 중국에 다닐 땐 게임 칩 회사였고, 그때 습관이 바뀌지 않았습니다."),
                           (39.2, "케네디", "밤에 가면 태양에 착륙할 수 있다고 생각합니까?")], 1),
 ("08", "v7", 31.3, 50.3, [(31.3, "코르테즈 마스토", "앨리스 황과의 관계를 연방 정부에 신고했습니까?"),
                           (36.4, "젠슨 황", "양식에 앨리스를 적을 필요가 없다고 이해했습니다."),
                           (46.3, "젠슨 황", "변호사들과 상의했고, 그렇게 조언받았습니다.")], 2),
 ("09", "v8", 30.0, 41.0, [(30.0, "젠슨 황", "더 조심했어야 했습니다."),
                           (34.6, "젠슨 황", "지금의 엔비디아는 내가 세운 회사가 아닙니다.")], 1),
]
mask = Image.new("L", (BW, BH), 0)
ImageDraw.Draw(mask).rounded_rectangle((0, 0, BW - 1, BH - 1), 26, fill=255)
mask.save(M / "cand/vmask.png")
FN = V.F("Black", 54); FB = V.F("ExtraBold", 54)

def sub_png(who, text, path):
    """화자: 대사 자막(참고: 사용자가 준 '케네디: …' 번역 자막 느낌). 왼쪽 정렬, 화자 노랑, 대사 흰색."""
    im = Image.new("RGBA", (1080, 1350), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    head = who + ": "
    hw = d.textlength(head, font=FN)
    words, lines, cur, first = text.split(" "), [], "", True
    for w in words:
        lim = BW - (hw if not lines else 0)
        t = (cur + " " + w).strip()
        if d.textlength(t, font=FB) > lim and cur:
            lines.append(cur); cur = w
        else:
            cur = t
    lines.append(cur)
    y = TOP + BH + 80
    d.text((BX, y), head, font=FN, fill=V.YE)
    d.text((BX + hw, y), lines[0], font=FB, fill=(255, 255, 255))
    for i, ln in enumerate(lines[1:], 1):
        d.text((BX, y + i * 76), ln, font=FB, fill=(255, 255, 255))
    im.save(path)

# 2026.12.04 사용자 정정: 시간 자막 대신 '화자: 도발 대사' 고정 제목
T = {'02': ('스콧 위원장', '오직 진실만 말할 것을 맹세합니까?'), '03': ('젠슨 황', '우리 칩, 밀수되고 있다고 믿습니다'), '04': ('워런', '자기 회사 1면 기사도 안 읽는 CEO는 당신 하나뿐입니까?'), '05': ('밴 홀런', '앨리스 황과의 성관계는 언제 시작해 언제 끝났습니까?'), '06': ('크레이머', '두 분이 미친 듯이 사랑했다고 쳐 드리죠'), '07': ('케네디', '무례하려는 건 아니지만, 엘비스가 아직 살아 있다고 믿습니까?'), '08': ('코르테즈 마스토', '앨리스 황과의 관계, 연방 정부에 신고했습니까?'), '09': ('젠슨 황', '지금의 엔비디아는 내가 세운 회사가 아닙니다')}
for n, v, a, b, subs, key in CL:
    subs, key = [(a,)+T[n]], 0
    src = M / f"video/{v}.mp4"
    fr = M / f"cand/vf_{n}.jpg"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(a + 0.5), "-i", str(src), "-frames:v", "1", "-vf", f"scale={BW}:{BH}", str(fr)], check=True)
    bg = V.single({"kind": "single", "theme": "dark", "cap": str(fr), "pad": 0, "src": SRC, "title": "", "fit": "cover", "box_h": BH, "top": TOP})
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
