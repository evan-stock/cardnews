"""경북대 총회 당일 에타 반응: 표지(제미나이 AI) + 6번 흰 배경 가벼운 소재 틀. 저장소 맨 위에서 실행."""
import json, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFilter
M = "media/20261228-knulive/"; C = M + "cand/"
def o(n): return Image.open(C + n + ".png").convert("RGB")
# 캡처 다듬기: 마우스 흔적 지우기, 발언 학생 얼굴 흐리게
s0 = o("s0"); d = ImageDraw.Draw(s0); d.rectangle((1475, 0, 1568, 1476), fill="white")
box = (655, 960, 875, 1185); f = s0.crop(box).resize((13, 13), Image.BILINEAR).resize((220, 225), Image.BILINEAR)
m = Image.new("L", (220, 225), 0); ImageDraw.Draw(m).ellipse((8, 8, 212, 217), fill=255); s0.paste(f, box[:2], m.filter(ImageFilter.GaussianBlur(5))); s0.save(C + "c0.png")
s12 = o("s12"); s12.crop((0, 0, 1568, 1476)).save(C + "c12.png")
s12 = Image.open(C + "c12.png"); ImageDraw.Draw(s12).rectangle((1480, 620, 1568, 845), fill="white"); s12.save(C + "c12.png")
for k in ("s1", "s2", "s3", "s4", "s5", "s10"): o(k).save(C + "c" + k[1:] + ".png")
for k in ("0", "1", "2", "3", "10", "12"):  # 캡처 아래 흰 여백
    im = Image.open(C + "c" + k + ".png"); n = Image.new("RGB", (im.width, im.height + 60), "white"); n.paste(im, (0, 0)); n.save(C + "c" + k + ".png")
E = "에브리타임 게시글"
rows = [("02", "c0", 900, "에브리타임 게시글 / 매일신문 중계 화면", "부산대생이 보다가\n'무섭다'고 할 정도"),
("03", "c1", 690, E, "총회 선배 전남대도\n'떠는 놈' 없다고 인정"),
("04", "c5", 940, E, "개회 기준 2천 명을\n'50분' 만에 채움ㄷㄷ"),
("05", "c2", 660, E, "사람이 너무 와서\n'자리' 넓히는 중"),
("06", "c3", 900, E + "(합성 이미지)", "펜스 밀고 밀다가\n'판문점' 도착ㅋㅋ"),
("07", "c4", 840, E + "(합성 이미지)", "멈출 생각이 없음\n다음 역은 '평양'"),
("08", "c10", 650, E, "운동장이 꽉 차니까\n'옥상'까지 올라감"),
("09", "c12", 900, E, "건대생은 핫팩 들고 와\n'115개' 돌리고 감")]
json.dump([dict(theme="light", kind="single", fit="contain", box_w=w, cap_max_h=960, box_bg=[255, 255, 255], cap=C + n + ".png", src=s, sub="", title=t, out=M + k + ".jpg") for k, n, w, s, t in rows], open(M + "spec_light.json", "w"), ensure_ascii=False, indent=1)
json.dump([dict(sub="누리꾼 반응", items=["전국 사람들이 외치네,\n저 대학교는 뭘까?", "경북대 = 한국대학의 호날두면 개추 ㅋㅋ", "라팍을 대관했었어야..했다", "판문점 ㅋㅋㅋㅋㅋㅋ", "에타의 주인..."], title="", note="인스타그램 댓글 반응(2026.12.28)", out=M + "10.jpg")], open(M + "react.json", "w"), ensure_ascii=False, indent=1)
for a in (["scripts/video_cap_card.py", M + "spec_light.json"], ["scripts/react_light.py", M + "react.json"]): subprocess.run([sys.executable] + a, check=True)
if os.path.exists(C + "cover_bg.png"):
    subprocess.run([sys.executable, "scripts/cover_lay_one.py", C + "cover_bg.png", M + "01.jpg", "전국 에타 '뒤집은'", "'경북대' 총회 근황", "“근데 어디까지 옮김?”", "868"], check=True)
