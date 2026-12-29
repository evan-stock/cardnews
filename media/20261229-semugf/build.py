"""20261229-semugf 재료(표지 배경, 수기 캡처, 수법 그래픽)와 원고. 저장소 맨 위에서 실행."""
import json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
D = "media/20261229-semugf/"; C = D + "cand/"
INK, GR, YE = (20, 20, 24), (120, 122, 128), (255, 216, 77)
# 표지: 화질 올린 사진 + 인물 누끼·그림자
from rembg import remove, new_session
k = 1195 / 786
up = Image.open(C + "f_up.png").convert("RGB"); w, h = round(770 * k), 1195
up = up.resize((w, h), Image.LANCZOS)
raw = Image.open(C + "f_crop.png").convert("RGB").resize((w, h), Image.LANCZOS)
im = Image.blend(raw, up, .5)
m = remove(im, session=new_session("isnet-general-use"), only_mask=True).convert("L").filter(ImageFilter.GaussianBlur(1.2))
m.paste(0, (0, 0, w, 88))
bgd = ImageEnhance.Brightness(im.filter(ImageFilter.GaussianBlur(9))).enhance(.8)
sh = Image.new("L", im.size, 0); sh.paste(m.point(lambda v: int(v * .75)), (18, 14)); sh = sh.filter(ImageFilter.GaussianBlur(22))
o = Image.composite(Image.new("RGB", im.size), bgd, sh); o = Image.composite(im, o, m)
cv = Image.new("RGB", (1080, 1350), (10, 10, 12)); fade = Image.new("L", (1, h), 255)
for y in range(h - 120, h): fade.putpixel((0, y), int(255 * (h - y) / 120))
cv.paste(o.crop((0, 0, 1080, h)), (0, 0), fade.resize((1080, h))); cv.save(C + "cover_bg.png")
# 합격 수기: 글 부분만
a = Image.open(C + "sugi_raw.jpg").convert("RGB").crop((70, 772, 830, 1118))
z = Image.new("RGB", (800, 390), "white"); z.paste(a, (20, 22)); z = z.resize((1600, 780), Image.LANCZOS)
ImageDraw.Draw(z).rectangle((1440, 690, 1600, 780), fill='white'); ImageDraw.Draw(z).line((102, 482, 706, 482), fill=(226, 32, 32), width=9); z.save(C + "g_sugi.png")
# 수법 5단계
im = Image.new("RGB", (1300, 960), "white"); d = ImageDraw.Draw(im)
S = [("수정테이프", "안에 숨긴 초소형 카메라로 문제 촬영"), ("개조한 계산기", "버튼을 누르면 사진 전송 시작"), ("복대 속 스마트폰", "집에 있는 노트북으로 중계"),
     ("집 노트북", "생성형 AI가 문제 풀이"), ("초소형 모니터", "시험장에서 정답 확인")]
for i, (t, b) in enumerate(S):
    y = 44 + i * 178
    if i < 4: d.line((120, y + 70, 120, y + 248), fill=(222, 223, 228), width=8)
    d.ellipse((65, y + 15, 175, y + 125), fill=YE); d.text((120, y + 70), str(i + 1), font=F("Black", 60), fill=INK, anchor="mm")
    d.text((230, y + 4), t, font=F("Black", 66), fill=INK); d.text((230, y + 88), b, font=F("Medium", 46), fill=(80, 82, 88))
im.save(C + "g_how.png")
# 워터마크 잘라낸 보도사진
def cut(n, box, out): Image.open(C + n).convert("RGB").crop(box).save(C + out, quality=95)
cut("walk.jpg", (0, 0, 1200, 815), "p_walk.jpg"); cut("front.jpg", (0, 0, 1200, 780), "p_front.jpg"); cut("nts.jpg", (0, 0, 640, 352), "p_nts.jpg")
R = [("p_walk.jpg", "사진: 연합뉴스(2026.12.03 세무냥이 법원 출석)", "12월 29일 오전, 경찰이 서울 중랑구로 향했다", "세무냥이 여친 집 압수수색\n영장엔 '공범'으로 적혔다"),
 ("g_sugi.png", "세무냥이 합격 수기 캡처", "세무냥이가 합격 수기에 직접 쓴 그날", "합격 화면 보던 여자친구는\n'울었습니다'"),
 ("p_front.jpg", "사진: 연합뉴스(2026.11.17 경찰 출석)", "그런데 자수 이틀 뒤, “공범이 있느냐”는 질문에는", "답 없이 들어간 세무냥이\n조사에선 '공범 없다'고 진술"),
 ("g_how.png", "연합뉴스·중앙일보 보도 내용 재구성", "시험장과 집을 이은 커닝 수법을 보면", "카메라부터 집 노트북까지\n이걸 정말 '혼자' 다 했을까"),
 ("chief.jpg", "사진: 뉴시스 / 고범석 서울경찰청장", "12월 28일 기자간담회, 수법 재연은 성공했다면서도", "서울청장 '공범 배제 안 해'\n다음 날 29일 여친 압수수색"),
 ("court.jpg", "사진: 뉴스1(2026.12.03 법원 출석)", "앞서 경찰은 부서진 기기를 근거로 구속하려 했는데", "법원은 '증거인멸' 우려가\n크지 않다며 영장 기각"),
 ("p_nts.jpg", "사진: 뉴시스", "국세청은 합격을 취소하고 5년간 응시를 막았다", "수석 자리는 날아갔지만\n'여친' 수사는 이제 시작")]
json.dump([dict(theme="light", kind="single", fit="contain", box_w=1000, cap_max_h=880, sub_pos="below", box_bg=[255] * 3, cap=C + n, src=s, sub=u, title=t, out=f"{D}{i + 2:02d}.jpg") for i, (n, s, u, t) in enumerate(R)], open(D + "spec_light.json", "w"), ensure_ascii=False, indent=1)
json.dump([dict(out=D + "09.jpg", sub="누리꾼 반응", title="", note="네이버 뉴스 댓글(2026.12.29)", items=["공범이 있을거란 추측은 나왔는데 여친일줄이야..;;", "ㅋㅋㅋㅋㅋㅋ오 슬슬 꼬이겠네?", "저게 왜 기각이냐 판사야?", "구라깐거여?", "이건 진짜 사랑이다"])], open(D + "react.json", "w"), ensure_ascii=False, indent=1)
