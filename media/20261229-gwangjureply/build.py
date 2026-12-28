"""영상 장(6번 흰 배경 single + 말자막)과 맥락 장. 사용(저장소 맨 위): python3 media/20261229-gwangjureply/build.py <원본 영상 폴더>"""
import json, subprocess, sys
from pathlib import Path
sys.path.insert(0, "scripts")
import video_cap_card as v
from PIL import Image, ImageDraw
D = Path(__file__).resolve().parent; C = D / "cand"; SRC = Path(sys.argv[1]); only = sys.argv[2:]
BW, BH = 1000, 640
# segs: (시작, 끝, x, y, 가로) 원본 1920x1080 좌표, 비율 1000:640 / subs: (시작, 끝, 글) 원본 시각
P = {
 "02": dict(f="sg.mp4", src="영상: 서강대학교 방송국 SGBS", sub="12월 22일, 서강대 학생총회",
   title="대구 출신 서강대생이\n'전라도'에 건넨 한마디", segs=[(30.3, 40.2, 580, 170, 844), (40.2, 54.2, 400, 200, 1060), (54.2, 56.2, 580, 170, 844)],
   subs=[(30.5, 32.1, "전라도 친구들"), (32.1, 33.8, "나 '대구 사람'인데"), (33.8, 37.5, "나 '너네가 좋다'"),
         (42.0, 44.5, "그리고 한국 여자들"), (45.6, 49.5, "우리 '너네가 진짜 좋다'"), (51.5, 53.5, "제발 커뮤니티에서 그만 싸우고"), (53.5, 56.2, "다시 '사이좋게' 지냅시다")]),
 "03": dict(f="cu.mp4", src="영상: 조선대학교 교육방송국 CUEB", sub="그로부터 엿새 뒤, 광주 조선대",
   title="그 인사에 '답장'하겠다며\n마이크를 잡은 학생", segs=[(28.1, 48.4, 590, 190, 844)],
   subs=[(28.2, 29.9, "전라도 사람으로서"), (29.9, 32.7, "이 자리를 빌려"), (32.8, 35.5, "꼭 '답변'을 하고 싶습니다"),
         (37.3, 39.2, "경상도 친구들아"), (39.3, 41.3, "나 '전라도 사람'인데"), (41.3, 46.0, "나도 '너희가 너무 좋다'")]),
 "04": dict(f="jb.mp4", src="영상: 전북대학교 방송국 UBS", sub="같은 날, 전주 전북대",
   title="전주에서는 아예\n'사투리'로 답장했다", segs=[(15.9, 34.6, 500, 250, 906)],
   subs=[(16.0, 19.9, "경상도 친구들한테\n친하게 지내자고 '샤라웃' 받았는디"), (19.9, 22.0, "이거 한마디 해야죠"), (23.3, 25.4, "경상도 아그들아"),
         (26.0, 29.6, "우덜도 너들 '징하게 좋다'"), (30.0, 32.3, "긍게 앞으로는 인자 싸우지 말고"), (32.3, 34.6, "'친하게' 지내게")]),
}
FPS = 30
def frame(f, t, x, y, w):
    o = C / "_f.png"; h = round(w * .64)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(SRC / f), "-frames:v", "1", "-vf", f"crop={w}:{h}:{x}:{y}", str(o)], check=True)
    return o
for n, p in P.items():
    if only and n not in only: continue
    t0, _, x, y, w = p["segs"][0]
    spec = dict(theme="light", cap=str(frame(p["f"], t0 + 1, x, y, w)), fit="cover", box_h=BH, src=p["src"], sub=p["sub"], title=p["title"])
    base = v.single(spec)
    by = round(675 - (58 + BH + 38 + 42 + 86 + 62) / 2)  # single()의 묶음 위치 계산과 같음
    lg = round(64 * 73 / 54); gh = round(64 * 52 / 54); by = round(675 - (58 + BH + 38 + 42 + lg + gh) / 2)
    m = Image.new("L", (1080, 1350), 255); ImageDraw.Draw(m).rounded_rectangle((41, by + 1, 1038, by + BH - 2), 18, fill=0)
    top = base.convert("RGBA"); top.putalpha(m); top.save(C / f"{n}_top.png")
    total = sum(b - a for a, b, *_ in p["segs"]); inp = []; fc = []
    for i, (a, b, x, y, w) in enumerate(p["segs"]):
        inp += ["-ss", str(a), "-t", f"{b-a:.3f}", "-i", str(SRC / p["f"])]
        fc.append(f"[{i}:v]crop={w}:{round(w*.64)//2*2}:{x}:{y},scale={BW}:{BH}:flags=lanczos,fps={FPS},setsar=1[v{i}];[{i}:a]aresample=44100[a{i}]")
    k = len(p["segs"]); fc.append("".join(f"[v{i}][a{i}]" for i in range(k)) + f"concat=n={k}:v=1:a=1[vv][aa]")
    fc.append(f"color=white:s=1080x1350:r={FPS}:d={total:.3f}[bg];[bg][vv]overlay=40:{by}[c0]"); cur = "c0"; j = k
    for i, (a, b, s) in enumerate(p["subs"]):
        blank = v.shade(Image.new("RGB", (BW, BH), (0, 0, 0)), alpha=0)
        def mk(col):
            z = Image.new("RGB", (BW, BH), col); v.subtitle(z, s, BH - 40, size=54); return z
        import numpy as np
        A, B = np.asarray(mk((0, 0, 0))).astype(int), np.asarray(mk((255, 255, 255))).astype(int)
        al = 255 - (B - A).max(2).clip(0, 255); rgb = (A * 255 // np.maximum(al, 1)[..., None]).clip(0, 255)
        Image.fromarray(np.dstack([rgb, al]).astype("uint8"), "RGBA").save(C / f"{n}_s{i}.png")
        inp += ["-i", str(C / f"{n}_s{i}.png")]; off = p["segs"][0][0]
        fc.append(f"[{cur}][{j}:v]overlay=40:{by}:enable='between(t,{a-off:.2f},{b-off-0.02:.2f})'[c{i+1}]"); cur = f"c{i+1}"; j += 1
    inp += ["-i", str(C / f"{n}_top.png")]; fc.append(f"[{cur}][{j}:v]overlay=0:0,format=yuv420p[o]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[o]", "-map", "[aa]", "-t", f"{total:.3f}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(D / f"{n}.mp4")], check=True)
    print(n, total)
if not only or "05" in only:
    s = dict(theme="light", cap=str(frame("sg.mp4", 47.5, 150, 175, 1350)), fit="cover", box_h=BH, src="사진: 서강대학교 방송국 SGBS 중계 화면",
        sub="'대법원장 탄핵소추'를 논의하러 모인 자리였다".replace("'", ""), title="정치 얘기하러 모였다가\n'지역감정'부터 끊었다")
    v.single(s).save(D / "05.jpg", quality=93)
