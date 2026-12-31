"""계명대 총회(6번 흰 배경). 영상 장·사진 장. 사용(저장소 맨 위): python3 media/20261231-kmuquorum/build.py <원본 영상 폴더> [장번호...]
20261229-knuquotes/build.py의 영상 장 방식 그대로, 장마다 상자 높이(BH)만 다르게."""
import subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, "scripts")
import video_cap_card as v
D = Path(__file__).resolve().parent; C = D / "cand"; SRC = Path(sys.argv[1]); only = sys.argv[2:]
BW, FPS = 1000, 30
K = "영상: 계명대 교육방송국 KMBS 생중계"
P = {
 "03": dict(f="kmuquorum-j_y1.mp4", bh=640, src=K+"(2026.12.29)", sub="후속 행동 맡기는 2호 안건, 정족수 111명 모자라자",
   title="자리 비운 학생 안 기다리고\n그대로 '폐회' 선언해 버렸다", segs=[(0, 8.3, 366, 129, 616)],
   subs=[(0, 2.95, "오늘 학생총회의 안건은\n'제1호 안건만'"), (2.95, 6.5, "가결되었음을\n공식적으로 말씀드립니다"), (6.75, 8.3, "네, '폐회' 순서입니다")]),
 "05": dict(f="kmuquorum_y2.mp4", bh=640, pre="delogo=x=30:y=576:w=400:h=76:enable='lt(t,4.2)',", src="영상: TBC(학생 제공, 2026.12.30)", sub="폐회 선언 1시간여 만에 번복하고, 자정 넘어 사과",
   title="욕먹던 자리에 다시 서서\n'안 떠나겠다'고 약속했다", segs=[(0, 3.15, 6, 548, 1068), (6.25, 17.75, 6, 548, 1068), (17.9, 20.3, 6, 548, 1068), (27.0, 31.4, 6, 548, 1068)],
   subs=[(0, 1.8, "(학생들) '괜찮다!' 괜찮다!"), (1.9, 3.1, "(학생들) '실수할 수 있지!'"), (6.3, 9.85, "정족수 집계 확인에\n'문제가 있었습니다'"), (9.95, 15.6, "운영에 문제가 있었음을\n제가 '공식적으로 인정'하고"),
         (15.9, 17.7, "'죄송하다'는 말씀을 드립니다"), (17.95, 20.25, "폐회 선언을 '무효화'하고"), (27.1, 31.35, "저는 이 자리에서\n'절대 떠나지 않겠습니다'")]),
 "07": dict(af="volume=7dB,", f="kmuquorum-c_y1.mp4", bh=640, src=K+"(2026.12.31)", sub="새벽 1시 반, 아직 800명 넘게 모자란 상황",
   title="'노래'까지 불러 가며\n두 번째 밤을 버텼다", segs=[(0, 11.0, 300, 108, 650)],
   subs=[(0, 4.0, "아직 안 온 학우분들은"), (4.0, 8.2, "빨리 와서 '집 좀 갈 수 있게'\n해줬으면 좋겠습니다"), (9.2, 10.95, "'예술이야' 부르겠습니다")]),
 "08": dict(f="kmuquorum-b_y1.mp4", bh=562, src=K+"(2026.12.31)", sub="그리고 새벽 5시 33분",
   title="마침내 '2,054명'이 모였고\n2호 안건도 97.9%로 가결", segs=[(0, 20.3, 0, 0, 1280)], subs=[]),
}
def rel(p, t):
    o = 0
    for a, b, *_ in p["segs"]:
        if t <= b + .01: return o + max(0, t - a)
        o += b - a
    return o
for n, p in P.items():
    if only and n not in only: continue
    BH = p["bh"]; R = BH / BW; t0, _, x, y, w = p["segs"][0]
    fr = C / f"_f_{n}.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t0 + 1), "-i", str(SRC / p["f"]), "-frames:v", "1", "-vf", f"crop={w}:{round(w*R)//2*2}:{x}:{y}", str(fr)], check=True)
    base = v.single(dict(theme="light", cap=str(fr), fit="cover", box_w=BW, box_h=BH, src=p["src"], sub=p["sub"], title=p["title"]))
    lg = round(64 * 73 / 54); gh = round(64 * 52 / 54); by = round(675 - (58 + BH + 38 + 42 + lg + gh) / 2)
    m = Image.new("L", (1080, 1350), 255); ImageDraw.Draw(m).rounded_rectangle((41, by + 1, 1038, by + BH - 2), 18, fill=0)
    top = base.convert("RGBA"); top.putalpha(m); top.save(C / f"{n}_top.png"); base.convert("RGB").save(C / f"{n}_base.jpg")
    total = sum(b - a for a, b, *_ in p["segs"]); inp = []; fc = []
    for i, (a, b, x, y, w) in enumerate(p["segs"]):
        inp += ["-ss", str(a), "-t", f"{b-a:.3f}", "-i", str(SRC / p["f"])]
        fc.append(f"[{i}:v]{p.get('pre','') if i < 2 else ''}crop={w}:{round(w*R)//2*2}:{x}:{y},scale={BW}:{BH}:flags=lanczos,fps={FPS}:start_time=0,setsar=1[v{i}];[{i}:a]aresample=44100,{p.get('af','')}afade=t=in:d=0.04,afade=t=out:st={b-a-0.06:.3f}:d=0.06[a{i}]")
    k = len(p["segs"]); fc.append("".join(f"[v{i}][a{i}]" for i in range(k)) + f"concat=n={k}:v=1:a=1[vv][aa]")
    fc.append(f"color=white:s=1080x1350:r={FPS}:d={total:.3f}[bg];[bg][vv]overlay=40:{by}[c0]"); cur = "c0"; j = k
    for i, (a, b, s) in enumerate(p["subs"]):
        def mk(col):
            z = Image.new("RGB", (BW, BH), col); v.subtitle(z, s, BH - 40, size=54); return z
        A, B = np.asarray(mk((0, 0, 0))).astype(int), np.asarray(mk((255, 255, 255))).astype(int)
        al = 255 - (B - A).max(2).clip(0, 255); rgb = (A * 255 // np.maximum(al, 1)[..., None]).clip(0, 255)
        Image.fromarray(np.dstack([rgb, al]).astype("uint8"), "RGBA").save(C / f"{n}_s{i}.png")
        inp += ["-i", str(C / f"{n}_s{i}.png")]
        fc.append(f"[{cur}][{j}:v]overlay=40:{by}:enable='between(t,{rel(p,a):.2f},{rel(p,b)-0.02:.2f})'[c{i+1}]"); cur = f"c{i+1}"; j += 1
    inp += ["-i", str(C / f"{n}_top.png")]; fc.append(f"[{cur}][{j}:v]overlay=0:0,format=yuv420p[o]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[o]", "-map", "[aa]", "-t", f"{total:.3f}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(D / f"{n}.mp4")], check=True)
    print(n, round(total, 2))
