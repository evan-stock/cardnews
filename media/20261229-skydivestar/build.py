"""영상 장(6번 흰 배경 single + 자막). 저장소 맨 위에서: python3 media/20261229-skydivestar/build.py [03 04 ...]"""
import subprocess, sys
from pathlib import Path
sys.path[:0] = ["scripts", str(Path(__file__).resolve().parent)]
import numpy as np
import video_cap_card as v
from PIL import Image, ImageDraw
D = Path(__file__).resolve().parent; C = D / "cand"; only = sys.argv[1:]
BW, BH, FPS = 1000, 562, 30
M = "영상: 침착맨 치지직 생방송(2026.12.29)"
# segs: (시작, 끝) 원본 시각 / subs: (시작, 끝, 글) / top: 자막을 위쪽에(아래쪽 침착맨 얼굴을 가리지 않게)
P = {
 "04": dict(f="v1.mp4", gain=12, title="침착맨 자리 비운 사이\n질 것 같자 '혼자 나가버림'", segs=[(1.0, 9.6)],
   subs=[(1.0, 5.7, "기지 다 털리는 중"), (5.9, 7.9, "메뉴 열고 '임무 나가기' 클릭")]),
 "05": dict(f="v1.mp4", gain=12, title="나가자마자 '빌드 공부'\n그 와중에 광고는 '칼스킵'ㅋㅋ", segs=[(12.6, 13.6), (15.2, 24.8)],
   subs=[(12.6, 16.9, "'1대7 전략'부터 검색"), (17.4, 21.8, "유튜브 '광고' 뜨자"), (22.0, 24.6, "바로 '스킵'")]),
 "06": dict(f="v1.mp4", gain=12, title="공략 영상 몇 번 넘겨 보더니\n다 배운 척 '게임 다시 켬'", segs=[(25.0, 34.6), (39.2, 42.4)],
   subs=[(25.0, 34.6, "공략도 '건너뛰며' 시청"), (39.2, 42.4, "바로 '새 게임' 만들기")]),
 "07": dict(f="v2.mp4", gain=18, title="어떻게든 이기려고\n'개사기맵' 다운받음ㅋㅋㅋㅋ", segs=[(3.2, 6.0), (14.0, 15.6), (17.2, 22.6), (23.0, 26.0)],
   subs=[(3.2, 6.0, "맵 목록 뒤지는데 없음"), (14.0, 15.6, "인터넷에서 '맵 검색'"), (17.2, 22.6, "자원 넘치는 '개사기맵' 다운로드"), (23.0, 26.0, "게임 폴더로 직접 옮기고")]),
 "08": dict(f="v2.mp4", gain=18, title="사기맵까지 깔아 놓고\n또 '컴퓨터 7명'이랑 붙음", segs=[(36.0, 38.8), (40.1, 45.0)],
   subs=[(36.0, 38.8, "이번에도 '1대7'"), (40.1, 45.0, "'다시 시작'")]),
}
try:
    from subs04 import S04  # noqa
    P["03"] = S04
except ImportError:
    pass
def rel(p, t):
    o = 0
    for a, b in p["segs"]:
        if t <= b + .01: return o + max(0, t - a)
        o += b - a
    return o
for n, p in P.items():
    if only and n not in only: continue
    src = D / "video" / p["f"]
    base = v.single(dict(theme="light", video=str(src), t=p["segs"][0][0] + .5, box_h=BH, src=M, title=p["title"]))
    ts = 64; lg = round(ts * 73 / 54); gh = round(ts * 52 / 54); by = round(675 - (BH + 38 + 42 + lg + gh) / 2)
    m = Image.new("L", (1080, 1350), 255); ImageDraw.Draw(m).rounded_rectangle((41, by + 1, 1038, by + BH - 2), 18, fill=0)
    top = base.convert("RGBA"); top.putalpha(m); top.save(C / f"{n}_top.png")
    inp, fc, k = [], [], len(p["segs"]); total = sum(b - a for a, b in p["segs"])
    for i, (a, b) in enumerate(p["segs"]):
        inp += ["-ss", str(a), "-t", f"{b-a:.3f}", "-i", str(src)]
        fc.append(f"[{i}:v]scale={BW}:{BH}:force_original_aspect_ratio=increase:flags=lanczos,crop={BW}:{BH},fps={FPS}:start_time=0,setsar=1[v{i}];[{i}:a]aresample=44100,volume={p.get('gain',0)}dB,afade=t=in:d=0.04,afade=t=out:st={b-a-0.06:.3f}:d=0.06[a{i}]")
    fc.append("".join(f"[v{i}][a{i}]" for i in range(k)) + f"concat=n={k}:v=1:a=1[vv][aa]")
    fc.append(f"color=white:s=1080x1350:r={FPS}:d={total:.3f}[bg];[bg][vv]overlay=40:{by}[c0]"); cur = "c0"; j = k
    for i, (a, b, s) in enumerate(p["subs"]):
        def mk(col):
            z = Image.new("RGB", (BW, BH), col); v.subtitle(z, s, (70 + 70 * (s.count("\n") + 1)) if p.get("top") else BH - 36, size=52); return z
        A, B = np.asarray(mk((0, 0, 0))).astype(int), np.asarray(mk((255, 255, 255))).astype(int)
        al = 255 - (B - A).max(2).clip(0, 255); rgb = (A * 255 // np.maximum(al, 1)[..., None]).clip(0, 255)
        Image.fromarray(np.dstack([rgb, al]).astype("uint8"), "RGBA").save(C / f"{n}_s{i}.png")
        inp += ["-i", str(C / f"{n}_s{i}.png")]
        fc.append(f"[{cur}][{j}:v]overlay=40:{by}:enable='between(t,{rel(p,a):.2f},{rel(p,b)-0.02:.2f})'[c{i+1}]"); cur = f"c{i+1}"; j += 1
    inp += ["-i", str(C / f"{n}_top.png")]; fc.append(f"[{cur}][{j}:v]overlay=0:0,format=yuv420p[o]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[o]", "-map", "[aa]", "-t", f"{total:.3f}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(D / f"{n}.mp4")], check=True)
    print(n, round(total, 2))
