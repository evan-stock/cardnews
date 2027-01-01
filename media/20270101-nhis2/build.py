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
O("b1.jpg").save(C + "q_hq.png")
R = [("q_gam.png", 1000, "사진: 연합뉴스", "12월 29일 감사원이 공개한 건보공단의 8년", "직원 직급을 부풀려 적고\n인건비 '5,192억'을 더 씀"),
 ("q_docs.png", 1000, "자료: 감사원 감사보고서", "공단은 엑셀 실수라고 했는데, 담당자가 한 말은", "보수 수준을 올릴 수 있는\n'좋은 기회'라고 생각했다"),
 ("q_mute.png", 1000, "자료: 감사원 감사보고서", "2024년 들키자 기재부는 밖에 안 알려지게 하라고 했고", "공단은 노조 '입막음'을\n'정확하게' 해놨다고 답함"),
 ("q_hq.png", 1000, "사진: 히트뉴스", "그러고 넉 달 뒤, 위반 금액까지 확정됐는데", "직원들한테 성과급으로\n'510억'을 나눠 줌"),
 ("p4.png", 670, "출처: 직장인 커뮤니티 글", "그리고 2026년 감사 결과 발표 하루 전, 규정까지 바꿔서", "상여금을 '또' 올림\n그것도 1월분부터 '소급'해서"),
 ("p3.png", 920, "자료: 국민건강보험공단 보도참고자료(12.31)", "위반액은 12년에 나눠서 깎는 중인데, 사흘 뒤 낸 해명은", "기간 단축에도\n'최선'을 다하고 있습니다"),
 ("p7.png", 1000, "사진: 연합뉴스(2026.10.16 국정감사)", "이 일로 징계받은 사람은 직원 8명", "그럼 임원은?\n'단 한 명도' 없음"),
 ("g3.jpg", 1000, "사진: 의학신문(12.20 의사·치과의사 대회)", "그런데 이런 공단에 불법 병원을 잡으라고", "'수사권' 주는 법이\n국회 '본회의'만 남겨 둠")]
rows = [dict(theme="light", kind="single", fit="contain", box_w=w, cap_max_h=(950 if w < 1000 else 880), sub_pos="below", box_bg=[255] * 3, cap=C + n, src=s, sub=u, title=t, out=f"{D}{i+2:02d}.jpg") for i, (n, w, s, u, t) in enumerate(R)]
json.dump(rows, open(D + "spec_light.json", "w"), ensure_ascii=False, indent=1)
json.dump([dict(out=D + "10.jpg", sub="누리꾼 반응", title="", note="온라인 반응(2027.01.01)", items=["건보공단 이슈는 왜 기사도 안나오고 조용한건가요?", "보통 이런이슈에는 현직자들 등판해서 조목조목 반박해줘야하는데 놀랍게도 코빼기도 보이지 않고 죄다 버로우 중", "그냥 뭐 멀뚱멀뚱 보고만 있는거임?", "이거 동결이 아니라 환수 후 동결로 가야함", "와 이건 들고 일어나야되는거아닌가 또 묻힐거같네"])], open(D + "react.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/video_cap_card.py", D + "spec_light.json"], check=True)
subprocess.run([sys.executable, "scripts/react_light.py", D + "react.json"], check=True)
