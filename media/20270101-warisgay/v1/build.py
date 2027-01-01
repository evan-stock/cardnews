"""이근 전쟁 발언: 표지 → 영상 장 4개(6번 흰 배경 틀, 원본 자막을 크게 잘라 살림) → 반응 장. 저장소 맨 위에서 실행."""
import json, os, subprocess, sys
sys.path.insert(0, "scripts")
from PIL import Image, ImageDraw
import video_cap_card as v
D = "media/20270101-warisgay/"; V = lambda k: f"media/20270101-warisgay-{k}/video/y1.mp4"
BW, BH = 1000, 860
NEAR, WIDE, RIGHT = (40, 90), (0, 150), (1060, 150)  # 1500x1290으로 자를 왼쪽 위 좌표
CARDS = [  # (파일, 굵은 두 줄, [(토막, 시작, 끝, 자르기)])
 ("02", "이근이 '전쟁터' 친구들한테\n직접 들었다는 말", [("a", 6.55, 8.06, WIDE), ("a", 8.08, 18.2, NEAR)]),
 ("03", "'드론' 없던 시절엔\n영화 같은 '작전'도 있었는데", [("b", 1.2, 9.43, NEAR), ("b", 9.45, 13.36, WIDE)]),
 ("04", "이젠 '드론' 무서워서\n밖으로 나오지도 못함", [("b", 13.39, 16.75, NEAR)]),
 ("05", "각자 '벙커'에 들어앉아\n'드론'만 보내는 중", [("c", 2.6, 6.79, NEAR), ("c", 6.82, 12.2, WIDE), ("c", 12.2, 12.83, RIGHT)]),
]
def cover():
    Image.open("/tmp/w/f2.3.png").crop((335, 0, 1487, 1440)).save(D + "cand/cover_bg.png") if not os.path.exists(D + "cand/cover_bg.png") else None
    subprocess.run([sys.executable, "scripts/cover_lay_one.py", D + "cand/cover_bg.png", D + "01.jpg", "“전쟁이 '게이'가 됐다”", "'이근'이 전한 전쟁터 근황",
                    "“친구들이 'War is Gay'|라고 표현했어”", "610"], check=True)
def clip(n, title, segs):
    base = v.single({"theme": "light", "video": V(segs[0][0]), "t": segs[0][1], "box_w": BW, "box_h": BH, "src": "유튜브 피지컬갤러리", "title": title})
    base.save("/tmp/w/base.png")
    Y = round(675 - (BH + 38 + 42 + round(64 * 73 / 54) + round(64 * 52 / 54)) / 2); X = (1080 - BW) // 2
    k = Image.new("L", (BW, BH), 255); ImageDraw.Draw(k).rounded_rectangle((0, 0, BW - 1, BH - 1), 18, fill=0)
    c = Image.new("RGBA", (BW, BH)); c.paste((247, 246, 242), (0, 0), k); c.save("/tmp/w/cr.png")
    R = "30000/1001"; inp = []; f = []; T = 0
    for i, (s, a, b, (x, y)) in enumerate(segs):
        inp += ["-i", V(s)]; T += b - a
        f += [f"[{i}:v]trim={a}:{b},setpts=PTS-STARTPTS,crop=1500:1290:{x}:{y},scale={BW}:{BH}:flags=lanczos,setsar=1[v{i}]",
              f"[{i}:a]atrim={a}:{b},asetpts=PTS-STARTPTS[a{i}]"]
    m = len(segs)
    f += ["".join(f"[v{i}][a{i}]" for i in range(m)) + f"concat=n={m}:v=1:a=1[c][s]", f"[c][{m+1}:v]overlay=0:0[d]", f"[{m}:v][d]overlay={X}:{Y}:shortest=1[o]",
          f"[s]afade=t=in:d=0.05,afade=t=out:st={T-.12}:d=0.12[au]"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-loop", "1", "-r", R, "-i", "/tmp/w/base.png", "-i", "/tmp/w/cr.png", "-filter_complex", ";".join(f),
        "-map", "[o]", "-map", "[au]", "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", R, "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
        "-t", f"{T:.3f}", "-movflags", "+faststart", D + n + ".mp4"], check=True)
    print(n, round(T, 2))
cover()
for c in CARDS: clip(*c)
json.dump([{"sub": "누리꾼 반응", "items": ["뒤질래 게이될래 하면\n게이 해야지", "근데 그 현장에 있는 당사자들이\n쓰는 표현이니 ㅋㅋㅋㅋㅋ",
    "중세 기사들이 보면 총쏘는\n현대전도 게이같다고 할껄?", "군대안가고 20대 롤5000판한 내가\n전쟁에선 특전사를처바른다고? 캬", "마초남 하겠다고 튀어나가면\n드론한테 죽으니 어쩔 수 없지"],
    "title": "", "note": "온라인 커뮤니티 반응(2027.01.01)", "out": D + "06.jpg"}], open(D + "react.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/react_light.py", D + "react.json"], check=True)
