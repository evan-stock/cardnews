"""2~6장: 6번 흰 배경 틀. 영상 장은 실제 말 자막(transcribe 결과). 저장소 맨 위에서 실행."""
import json, subprocess, sys
sys.path.insert(0, "scripts")
import numpy as np
from PIL import Image, ImageDraw
import video_cap_card as v
D = "media/20261231-yjsspeech/"; V = D + "video/"
SRC = "영상: SBS '2026 SBS 연예대상'(2026.12.30)"
CROP = (280, 0, 1140, 720); BW, BH = 1000, 836
L = {"theme": "light", "kind": "single", "box_w": BW}
def save(s, out): v.single({**L, **s}).save(D + out, quality=93)
def make(clips, sub, title, subs, out):
    """clips: [(파일, 시작, 끝)] 이어 붙임. subs 시간은 이어 붙인 뒤 기준"""
    T = sum(b - a for _, a, b in clips)
    Image.new("RGB", (BW, BH), (255, 0, 255)).save("/tmp/key.png")
    base = v.single({**L, "cap": "/tmp/key.png", "cap_max_h": 900, "src": SRC, "sub": sub, "title": title})
    px = base.load(); Y = next(y for y in range(1350) if px[540, y] == (255, 0, 255)) - 2; X = (1080 - BW) // 2
    base.save("/tmp/base.png")
    m = Image.new("L", (BW, BH), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, BW - 1, BH - 1), 18, fill=255); m.save("/tmp/m.png")
    cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-r", "30", "-i", "/tmp/base.png", "-loop", "1", "-r", "30", "-i", "/tmp/m.png"]
    for f, a, b in clips: cmd += ["-ss", str(a), "-t", str(b - a), "-i", V + f]
    x0, y0, x1, y1 = CROP; n = len(clips); fc = ""
    for i in range(n): fc += f"[{i+2}:v]fps=30,crop={x1-x0}:{y1-y0}:{x0}:{y0},scale={BW}:{BH}:flags=lanczos,setsar=1[v{i}];[{i+2}:a]aresample=48000[a{i}];"
    fc += "".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[cv][ca];[cv]format=rgba[cr];[1:v]format=gray[mk];[cr][mk]alphamerge[c];[0:v][c]overlay={X}:{Y}[b0]"
    for i, (a, b, t) in enumerate(subs):
        o = []
        for bg in ((0, 0, 0), (255, 255, 255)):
            im = Image.new("RGB", (BW, BH), bg); v.subtitle(im, t, BH - 40, size=46); o.append(np.asarray(im).astype("int32"))
        al = (255 - (o[1] - o[0]).max(2)).clip(0, 255); rgb = (o[0] * 255 / np.maximum(al, 1)[..., None]).clip(0, 255)
        Image.fromarray(np.dstack([rgb, al]).astype("uint8"), "RGBA").save(f"/tmp/s{i}.png")
        cmd += ["-i", f"/tmp/s{i}.png"]; fc += f";[b{i}][{i+2+n}:v]overlay={X}:{Y}:enable='gte(t,{a})*lt(t,{b})'[b{i+1}]"
    fc += f";[ca]afade=t=in:d=0.08,afade=t=out:st={T-0.15}:d=0.15[ao]"
    subprocess.run(cmd + ["-filter_complex", fc, "-map", f"[b{len(subs)}]", "-map", "[ao]", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
        "-r", "30", "-c:a", "aac", "-b:a", "160k", "-t", str(T), "-movflags", "+faststart", D + out], check=True)
    print(out, round(T, 2), Y)
save({"video": V + "f1.mp4", "t": 43, "crop": list(CROP), "box_h": BH, "src": SRC, "sub": "SBS 9번, MBC 9번, KBS 2번, 백상 2번",
      "title": "또 대상 받은 유재석\n벌써 통산 '22번째'"}, "02.jpg")
make([("f1.mp4", 0, 19.3)], "그런데 트로피를 들고 먼저 꺼낸 말은 감사였다", "녹화 날 '한 번도'\n가기 싫은 적 없었다",
     [(0, 2.3, "요즘은 너무 감사하다는\n생각이 많이 들어요"), (2.3, 4.05, "모든 순간이 감사합니다"),
      (4.05, 7.35, "저는 한 번도, 물론 녹화를 하다 보면\n또 힘든 순간도 있고"), (7.35, 11.2, "여러 가지 어려움들도 있습니다만"),
      (11.2, 14.5, "집에서 나올 때나\n녹화가 있는 날은"), (14.5, 19.3, "'한 번도 가기 싫다'라는 생각을\n해 본 적이 없는 것 같습니다")], "03.mp4")
O = 107.5  # 이어 붙인 받아쓰기 기준 시작
s4 = [(107.5, 110.4, "이 일을 하면서도\n언제가 될지 모르겠지만"), (110.4, 114.0, "허락하는 그 순간까지\n최선을 다한다는 건 물론이고요"),
      (114.0, 119.9, "그리고 언젠가 저도\n이 무대에서 사라지겠지만"), (119.9, 123.4, "조용히 그리고 감사한 마음으로"),
      (123.4, 125.9, "우리 여기 계신 많은 분들\n지금 그리고"), (125.9, 129.34, "혹시 집에서 TV나 다른 매체를 통해서\n보시는 분들"),
      (129.34, 132.9, "그 마음 그리고 감사함을 안고"), (132.9, 136.7, "'조용히 그렇게 사라지겠습니다'"),
      (136.7, 140.5, "정말 다시 한번 시청자 여러분께\n그리고 우리 동료들과 같이"), (140.5, 145.8, "2027년에도 최선을 다해서\n즐거움을 드릴 수 있도록 노력하겠습니다")]
make([("f3.mp4", O - 90.645, 38.82), ("f4.mp4", 0, 16.3)], "그리고 소감 끝에 꺼낸 뜻밖의 한마디", "언젠간 '조용히' 떠나도\n2027년에도 '최선' 약속",
     [(round(a - O, 2), round(b - O, 2), t) for a, b, t in s4], "04.mp4")
save({"cap": D + "cand/lks.png", "cap_crop": [0, 205, 1080, 1365], "box_w": 790, "cap_max_h": 860, "src": "온라인 커뮤니티 확산 화면(이광수 팬 메시지)",
      "sub": "소감을 본 이광수가 팬들에게 보낸 메시지", "title": "'런닝맨' 동생 이광수도\n'더 감사하며' 일하기로"}, "05.jpg")
json.dump([{"sub": "누리꾼 반응", "items": ["사라진다는 말 하지마세요..\n무도 키즈로서 유느님 건강히\n오래오래 보고싶네요", "유느가 조용히 사라진다고 말 할 때\n심장이 철렁했어요 ㅠㅠ",
  "연말에는 유느님 수상소감 들어야 함\n그래야 연말같음", "재석이형 10년만 더 해줘요 제발", "감사한마음을 안고 조용히 사라진다라는 말이\n왜이렇게 울컥하나요"],
  "title": "", "note": "SBS Entertainment 유튜브 영상 댓글(2026.12.31)", "out": D + "06.jpg"}], open(D + "react.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/react_light.py", D + "react.json"], check=True)
