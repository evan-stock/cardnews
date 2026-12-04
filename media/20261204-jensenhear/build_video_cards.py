"""젠슨 황 상원 청문회: 6번 검은판 카드 안 캡처 상자에 공식 영상 발언 구간을 넣은 영상 장(1080x1350 mp4).
발언 구간은 transcribe(words.json) 결과로 잘랐다. 영상 출처: 미 상원 은행위원회 공식 중계(12.3)."""
import json, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, "scripts")
import video_cap_card as V

M = Path("media/20261204-jensenhear")
SRC = "미 상원 은행위원회 공식 영상(12.3)"
CL = [  # (장, 영상, 시작, 끝, 제목)
 ("02", "v1", 25.6, 40.2, "\"진실만을 말할 것을 맹세합니까\"\n손 들고 시작한 '3시간'"),
 ("03", "v2", 12.0, 29.8, "그동안 '증거 없다'던 칩 밀반입\n\"'유감스럽게도' 그렇다고 믿는다\""),
 ("04", "v3", 24.0, 62.0, "워런 \"자기 회사 1면 기사도 안 읽는\n'세상 유일한 CEO'인가\"\n\"당신은 대중과 투자자에게 '거짓말했다'\""),
 ("05", "v4", 23.3, 45.4, "밴 홀런 \"성관계는 언제부터 언제까지?\"\n황 \"2024년 말… '2026년 초쯤'\""),
 ("06", "v5", 25.9, 34.2, "크레이머 \"둘이 '미친 듯 사랑'했다 치고…\"\n황, 말 끊고 \"'사랑한 사이 아니었다'\""),
 ("07", "v6", 21.9, 42.3, "케네디 \"엘비스가 아직 살아 있다고 믿나?\n밤에 가면 '태양에 착륙'할 수 있다고 보나?\""),
 ("08", "v7", 31.3, 50.3, "정부에 관계 신고했냐 묻자\n\"변호사가 '안 해도 된다고' 했다\""),
 ("09", "v8", 30.0, 41.0, "황 \"지금의 엔비디아는\n'내가 세운 회사가 아니다'\""),
]
BW, BH, BX = 860, 484, 110
mask = Image.new("L", (BW, BH), 0)
ImageDraw.Draw(mask).rounded_rectangle((0, 0, BW - 1, BH - 1), 26, fill=255)
mask.save(M / "cand/vmask.png")
d = ImageDraw.Draw(Image.new("RGB", (10, 10)))
for n, v, a, b, title in CL:
    src = M / f"video/{v}.mp4"
    fr = M / f"cand/vf_{n}.jpg"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(a + 0.5), "-i", str(src), "-frames:v", "1", "-vf", f"scale={BW}:{BH}", str(fr)], check=True)
    s = {"kind": "single", "theme": "dark", "cap": str(fr), "pad": 0, "src": SRC, "title": title, "fit": "cover", "box_h": BH}
    card = V.single(s)
    bg = M / f"cand/vbg_{n}.png"; card.save(bg)
    tl = V.fix_quotes(V.wrap(d, title, V.F("Black", 54), 900))
    group = BH + 38 + (80 - 38) + 73 * (len(tl) - 1) + 52
    y = round(675 - group / 2)
    out = M / f"{n}.mp4"
    fc = (f"[1:v]trim={a}:{b},setpts=PTS-STARTPTS,scale={BW}:{BH},format=yuva420p[v];[2:v]format=gray[m];"
          f"[v][m]alphamerge[vm];[0:v][vm]overlay={BX}:{y}:shortest=1,fps=30,format=yuv420p[o];"
          f"[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000[au]")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", str(bg), "-i", str(src), "-loop", "1", "-i", str(M / "cand/vmask.png"),
                    "-filter_complex", fc, "-map", "[o]", "-map", "[au]", "-t", f"{b - a:.2f}",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
                    "-use_editlist", "0", "-movflags", "+faststart", str(out)], check=True)
    Image.open(bg).convert("RGB").save(M / f"{n}.jpg", quality=92)  # 정지 화면(모아보기·대체용)
    print(out, f"{b - a:.1f}s", "box y", y)
