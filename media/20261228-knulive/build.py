"""경북대 총회 당일 에타 반응: 표지(제미나이 AI) + 6번 흰 배경 가벼운 소재 틀. 저장소 맨 위에서 실행."""
import json, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFilter
M = "media/20261228-knulive/"; C = M + "cand/"
def o(n): return Image.open(C + n + ".png").convert("RGB")
# 캡처 다듬기: 마우스 흔적 지우기, 발언 학생 얼굴 흐리게
if os.path.exists(C + "s0.png"):  # 원본(얼굴 노출)은 저장소에 두지 않음. 없으면 이미 가린 c0.png 사용
    s0 = o("s0"); d = ImageDraw.Draw(s0); d.rectangle((1475, 0, 1568, 1476), fill="white")
    box = (655, 960, 875, 1185); f = s0.crop(box).resize((13, 13), Image.BILINEAR).resize((220, 225), Image.BILINEAR)
    m = Image.new("L", (220, 225), 0); ImageDraw.Draw(m).ellipse((8, 8, 212, 217), fill=255); s0.paste(f, box[:2], m.filter(ImageFilter.GaussianBlur(5))); s0.save(C + "c0.png")
    n = Image.new("RGB", (s0.width, s0.height + 60), "white"); n.paste(s0, (0, 0)); n.save(C + "c0.png")
s12 = o("s12"); s12.crop((0, 0, 1568, 1476)).save(C + "c12.png")
s12 = Image.open(C + "c12.png"); ImageDraw.Draw(s12).rectangle((1480, 620, 1568, 845), fill="white"); s12.save(C + "c12.png")
s19 = o("s19"); ImageDraw.Draw(s19).rectangle((1475, 0, 1568, s19.height), fill="white"); s19.save(C + "c19.png")
for k in ("s1", "s2", "s3", "s4", "s5", "s10", "s11", "s14", "s15", "s16", "s18"): o(k).save(C + "c" + k[1:] + ".png")
for k in ("1", "2", "3", "10", "11", "12", "14", "15", "18", "19"):  # 캡처 아래 흰 여백
    im = Image.open(C + "c" + k + ".png"); n = Image.new("RGB", (im.width, im.height + 60), "white"); n.paste(im, (0, 0)); n.save(C + "c" + k + ".png")
E = "에브리타임 게시글"
SYN = E + "(합성 이미지)"
# (캡처, 폭, 출처, 자막) 자막은 캡처만으로 뜻이 안 통하는 장에만
rows = [("c3", 1000, SYN, ""), ("c4", 1000, SYN, ""),
("m_kakao", 1000, "경북대 졸업생 단톡방", "후배 교통비 내주려고\n'티켓팅' 중인 졸업생들"),
("m_taxi", 1000, "에브리타임 댓글", ""), ("c5", 940, E, "개회 기준 2천 명을\n'50분' 만에 채움ㄷㄷ"), ("c10", 1000, E, ""),
("m_mbc", 1000, E, "경북대 온 MBC 차\n빨간 '보호색' 두름ㅋㅋ"), ("c1", 1000, E, ""),
("m_eomuk", 1000, "매일신문 중계 화면", "\"뜨끈한 '어묵' 무러 나왔습니까?\n기득권 지키러 나왔습니까?\""),
("m_team", 1000, E, ""), ("c15", 1000, E, ""), ("c16", 1000, "에브리타임 댓글", ""), ("c19", 1000, E, "")]
def bw(n, w, t):  # 로고를 안 덮게 캡처 높이를 960 이하로
    i = Image.open(C + n + ".png"); return min(w, int((700 if t else 960) * i.width / i.height))
json.dump([dict(theme="light", kind="single", fit="contain", box_w=bw(n, w, t), cap_max_h=1010, box_bg=[255, 255, 255], cap=C + n + ".png", src=s, sub="", title=t, out=M + f"{k:02d}.jpg") for k, (n, w, s, t) in enumerate(rows, 2)], open(M + "spec_light.json", "w"), ensure_ascii=False, indent=1)
json.dump([dict(sub="누리꾼 반응", items=["참석 한 사람보다 못 나온 사람들\n사연이 더 궁금함ㅋㅋㅋㅋㅋㅋ", "고려대학생은 대학생아이가?\n니도 퍼뜩 가라", "난 큰경기20이라 큰무대 발표만해 ㅋㅋㅋㅋㅋ", "보호색 ㅋㅋㅋㅋㅋㅋ", "팩폭의 매콤함은 역시 경북대ㅋㅋ"], title="", note="온라인 커뮤니티 반응", out=M + "15.jpg")], open(M + "react.json", "w"), ensure_ascii=False, indent=1)
for a in (["scripts/video_cap_card.py", M + "spec_light.json"], ["scripts/react_light.py", M + "react.json"]): subprocess.run([sys.executable] + a, check=True)
if os.path.exists(C + "cover_bg.png"):
    subprocess.run([sys.executable, "scripts/cover_lay_one.py", C + "cover_bg.png", M + "01.jpg", "전국 에타 '뒤집은'", "'경북대' 총회 근황", "“근데 어디까지 옮김?”", "868"], check=True)
