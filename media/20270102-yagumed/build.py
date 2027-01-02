"""의대 붙은 고교야구 선수: 안쪽 장(6번 흰 배경 가벼운 소재 틀) + 투구 영상 장. 저장소 맨 위에서 실행."""
import subprocess, sys
sys.path.insert(0, "scripts")
from PIL import Image, ImageDraw, ImageFilter, ImageOps
import video_cap_card as v
D = "media/20270102-yagumed/"; C = D + "cand/"; V = "media/20270102-yagumed-c/video/y1.mp4"
def card(cap, src, title, out):
    v.single({"theme": "light", "fit": "contain", "box_w": 1000, "cap_max_h": 900, "box_bg": [255, 255, 255], "cap": cap, "src": src, "sub": "", "title": title}).save(D + out, quality=93)
def crop(f, box, w, h): return ImageOps.fit(Image.open(C + f).convert("RGB").crop(box), (w, h), Image.LANCZOS)
# 2 합격: 의과대학 간판. 선수 사진은 6장에 쓰며 등 이름은 흐리게
r = Image.open(C + "run.png").convert("RGB"); b = (552, 262, 630, 292); r.paste(r.crop(b).filter(ImageFilter.GaussianBlur(7)), b[:2])
b = (1005, 150, 1060, 180); r.paste(r.crop(b).filter(ImageFilter.GaussianBlur(7)), b[:2]); r.save(C + "run_b.png")
crop("uni.png", (600, 238, 1484, 760), 1000, 590).save(C + "s2.png")
card(C + "s2.png", "사진: JTBC 자료화면(2027.01.01)", "고3 야구선수가 수시에서\n'의대 2곳·치대 1곳' 합격", "02.jpg")
# 3 투구 영상
A, T, BW, BH = 14.2, 4.2, 1000, 600; CR = "crop=1200:720:360:290"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(A + 3.3), "-i", V, "-vf", f"{CR},scale={BW}:{BH}", "-frames:v", "1", "/tmp/m.png"], check=True)
card("/tmp/m.png", "영상: 대한야구소프트볼협회(2025.08 봉황대기)", "3년간 투수로 '43이닝' 던지고\n타자로도 '28경기'나 뜀", "03.jpg")
Y = round(675 - (BH + 38 + 42 + round(64 * 73 / 54) + round(64 * 52 / 54)) / 2)
k = Image.new("L", (BW, BH), 255); ImageDraw.Draw(k).rounded_rectangle((0, 0, BW - 1, BH - 1), 18, fill=0)
c = Image.new("RGBA", (BW, BH)); c.paste((247, 246, 242), (0, 0), k); c.save("/tmp/cr.png"); Image.open(D + "03.jpg").save("/tmp/base.png")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-r", "30", "-i", "/tmp/base.png", "-ss", str(A), "-t", str(T), "-i", V, "-i", "/tmp/cr.png", "-filter_complex",
  f"[1:v]{CR},scale={BW}:{BH}:flags=lanczos,setsar=1,fps=30[c];[1:a]volume=12dB,afade=t=out:st={T-.25}:d=0.25[a];[c][2:v]overlay=0:0[d];[0:v][d]overlay=40:{Y}:shortest=1[o]", "-map", "[o]", "-map", "[a]",
  "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-t", str(T), "-movflags", "+faststart", D + "03.mp4"], check=True)
# 4 8월 봉황대기 타석
crop("bat2.png", (230, 185, 1345, 835), 1000, 583).save(C + "s4.png")
card(C + "s4.png", "사진: 대구북구스포츠클럽(2026.08 봉황대기)", "원서 넣기 '한 달 전'까지도\n야구장에 있었다고ㄷㄷ", "04.jpg")
# 5 감독 제안: 기사 캡처를 글자 크게 줄만 나눠 붙임(내용 그대로)
q = Image.open(C + "quote.png").convert("RGB")
L = [(0, 815, 14, 72), (815, 1519, 14, 72), (0, 170, 86, 144), None, (0, 716, 230, 288), (716, 1201, 230, 288), (1201, 1540, 230, 288), (0, 460, 301, 359)]
K = 1.05; LH = 84; im = Image.new("RGB", (1000, 60 + LH * 7 + 40), (255, 255, 255)); d = ImageDraw.Draw(im); y = 44
def put(box, x, y):
    p = q.crop((box[0], box[2], box[1], box[3])); p = p.resize((round(p.width * K), round(p.height * K)), Image.LANCZOS); im.paste(p, (x, y)); return p.width
RED = (226, 32, 32)
put(L[0], 40, y); y += LH
w = put(L[1], 40, y); put(L[2], 40 + w, y); d.rectangle((46, y + 64, 40 + round((1332 - 815) * K), y + 68), fill=RED); y += LH
y += 34
put(L[4], 40, y); d.rectangle((40 + round(162 * K), y + 64, 40 + round(708 * K), y + 68), fill=RED); y += LH
w = put(L[5], 40, y); d.rectangle((48, y + 64, 40 + round((880 - 716) * K), y + 68), fill=RED); y += LH
w = put(L[6], 40, y); put(L[7], 40 + w + 12, y); y += LH
im = im.crop((0, 0, 1000, y + 20)); im.save(C + "s5.png")
card(C + "s5.png", "JTBC 기사 화면(2027.01.01)", "알고 보니 초4 때부터\n'명문대' 목표로 야구한 거", "05.jpg")
# 6 1960년 이래 처음: 수비 사진 + 기사 제목
h = Image.open(C + "head.png").convert("RGB"); h = h.resize((940, round(h.height * 940 / h.width)), Image.LANCZOS)
s = Image.new("RGB", (1000, 583 + h.height + 60), (255, 255, 255)); s.paste(crop("run_b.png", (60, 110, 1000, 658), 1000, 583), (0, 0)); s.paste(h, (30, 583 + 30)); s.save(C + "s6.png")
card(C + "s6.png", "사진: 본인 제공(한스경제) / JTBC 기사 제목(2027.01.01)", "그렇게 9년, 등록 선수 중엔\n'1960년' 이래 첫 의대행", "06.jpg")
