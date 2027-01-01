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
def video(V, A, T, CROP, BH, src, title, subs, out, pos=lambda a: None, size=46, t0=1):
    """6번 흰 배경 틀 영상 장 + 실제 말 자막. subs=[(시작, 끝, 글)], pos(a)=자막 바닥 y(기본 영상 아래)"""
    BW = 1000
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(A + t0), "-i", V, "-vf", f"{CROP},scale={BW}:{BH}", "-frames:v", "1", "/tmp/m.png"], check=True)
    card("/tmp/m.png", src, title, out + ".jpg")
    Image.open(D + out + ".jpg").save("/tmp/base.png"); Y = round(675 - (BH + 38 + 42 + round(64 * 73 / 54) + round(64 * 52 / 54)) / 2); X = 40
    k = Image.new("L", (BW, BH), 255); ImageDraw.Draw(k).rounded_rectangle((0, 0, BW - 1, BH - 1), 18, fill=0)
    c = Image.new("RGBA", (BW, BH)); c.paste((247, 246, 242), (0, 0), k); c.save("/tmp/cr.png")
    cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-r", "30", "-i", "/tmp/base.png", "-ss", str(A), "-t", str(T), "-i", V, "-i", "/tmp/cr.png"]
    fc = f"[1:v]{CROP},scale={BW}:{BH}:flags=lanczos,setsar=1,fps=30[c];[1:a]afade=t=out:st={T-.25}:d=0.25[a];[c][2:v]overlay=0:0[d];[0:v][d]overlay={X}:{Y}:shortest=1[b0]"
    for i, (a, b, t) in enumerate(subs):
        o = []
        for bg in ((0, 0, 0), (255, 255, 255)):
            im = Image.new("RGB", (BW, BH), bg); v.subtitle(im, t, pos(a) or BH - 40, size=size); o.append(np.asarray(im).astype("int32"))
        al = (255 - (o[1] - o[0]).max(2)).clip(0, 255); rgb = (o[0] * 255 / np.maximum(al, 1)[..., None]).clip(0, 255)
        Image.fromarray(np.dstack([rgb, al]).astype("uint8"), "RGBA").save(f"/tmp/s{out}_{i}.png")
        cmd += ["-i", f"/tmp/s{out}_{i}.png"]; fc += f";[b{i}][{i + 3}:v]overlay={X}:{Y}:enable='gte(t,{a})*lt(t,{b})'[b{i + 1}]"
    subprocess.run(cmd + ["-filter_complex", fc, "-map", f"[b{len(subs)}]", "-map", "[a]", "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-t", str(T), "-movflags", "+faststart", D + out + ".mp4"], check=True)
if "4" in sys.argv[1]:
    video(D + "video/y1.mp4", 2.9, 26.3, "crop=1360:1006:560:68", 740, "유튜브 'SethBling'(2016.03)", "교수가 든 예시는 '슈퍼마리오'\n조작만으로 게임을 갈아 끼움",
        [(.1, 5.9, "빈 메모리에 코드 '331바이트'를\n하나씩 써 넣었습니다"), (6.4, 11, "자리 옮기고 점프, 옮기고 점프\n이걸 '331번' 했어요"), (11.4, 16.3, "이 코드가 바로\n'플래피 버드'였습니다"),
         (16.7, 20.2, "그리고 '마지막 점프'로\n마지막 한 칸까지 써 넣자"), (20.4, 22.4, "슈퍼마리오가 멈추고"), (22.4, 26.3, "심어 둔 '플래피 버드'가\n실행됐습니다")], "04", lambda a: None if a == 22.4 else 350, 50)
if "7" in sys.argv[1]:
    video("media/20270101-simescape-f/video/y1.mp4", 5.5, 18.5, "crop=1920:1080:0:0", 562, "유튜브 'Lex Clips'(2024.06)", "논문 썼는데 '아직 여기' 있음\n'기억'이 지워졌을 수도 있다고ㄷㄷ",
        [(0, 2.3, "우리가 시뮬레이션 안에\n살고 있을 확률은요?"), (3, 6.3, "100%라곤 안 하지만\n'거의 100%'죠"), (7.8, 10.6, "시뮬레이션에서\n'탈출'할 수 있나요?"), (11.1, 12.8, "그걸로 '논문'을 썼습니다"),
         (12.8, 16.6, "이건 맛보기 첫 장이고\n전체는 '30쪽'쯤 돼요"), (16.7, 18.5, "'아직 여기' 있긴 하지만요")], "07")
