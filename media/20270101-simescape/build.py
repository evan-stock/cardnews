"""시뮬레이션 탈출법: 안쪽 장(6번 흰 배경 가벼운 소재 틀) + 마리오 영상 장. 저장소 맨 위에서 실행."""
import subprocess, sys
sys.path.insert(0, "scripts")
import numpy as np
from PIL import Image, ImageDraw, ImageOps
import video_cap_card as v
D = "media/20270101-simescape/"; C = D + "cand/"
WHO = "유튜브 'The Diary Of A CEO'"
def card(cap, src, title, out, **k):
    im = v.single({"theme": "light", "fit": "contain", "box_w": 1000, "cap_max_h": 900, "box_bg": [255, 255, 255], "cap": cap, "src": src, "sub": "", "title": title, **k})
    im.save(D + out, quality=93)
def scene(f, w, h, text="", fy=.3, fx=.5):
    im = ImageOps.fit(Image.open(f).convert("RGB"), (w, h), Image.LANCZOS, centering=(fx, fy))
    if text: im = v.shade(im, alpha=170); v.subtitle(im, text, h - 44, size=50)
    return im
if "2" in sys.argv[1]:
    p = Image.open(C + "paper.png").convert("RGB"); t = p.crop((0, 20, 1420, 262)); a = p.crop((0, 718, 1420, 784))
    s = Image.new("RGB", (1000, 850), (255, 255, 255)); s.paste(scene(C + "who1.png", 1000, 590, fy=.2), (0, 0))
    q = Image.new("RGB", (1420, 308), (255, 255, 255)); q.paste(t, (0, 0)); q.paste(a, (0, 242)); s.paste(q.resize((920, 200), Image.LANCZOS), (40, 624))
    s.save(C + "s2.png"); card(C + "s2.png", WHO + " / LessWrong 논문 소개 화면", "AI 연구하는 컴공 교수가\n'시뮬레이션 탈출법' 논문을 냄", "02.jpg")
if "3" in sys.argv[1]:
    card(C + "s3.png", "사이언스얼럿 기사 화면(2016.10)", "2016년엔 '억만장자' 둘이 몰래\n과학자까지 고용했단 보도도", "03.jpg")
if "5" in sys.argv[1]:
    s = Image.new("RGB", (1000, 860)); s.paste(scene(C + "server.jpg", 1000, 430, "1억 명이 가만히 있다가\n'한꺼번에' 움직여 과부하 걸기"), (0, 0))
    s.paste(scene(C + "who2.png", 1000, 430, "안 꺼내 주면 우리도 똑같이\n'지옥 시뮬' 돌린다고 협박하기", fy=.15), (0, 430)); s.save(C + "s5.png")
    card(C + "s5.png", "사진: BalticServers.com / " + WHO, "논문에 나온 현실판 탈출법\n'서버 터뜨리기'에 '협박'까지", "05.jpg")
if "6" in sys.argv[1]: card(C + "g6.png", "논문 내용을 바탕으로 직접 그림", "제일 그럴듯한 건 '커닝'\nAI가 탈출하면 그대로 베끼기", "06.jpg")
if "7" in sys.argv[1]:
    scene(C + "who3.png", 1000, 720, "이미 한 번 '꺼졌다' 켜졌고\n우리 '기억'이 지워진 걸 수도", fy=.2).save(C + "s7.png")
    card(C + "s7.png", WHO, "논문 냈는데 세상이 멀쩡하자\n교수가 적어 둔 '가능성' 하나ㄷㄷ", "07.jpg")
if "4" in sys.argv[1]:
    V = D + "video/y1.mp4"; A, T = map(float, sys.argv[2:4]); CROP = sys.argv[4]; BW, BH = 1000, 740
    S = float(sys.argv[5]); subs = [(0, 10, "자리 옮기고 점프, 또 점프\n이걸 무려 '331번' 반복"), (10, S, "53분 만에 드디어\n'마지막' 점프"), (S, T, "점프 끝나자마자 게임이\n'플래피 버드'로 바뀜")]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(A + 1), "-i", V, "-vf", f"{CROP},scale={BW}:{BH}", "-frames:v", "1", "/tmp/m.png"], check=True)
    card("/tmp/m.png", "유튜브 'SethBling'(2016.03)", "교수가 든 예시는 '슈퍼마리오'\n조작만으로 게임을 갈아 끼움", "04.jpg")
    base = Image.open(D + "04.jpg"); base.save("/tmp/base.png"); Y = round(675 - (BH + 38 + 42 + round(64 * 73 / 54) + round(64 * 52 / 54)) / 2); X = 40
    k = Image.new("L", (BW, BH), 255); ImageDraw.Draw(k).rounded_rectangle((0, 0, BW - 1, BH - 1), 18, fill=0)
    c = Image.new("RGBA", (BW, BH)); c.paste((247, 246, 242), (0, 0), k); c.save("/tmp/cr.png")
    cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-r", "30", "-i", "/tmp/base.png", "-ss", str(A), "-t", str(T), "-i", V, "-i", "/tmp/cr.png"]
    fc = f"[1:v]{CROP},scale={BW}:{BH}:flags=lanczos,setsar=1,fps=30[c];[1:a]afade=t=out:st={T-.8}:d=0.8[a];[c][2:v]overlay=0:0[d];[0:v][d]overlay={X}:{Y}:shortest=1[b0]"
    for i, (a, b, t) in enumerate(subs):
        o = []
        for bg in ((0, 0, 0), (255, 255, 255)):
            im = Image.new("RGB", (BW, BH), bg); v.subtitle(im, t, BH - 40 if a == S else 350, size=50); o.append(np.asarray(im).astype("int32"))
        al = (255 - (o[1] - o[0]).max(2)).clip(0, 255); rgb = (o[0] * 255 / np.maximum(al, 1)[..., None]).clip(0, 255)
        Image.fromarray(np.dstack([rgb, al]).astype("uint8"), "RGBA").save(f"/tmp/s{i}.png")
        cmd += ["-i", f"/tmp/s{i}.png"]; fc += f";[b{i}][{i + 3}:v]overlay={X}:{Y}:enable='gte(t,{a})*lt(t,{b})'[b{i + 1}]"
    subprocess.run(cmd + ["-filter_complex", fc, "-map", f"[b{len(subs)}]", "-map", "[a]", "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-t", str(T), "-movflags", "+faststart", D + "04.mp4"], check=True)
