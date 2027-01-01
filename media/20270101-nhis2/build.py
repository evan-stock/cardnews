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
O("g1.jpg").save(C + "p8.png"); O("g3.jpg").save(C + "p9.png")
R = [("사진: 머니투데이(건보공단 종로지사)", "감사원이 12월 29일 공개한 건보공단 감사 결과", "정부 한도를 넘겨 쓴 인건비가\n8년간 무려 '5,192억'"),
 ("자료: 국민건강보험공단 보도참고자료(12.31)", "그러자 이틀 뒤 공단이 낸 해명자료", "1,443억 중 '577억'은 깎았고\n'최선'을 다하는 중이라고 함"),
 ("출처: 직장인 커뮤니티 글", "그런데 직장인 커뮤니티에 이런 글이 올라왔다", "이 와중에 건보공단이\n월급을 '또' 올렸다는 것"),
 ("자료: 국민건강보험공단 보수규정", "공단 규정을 찾아보니 사실, 그것도 1월분부터 소급", "감사 결과 발표 '하루 전'에\n상여금 18%를 '20%'로 올렸다"),
 ("사진: 매일노동뉴스(2026년 2월)", "심지어 공단 노조는 감사원을 향해", "감사권은 '무소불위' 아니라며\n소급 제재 '중단'하라고 요구"),
 ("사진: 연합뉴스(2026.10.16 국정감사)", "그럼 책임은 누가 졌을까, 10월 국감에서 나온 답", "징계받은 직원은 '8명'\n임원은 단 한 명도 '없음'"),
 ("사진: 의학신문", "해명 하루 전엔 의료정책 단체가 움직였다", "공단 이사장 포함 '21명'을\n'배임' 등 혐의로 고발"),
 ("사진: 의학신문(12.20 의사·치과의사 대회)", "그런데 이런 공단에 불법 병원 수사권을 주는 법이", "법사위를 '통과'해서\n'본회의'만 남겨 두고 있다")]
rows = [dict(theme="light", kind="single", fit="contain", box_w=(670 if i == 2 else 920 if i == 1 else 1000), cap_max_h=(950 if i in (1, 2) else 880), sub_pos="below", box_bg=[255] * 3, cap=f"{C}p{i+2}.png", src=s, sub=u, title=t, out=f"{D}{i+2:02d}.jpg") for i, (s, u, t) in enumerate(R)]
json.dump(rows, open(D + "spec_light.json", "w"), ensure_ascii=False, indent=1)
json.dump([dict(out=D + "10.jpg", sub="누리꾼 반응", title="", note="온라인 커뮤니티 반응(2027.01.01)", items=["이미 실컷 도둑질로 오른 임금에서 올해도 쳐올림 ㅋㅋㅋ", "슈킹 규모가 너무 커 염치가 있으면 빨리 뱉어내야", "이거 동결이 아니라 환수 후 동결로 가야함", "울회사는 기재부가 정해준 파이내에서 쪼개고 쪼갠다고 머리싸매고 싸우는데 저기는 파이를 막 만들어내노", "와 이건 들고 일어나야되는거아닌가 또 묻힐거같네"])], open(D + "react.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/video_cap_card.py", D + "spec_light.json"], check=True)
subprocess.run([sys.executable, "scripts/react_light.py", D + "react.json"], check=True)
