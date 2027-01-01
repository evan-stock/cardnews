"""20270101-nhis2 안쪽 장. 저장소 맨 위에서 실행. 표지는 cover_bg.py + scripts/cover_lay_one.py."""
import json, subprocess, sys
from PIL import Image, ImageDraw
D = "media/20270101-nhis2/"; C = D + "cand/"
O = lambda n: Image.open(C + n).convert("RGB")
RED = (226, 32, 32)
LINES = [(300, 196, 962, 196), (502, 237, 582, 237)]
O("k7.avif").save(C + "p2.png")
a = O("doc.webp"); d = ImageDraw.Draw(a); t, b = a.crop((40, 60, 1040, 425)), a.crop((40, 675, 1040, 1095))
d = ImageDraw.Draw(b); 
for l in LINES: d.line(l, fill=RED, width=4)
z = Image.new("RGB", (1000, t.height + b.height + 20), (255, 255, 255)); z.paste(t, (0, 0)); z.paste(b, (0, t.height + 20)); z.save(C + "p3.png")
a = O("raise.webp"); d = ImageDraw.Draw(a); d.rectangle((340, 32, 480, 76), fill=(255, 255, 255)); d.ellipse((753, 882, 876, 1018), fill=(255, 255, 255)); d.rectangle((300, 32, 345, 76), fill=(255, 255, 255))
d.rectangle((0, 0, 900, 30), fill=(255, 255, 255)); d.rectangle((0, 0, 135, 76), fill=(255, 255, 255)); d.rectangle((753, 865, 900, 1044), fill=(255, 255, 255)); h = a.crop((138, 34, 310, 76)); d.rectangle((0, 0, 900, 78), fill=(255, 255, 255)); a.paste(h, (44, 50)); z = Image.new("RGB", (860, 1060), (255, 255, 255)); z.paste(a.crop((20, 20, 880, 1044)), (0, 0)); z.save(C + "p4.png")
x, y = O("law23.jpg").crop((40, 285, 985, 505)), O("lawbu.jpg").crop((40, 100, 985, 425))
z = Image.new("RGB", (945 + 40, x.height + y.height + 70), (255, 255, 255)); z.paste(x, (20, 15)); z.paste(y, (20, x.height + 50))
ImageDraw.Draw(z).line((20, x.height + 32, 965, x.height + 32), fill=(215, 215, 215), width=2)
for l in [(447, 147, 708, 147), (622, 547, 860, 547)]: ImageDraw.Draw(z).line(l, fill=RED, width=5)
z.save(C + "p5.png")
a = O("n1.jpg"); a.crop((0, 0, 1280, 815)).save(C + "p6.png")
a = O("k1.jpg"); a.crop((0, 0, 1200, 700)).save(C + "p7.png")
O("b2.jpg").crop((0, 60, 1200, 840)).save(C + "q_hq.png")
R = [("p2.png", 1000, "사진: 머니투데이 / 1인당은 직원 1만 6,232명으로 나눈 평균", "건보공단이 직원 직급을 부풀려 적고 8년간", "인건비 '5,192억'을 더 씀\n직원 한 명당 '3,200만 원'꼴"),
 ("q_hq.png", 1000, "사진: 병원신문 / 2026년 직장인 평균 월 16만 699원 기준", "그중 건보료 등 보험 재정에서 나간 돈만 4,292억", "직장인 '22만 명'이\n'1년 내내' 낸 건보료만큼임"),
 ("q_docs.png", 1000, "자료: 감사원 감사보고서", "공단은 엑셀 실수라고 했지만, 2015년 내부 문서엔 이미", "'추가 가용재원'이라고 적혀 있음\n담당자는 \"좋은 기회\"라고 진술"),
 ("q_mute.png", 1000, "자료: 감사원 감사보고서", "2024년 들키고 나서 소문 안 나게 하라는 기재부 말에", "공단이 한 대답\n노조 '입막음' 정확하게 해놨다"),
 ("p3.png", 920, "자료: 국민건강보험공단 보도참고자료(12.31)", "그러고 깎기로 한 돈은 1,443억뿐, 그것도 12년에 나눠서", "3년 동안 깎은 돈 '577억'\n이게 '최선'을 다하는 중이라고 함"),
 ("q_gam.png", 1000, "사진: 연합뉴스 / 감사원 추산, 2035년까지", "천천히 깎는 12년 동안 더 나갈 수 있는 돈 7,717억", "이미 쓴 돈이랑 합치면\n최대 '1조 2,909억'"),
 ("p4.png", 670, "출처: 직장인 커뮤니티 글", "이 와중에 올라온 글, 공단 규정을 찾아보니 진짜였다", "감사 결과 나오기 '하루 전'\n상여금 18%를 '20%'로 올림"),
 ("p7.png", 1000, "사진: 연합뉴스(2026.10.16 국정감사)", "그래서 이 일로 징계받은 사람은", "직원 '8명'이 전부\n임원은 '0명'")]
rows = [dict(theme="light", kind="single", fit="contain", box_w=w, cap_max_h=(950 if w < 1000 else 880), sub_pos="below", box_bg=[255] * 3, cap=C + n, src=s, sub=u, title=t, out=f"{D}{i+2:02d}.jpg") for i, (n, w, s, u, t) in enumerate(R)]
json.dump(rows, open(D + "spec_light.json", "w"), ensure_ascii=False, indent=1)
json.dump([dict(out=D + "10.jpg", sub="누리꾼 반응", title="", note="온라인 커뮤니티 반응(2027.01.01)", items=["이미 실컷 도둑질로 오른 임금에서 올해도 쳐올림 ㅋㅋㅋ", "슈킹 규모가 너무 커 염치가 있으면 빨리 뱉어내야", "이거 동결이 아니라 환수 후 동결로 가야함", "울회사는 기재부가 정해준 파이내에서 쪼개고 쪼갠다고 머리싸매고 싸우는데 저기는 파이를 막 만들어내노", "와 이건 들고 일어나야되는거아닌가 또 묻힐거같네"])], open(D + "react.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/video_cap_card.py", D + "spec_light.json"], check=True)
subprocess.run([sys.executable, "scripts/react_light.py", D + "react.json"], check=True)
