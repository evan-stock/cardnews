"""2~7장: 6번 흰 배경 틀 + 영상 + 실제 말 번역 자막(20261230-swingskatsu/build_video.py 방식). 저장소 맨 위에서 실행.
사용: python build.py <1080p 원본> [장 번호...]"""
import json, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, "scripts")
import numpy as np
from PIL import Image, ImageDraw
import video_cap_card as v
D = "media/20270101-optimus3/"; V = sys.argv[1]; BW, BH = 1000, 620; CW = 1742
SRC = "영상: 테슬라 공식 계정"
S = {
 2: dict(cuts=[(25.98, 42.93)], x=178, sub="테슬라가 공개한 '옵티머스 3세대'", title="로봇 둘이 '1대1 축구'로\n공을 뺏고 뺏기는 중", subs=[
   (.05, 4.0, "로봇이 얼마나 '사람처럼' 뛰는지\n보여 주기에 축구가 딱 좋아요"), (4.4, 6.95, "매주 나올 때마다\n더 빨라지고 똑똑해져요"),
   (7.1, 9.05, "이제 발재간이 생겨서\n드리블도 해요"), (9.1, 11.2, "가끔 '알까기'도 당하고요"), (11.25, 14.9, "그런데 또 나와 보면\n수비수도 늘어 있어요")]),
 3: dict(cuts=[(46.33, 59.87)], x=120, sub="그런데 더 놀라운 건", title="조종하는 사람 없이\n'카메라'로 보고 뛴다고 함", subs=[
   (1.8, 4.6, "지금 보시는 건 '전부 자율'이고\n원격조종은 없습니다"), (4.65, 8.1, "로봇 몸에 달린 센서만 쓰고\n주로 '카메라'로 봐요"),
   (8.45, 11.65, "이 훈련에 외부 센서나\n외부 카메라는 안 썼어요")]),
 4: dict(cuts=[(63.8, 77.4)], x=90, sub="축구만 하는 게 아니다", title="둘이 호흡 맞춰서\n'소파'까지 옮긴다", subs=[
   (.1, 5.1, "정밀한 손동작이나 판단력을\n키우는 프로젝트도 많아요"), (5.2, 8.0, "그게 하나씩 합쳐지는 걸 보면\n정말 '신나요'")]),
 5: dict(cuts=[(81.38, 95.3)], x=40, sub="이번엔 사과를 바닥에 놔 봤더니", title="한 번 '놓치고도'\n자세 고쳐서 다시 집음", subs=[
   (.05, 3.5, "어떤 실수를 해도\n'스스로 만회'하게 만들려고 해요"), (3.55, 6.0, "바닥에 떨어진 걸\n줍는 것까지요"),
   (8.5, 13.5, "못 잡으면 '자세를 고쳐서'\n다시 집어요")]),
 6: dict(cuts=[(100.85, 119.98), (143.24, 146.0)], x=90, sub="이렇게 실수하면서 배우라고", title="로봇 전용 '학원'까지\n따로 차려 놓은 테슬라", subs=[
   (.65, 6.3, "이번엔 선반에서 물건을 꺼내\n상자에 담는 작업이에요"), (6.6, 9.1, "많은 업체에서\n흔히 하는 일이죠"),
   (9.8, 13.1, "아직 갈 길이 남았지만\n그래서 '옵티머스 아카데미'가 있어요"), (13.15, 18.75, "여러 번 해 보고, 실수에서 배우고\n점점 나아지는 곳이에요")]),
}
def make(n):
    s = S[n]; T = tempfile.mkdtemp() + "/"
    base = v.single({"theme": "light", "video": V, "t": s["cuts"][0][0] + 1, "box_w": BW, "box_h": BH, "src": SRC, "sub": s["sub"], "title": s["title"]})
    lg = round(64 * 73 / 54); gh = round(64 * 52 / 54)
    Y = round(675 - (58 + BH + 80 + lg + gh) / 2); X = (1080 - BW) // 2
    base.save(T + "base.png")
    corner = Image.new("L", (BW, BH), 255); ImageDraw.Draw(corner).rounded_rectangle((0, 0, BW - 1, BH - 1), 18, fill=0)
    cr = Image.new("RGBA", (BW, BH)); cr.paste((247, 246, 242), (0, 0), corner); cr.save(T + "cr.png")
    cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-r", "24000/1001", "-i", T + "base.png", "-i", T + "cr.png"]
    k = len(s["cuts"]); fc = ""
    for i, (a, b) in enumerate(s["cuts"]):
        cmd += ["-ss", str(a), "-t", str(b - a), "-i", V]
        fc += (f"[{i+2}:v]crop={CW}:1080:{s['x']}:0,scale={BW}:{BH},setsar=1,setpts=PTS-STARTPTS[v{i}];"
               f"[{i+2}:a]asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.08,afade=t=out:st={b-a-.25:.2f}:d=0.25[a{i}];")
    fc += "".join(f"[v{i}][a{i}]" for i in range(k)) + f"concat=n={k}:v=1:a=1[c][aud];[c][1:v]overlay=0:0[c2];[0:v][c2]overlay={X}:{Y}:shortest=1[b0]"
    for i, (a, b, t) in enumerate(s["subs"]):
        o = []
        for bg in ((0, 0, 0), (255, 255, 255)):
            im = Image.new("RGB", (BW, BH), bg); v.subtitle(im, t, BH - 36, size=44); o.append(np.asarray(im).astype("int32"))
        al = (255 - (o[1] - o[0]).max(2)).clip(0, 255); rgb = (o[0] * 255 / np.maximum(al, 1)[..., None]).clip(0, 255)
        Image.fromarray(np.dstack([rgb, al]).astype("uint8"), "RGBA").save(T + f"s{i}.png")
        cmd += ["-i", T + f"s{i}.png"]; fc += f";[b{i}][{i+2+k}:v]overlay={X}:{Y}:enable='gte(t,{a})*lt(t,{b})'[b{i+1}]"
    dur = sum(b - a for a, b in s["cuts"])
    cmd += ["-filter_complex", fc, "-map", f"[b{len(s['subs'])}]", "-map", "[aud]", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-t", f"{dur:.2f}", "-movflags", "+faststart", D + f"{n:02d}.mp4"]
    subprocess.run(cmd, check=True); print(n, round(dur, 1), "초")
ns = [int(x) for x in sys.argv[2:]] or list(S)
with ThreadPoolExecutor(3) as ex: list(ex.map(make, ns))
json.dump([{"sub": "누리꾼 반응", "items": ["하 사람같네 진짜", "이건 진짜 무섭네 ;;;", "터미네이터 얼마안남았네", "이제 움직임도 ai덕에 매번 상향표준화만 되니깐\nㅈㄴ 빨리 자연스러워지네 ㄷㄷ", "2027년에 진짜 일자리 다 짤리겟는데 ㅋㅋㅋ\n축구하는가 보면"],
 "title": "", "note": "온라인 커뮤니티 반응(2027.01.01)", "out": D + "07.jpg"}], open(D + "react.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/react_light.py", D + "react.json"], check=True)
