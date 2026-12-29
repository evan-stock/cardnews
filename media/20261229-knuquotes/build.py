"""영상 장(6번 흰 배경 single + 말자막). 사용(저장소 맨 위): python3 media/20261229-knuquotes/build.py <원본 영상 폴더>"""
import json, subprocess, sys
from pathlib import Path
sys.path.insert(0, "scripts")
import video_cap_card as v
from PIL import Image, ImageDraw
D = Path(__file__).resolve().parent; C = D / "cand"; SRC = Path(sys.argv[1]); only = sys.argv[2:]
BW, BH = 1000, 640
# segs: (시작, 끝, x, y, 가로) 원본 1920x1080 좌표, 비율 1000:640 / subs: (시작, 끝, 글) 원본 시각
M = "영상: 매일신문 생중계(2026.12.28)"
P = {
 "02": dict(f="q9.mp4", sub="12월 28일 밤, 경북대 학생총회", title="5·18 전날 '룸싸롱' 가 놓고\n이제 와 '훈계'하냐고 물었다",
   segs=[(38.88, 52.35, 535, 60, 1000)],
   subs=[(38.95, 41.5, "민주화의 이름을 팔아서\n'권력'을 쥐고도"), (41.95, 45.0, "5·18 전야제 날 '룸싸롱'에 가서\n술판을 벌였던"), (45.1, 46.9, "역겨운 '기성 정치권'이"), (47.3, 49.2, "지금 우리 대학생들에게는"),
         (49.45, 52.3, "뭣 모르고 설치지 말라고\n'훈계'를 내리고 있는 겁니까?")]),
 "03": dict(f="q2.mp4", sub="자기소개부터 남달랐던 학생", title="'서울대생'이라던 경북대생\n알고 보니 '장관' 저격",
   segs=[(12.45, 16.56, 590, 45, 930), (18.42, 32.75, 560, 50, 1000), (39.3, 58.1, 560, 50, 1000)],
   subs=[(12.9, 14.0, "안녕하십니까?"), (14.0, 16.55, "'서울대학교' 정치외교학부 26학번"), (18.5, 24.0, "사실 저는 서울대에 '교환학생'으로 가 있는\n경북대 정치외교학과 학생입니다"),
         (24.8, 29.9, "근데 제가 계명대에서\n경북대로 '편입'해서 온 학생인데"), (30.0, 32.6, "설명하기엔 너무 길어\n'서울대 학생'이라고 하겠습니다"), (39.4, 43.2, "제가 입학 연도, 출신 학교를\n속이는 건 좀 '이상하시죠?'"), (43.65, 47.0, "제가 이렇게 말하는 것도\n'질타'를 받아 마땅한데"),
         (47.1, 51.4, "국가 최고위급\n'장관'의 자리에 있는 사람이"), (51.5, 53.3, "이렇게 '공정성'에 위배되고"), (53.7, 56.6, "비정직함으로 자신을 드러내면\n'더더욱 안 될 테죠'"), (56.8, 58.0, "그렇지 않습니까?")]),
 "04": dict(f="q3.mp4", sub="'극우'라는 말에 되묻는 학생", title="2년 전엔 '깨어 있는' 대학생\n지금은 '극우'냐고 물었다",
   segs=[(18.35, 35.0, 518, 70, 940)],
   subs=[(18.45, 20.6, "2년 전 비상계엄을 규탄할 때는"), (20.6, 23.6, "민주주의를 지키는\n'깨어 있는' 대학생들이었고"), (23.6, 27.2, "지금은 아무것도 모르는\n'극우' 대학생들입니까?"),
         (27.45, 29.2, "도대체 무엇이 달라졌습니까?"), (29.45, 31.2, "'우리'가 달라진 것입니까?"), (31.4, 34.6, "아니면 우리가 비판하는\n'권력'이 달라진 것입니까?")]),
 "05": dict(f="q4.mp4", sub="더 직설적인 학생도 나왔다", title="'북한'에 '특검'까지\n할 말 다 하고 내려갔다",
   segs=[(29.05, 32.6, 523, 60, 900), (46.3, 68.4, 523, 60, 900)],
   subs=[(29.1, 32.5, "북한이 그렇게 좋으면\n'북한으로 가십시오'"), (46.9, 48.9, "SNS 중독 이재명 씨"), (49.2, 53.2, "검사는 나쁘다고\n검찰을 '폐지'했는데"), (53.2, 56.6, "본인 수사는\n왜 '특검'한테 맡기십니까?"),
         (57.1, 59.0, "'특검은 검사' 아닙니까?"), (59.4, 63.0, "아, '본인이 임명'할 수 있어서\n그렇습니까?"), (63.8, 68.3, "떳떳하면 사법부에 손 떼고\n'재판 받으십시오'")]),
 "06": dict(f="q5.mp4", sub="대통령을 직접 부른 학생", title="듣고 싶은 말만 듣지 말고\n'화면 밖'으로 나오라고",
   segs=[(16.6, 34.75, 521, 70, 860)],
   subs=[(16.75, 19.1, "대통령님께서\n'듣고 싶은 목소리'만 듣고"), (19.1, 21.3, "'답하고 싶은 질문'에나\n답하는 것이"), (21.4, 24.4, "과연 국민과의 '소통'이라고\n할 수 있겠습니까?"),
         (25.0, 30.1, "우리는 대한민국의 미래이자\n대한민국의 '주권자'입니다"), (30.2, 34.5, "이재명 대통령님, 이제는\n'화면 밖'으로 나와 주십시오")]),
 "07": dict(f="q6.mp4", sub="거대 여당과 대통령을 향한 말", title="'묻겠습니다' 하려다\n결국 '꺼지십시오'",
   segs=[(24.85, 46.55, 518, 60, 820)],
   subs=[(24.95, 28.2, "그런데 당신들은\n우리들을 '도구' 취급하고"), (28.5, 30.7, "'정치적 수단'으로만\n이용하고 있습니다"), (31.6, 33.5, "그러한 당신들에게 묻겠습니다"), (34.4, 36.5, "아니, '한마디' 하겠습니다"),
         (37.05, 38.75, "그런 식으로 할 거면"), (38.75, 40.9, "'꺼지십시오'"), (41.7, 43.4, "이건 무능력입니다"), (43.7, 45.0, "부끄럽습니다"), (45.2, 46.5, "'수치'입니다")]),
 "08": dict(f="q7.mp4", sub="노무현 전 대통령을 꺼낸 학생", title="'노무현 정신' 외치는 분들께\n정말 맞냐고 되물었다",
   segs=[(35.85, 63.35, 518, 70, 810)],
   subs=[(35.9, 38.9, "'노무현 정신'을 부르짖으시는\n분들께 묻겠습니다"), (39.7, 42.3, "지금 여러분들께서\n펼치시는 정치가"), (43.2, 47.3, "여러분들께서 하시는 그 말씀이\n'노무현의 정신' 맞습니까?"),
         (49.4, 52.0, "그것은 자신과 의견이 다르다고"), (53.3, 56.4, "짓밟던 '전두환의 문법' 아닙니까?"), (57.6, 60.5, "2024년 12월 3일\n군홧발로"), (60.5, 63.3, "국회를 침범하던\n'윤석열의 문법' 아닙니까?")]),
 "09": dict(f="q8.mp4", sub="그리고 대통령에게 남긴 질문", title="어린 시절 '꿈꾸던 어른'이\n정말 되셨냐고 물었다",
   segs=[(22.55, 45.4, 520, 50, 960)],
   subs=[(22.7, 26.0, "마지막으로 '이재명 대통령'께\n얘기하고 싶습니다"), (26.4, 30.6, "당신은 어린 시절 꿈꾸었던\n'어른'이 되셨습니까?"), (31.15, 33.6, "정치의 첫발을 내디디셨던 순간"), (33.6, 37.6, "당신이 꿈꾸었던 대통령은\n과연 어떤 모습이었습니까?"),
         (37.85, 42.5, "당신과 당신의 세력이\n'더 커지는 것'이었습니까?"), (42.6, 45.3, "아니면 '대한민국'이\n더 커지는 것이었습니까?")]),
}
def rel(p, t):  # 원본 시각 → 이어 붙인 영상 시각
    o = 0
    for a, b, *_ in p["segs"]:
        if t <= b + .01: return o + max(0, t - a)
        o += b - a
    return o
FPS = 30
def frame(f, t, x, y, w):
    o = C / f"_f_{f}.png"; h = round(w * .64)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(SRC / f), "-frames:v", "1", "-vf", f"crop={w}:{h}:{x}:{y}", str(o)], check=True)
    return o
for n, p in P.items():
    if only and n not in only: continue
    t0, _, x, y, w = p["segs"][0]
    spec = dict(theme="light", cap=str(frame(p["f"], t0 + 1, x, y, w)), fit="cover", box_h=BH, src=M, sub=p["sub"], title=p["title"])
    base = v.single(spec)
    by = round(675 - (58 + BH + 38 + 42 + 86 + 62) / 2)  # single()의 묶음 위치 계산과 같음
    lg = round(64 * 73 / 54); gh = round(64 * 52 / 54); by = round(675 - (58 + BH + 38 + 42 + lg + gh) / 2)
    m = Image.new("L", (1080, 1350), 255); ImageDraw.Draw(m).rounded_rectangle((41, by + 1, 1038, by + BH - 2), 18, fill=0)
    top = base.convert("RGBA"); top.putalpha(m); top.save(C / f"{n}_top.png")
    total = sum(b - a for a, b, *_ in p["segs"]); inp = []; fc = []
    for i, (a, b, x, y, w) in enumerate(p["segs"]):
        inp += ["-ss", str(a), "-t", f"{b-a:.3f}", "-i", str(SRC / p["f"])]
        fc.append(f"[{i}:v]crop={w}:{round(w*.64)//2*2}:{x}:{y},scale={BW}:{BH}:flags=lanczos,fps={FPS}:start_time=0,setsar=1[v{i}];[{i}:a]aresample=44100,afade=t=in:d=0.04,afade=t=out:st={b-a-0.06:.3f}:d=0.06[a{i}]")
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
        inp += ["-i", str(C / f"{n}_s{i}.png")]
        fc.append(f"[{cur}][{j}:v]overlay=40:{by}:enable='between(t,{rel(p,a):.2f},{rel(p,b)-0.02:.2f})'[c{i+1}]"); cur = f"c{i+1}"; j += 1
    inp += ["-i", str(C / f"{n}_top.png")]; fc.append(f"[{cur}][{j}:v]overlay=0:0,format=yuv420p[o]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[o]", "-map", "[aa]", "-t", f"{total:.3f}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(D / f"{n}.mp4")], check=True)
    print(n, total)
