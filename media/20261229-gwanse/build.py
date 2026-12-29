"""20261229-gwanse(관세사 수석 남편 부정행위 적발) 안쪽 장. 저장소 맨 위에서 실행. 표지는 scripts/cover_lay_one.py."""
import json, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
D = "media/20261229-gwanse/"; C = D + "cand/"
def cut(n, box, out): Image.open(C + n).convert("RGB").crop(box).save(C + out)
cut("jemin.jpg", (480, 1215, 1468, 1862), "p_room.png")      # 기술사 수험자대기실(워터마크 위까지)
cut("newsspace.jpg", (54, 1648, 1612, 2690), "p_corps.png")
cut("asiae.jpg", (638, 1262, 1562, 1848), "p_police.png")
cut("daejon.jpg", (62, 3376, 1660, 4420), "p_meet.png")
import cv2, numpy as np
def fill(n, boxes):  # 커서·수어 화면 지우기
    im = cv2.imread(C + n); m = np.zeros(im.shape[:2], np.uint8)
    for x0, y0, x1, y1 in boxes: m[y0:y1, x0:x1] = 255
    cv2.imwrite(C + "f_" + n, cv2.inpaint(im, m, 7, cv2.INPAINT_TELEA))
fill("v89.png", [(840, 402, 872, 440), (1036, 484, 1160, 667)]); fill("v46.png", [(838, 400, 872, 440), (487, 478, 940, 524)])
cut("f_v89.png", (400, 90, 1130, 545), "p_sick.png")
# 수험생 커뮤니티 글(SBS 보도 화면): 제목 + 의혹 문단
a = Image.open(C + "v37.png").convert("RGB").crop((168, 122, 972, 288)); b = Image.open(C + "f_v46.png").convert("RGB").crop((168, 118, 972, 522))
z = Image.new("RGB", (804, a.height + b.height + 50), (12, 12, 14)); z.paste(a, (0, 0)); z.paste(b, (0, a.height + 50))
ImageDraw.Draw(z).text((26, a.height + 8), "(중략)", font=ImageFont.truetype("assets/fonts/Pretendard-Medium.otf", 26), fill=(150, 150, 155))
z.resize((1608, z.height * 2), Image.LANCZOS).save(C + "p_post.png")
R = [("p_room.png", "사진: 연합뉴스(2026.11.24 한 국가자격시험장)", "화공안전기술사 시험을 보던 40대 남성", "AI '부정행위' 혐의로\n시험장에서 적발돼 퇴실"),
 ("p_corps.png", "사진: 연합뉴스 / 서울경찰청 광역수사단", "그런데 이 남성의 아내가", "올해 관세사 시험 '수석'\n역시 같은 혐의로 수사 중"),
 ("p_post.png", "SBS 8뉴스(12.25) 보도 화면 / 수험생 커뮤니티 글", "아내를 먼저 의심한 건 수험생들이었다", "'수석 인터뷰'도 없고\n축하연도 안 왔다는 말까지"),
 ("p_sick.png", "SBS 8뉴스(12.25) 보도 화면", "합격하면 6개월간 받아야 하는 실무 수습도", "'질병' 때문이라며 연기 신청\n경찰이 그 서류를 확보했다"),
 ("p_police.png", "사진: 연합뉴스", "여기에 12월 28일 남편 적발까지 알려지면서", "이제 경찰이 보는 건\n부부의 '공모' 가능성"),
 ("p_meet.png", "사진: 연합뉴스(2026.11.16 시험 부정행위 관계부처 회의)", "국가자격시험 528종 전수조사, 전원이 의심자는 아니지만", "검증 대상만 '8,901명'\n결과는 내년 1월에 나온다")]
json.dump([dict(theme="light", kind="single", fit="contain", box_w=1000, cap_max_h=880, sub_pos="below", box_bg=[255] * 3, cap=C + n, src=s, sub=u, title=t, out=f"{D}{i + 2:02d}.jpg") for i, (n, s, u, t) in enumerate(R)], open(D + "spec_light.json", "w"), ensure_ascii=False, indent=1)
json.dump([dict(out=D + "08.jpg", sub="누리꾼 반응", title="", note="온라인 커뮤니티 반응(2026.12.29)", items=["부부가 아주 쌍으로", "에휴 천생연분이네", "그냥 가만히들 있지 왤케 티를 내서 알아서 걸리냐 ㅋㅋㅋㅋㅋ", "지 수준에 맞춰서 적당히 해야지 뭐 걸리는 애들은 다 수석이여", "좀 낮고 변별력 없는 공무원이나 토익 기타등등은 얼마나 많이 했을까....."])], open(D + "react.json", "w"), ensure_ascii=False, indent=1)
for a in (["scripts/video_cap_card.py", D + "spec_light.json"], ["scripts/react_light.py", D + "react.json"]): subprocess.run([sys.executable] + a, check=True)
