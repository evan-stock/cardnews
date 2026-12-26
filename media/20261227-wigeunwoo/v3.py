"""3차안: 6번 흰 배경 양식. 표지는 lay one + 서강대생 원형 장면."""
import sys, subprocess, json
sys.path.insert(0, "scripts")
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops, ImageEnhance
from video_cap_card import logo
D = "media/20261227-wigeunwoo/"; C = D + "cand/"; W, H = 1080, 1350; YE = (255, 216, 77)
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
im = Image.open(C + "wi480.png")
m = ImageChops.lighter(Image.open(C + "m1.png").convert("L"), Image.open(C + "m2.png").convert("L")).filter(ImageFilter.GaussianBlur(1.2))
import numpy as np, cv2
k = cv2.dilate((np.array(m) > 20).astype(np.uint8) * 255, np.ones((41, 41), np.uint8))
sm = cv2.inpaint(np.array(im.resize((270, 338))), cv2.resize(k, (270, 338)), 7, cv2.INPAINT_TELEA)  # 인물을 지운 배경
bg = ImageEnhance.Brightness(Image.fromarray(sm).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(14))).enhance(.45)
R = 400; cx, cy = 850, 330
s = Image.open(C + "sg65.png").crop((250, 200, 850, 800)).resize((R, R), Image.LANCZOS)
cm = Image.new("L", (R * 4, R * 4), 0); ImageDraw.Draw(cm).ellipse((0, 0, R * 4 - 1, R * 4 - 1), fill=255); cm = cm.resize((R, R), Image.LANCZOS)
ring = Image.new("RGB", (R + 18, R + 18), "white"); rm = cm.resize((R + 18, R + 18))
ox = -150  # 인물을 왼쪽으로
def sh(im): o = Image.new(im.mode, im.size, 0); o.paste(im, (ox, 0)); return o
p, m = sh(im), sh(m)
bg.paste(ring, (cx - R // 2 - 9, cy - R // 2 - 9), rm); bg.paste(s, (cx - R // 2, cy - R // 2), cm)
q = Image.new("L", (W, H), 0); q.paste(m.point(lambda v: int(v * .75)), (18, 14)); q = q.filter(ImageFilter.GaussianBlur(22))
bg.paste((0, 0, 0), (0, 0), q); bg.paste(p, (0, 0), m); bg.save(C + "cover2.png")
subprocess.run([sys.executable, "scripts/cover_lay_one.py", C + "cover2.png", D + "01.jpg", "'전라도·여자 좋다' 박수에", "'욕' 박은 위근우", "“이게 폭력이라고|시X롬들아”", "640"], check=True)

for n, src, box in (("p2", "sg65", (60, 130, 1020, 850)), ("p3", "wi700", (0, 40, 1080, 850)), ("p4", "wi45", (0, 10, 1080, 820))):
    Image.open(C + src + ".png").crop(box).save(C + n + ".png")
b = dict(theme="light", box_w=1000, cap_max_h=880, sub_pos="below", kind="single", fit="contain", box_bg=[255, 255, 255])
P = [("p2", "영상: 서강대 방송국 SGBS / 연합뉴스TV", "12월 22일 서강대 학생총회, 대구 출신 학생의 자유발언", "“전라도 친구들,\n나 대구 사람인데 '너희가 좋다'”"),
     ("p3", "사진: 세바시 / 글: 위근우 인스타그램", "박수가 쏟아지자 칼럼니스트 위근우가 글을 올렸다", "“일방적 사랑 고백은\n'폭력'이 될 수 있음을”"),
     ("p4", "사진: 교보문고 / 글: 위근우 인스타그램", "학생 말고, 그 발언을 띄운 언론에는 욕까지 박았다", "“이게 '폭력'이라고\n시X롬들아”"),
     ("cap_ig", "위근우 인스타그램 화면(2026.12.27)", "답변할 기회를 뺏는 게 폭력이라더니", "정작 본인 글은\n'댓글 기능 제한'"),
     ("cap_2022", "위근우 인스타그램(2022.01.12)", "2022년엔 조롱 섞인 위문편지를 받은 군인에게", "위로는커녕\n이런 걸로 '삐쳤다'는 위근우"),
     ("cap_2023", "위근우 엑스(2023.08.15)", "이듬해 윤석열 당시 대통령 부친 별세 소식에는", "남의 부고에 '살' 날렸다던 사람이\n지금은 '사랑'을 가르치는 중")]
S = [dict(b, out=f"{D}0{i+2}.jpg", cap=C + c + ".png", src=r, sub=u, title=t) for i, (c, r, u, t) in enumerate(P)]
S[3]["box_bg"] = [37, 40, 47]; S[5]["box_bg"] = [0, 0, 0]
json.dump(S, open(D + "spec_light.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/video_cap_card.py", D + "spec_light.json"], check=True)
r = json.load(open(D + "react.json")); r[0]["out"] = D + "08.jpg"; json.dump(r, open(D + "react.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/react_light.py", D + "react.json"], check=True)
o = Image.new("RGB", (4 * 540, 2 * 675))
for i in range(8): o.paste(Image.open(f"{D}0{i+1}.jpg").resize((540, 675)), (i % 4 * 540, i // 4 * 675))
o.save(D + "all.jpg", quality=90)
