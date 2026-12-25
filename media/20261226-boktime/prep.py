"""자료 자르기·표지 화질 개선·7장 막대 그래픽·원고. 저장소 루트에서 실행. /tmp/rg.pth = realesr-general-x4v3"""
import json, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
D = "media/20261226-boktime/"; C = D + "cand/"
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
o = lambda n: Image.open(f"{C}raw_{n}.jpg").convert("RGB")
# 표지: 4:5로 자르고 4배 확대본과 섞음
g = o("gov").crop((180, 0, 787, 759)); g.save("/tmp/g.png")
subprocess.run([sys.executable, "scripts/cover_upscale.py", "/tmp/rg.pth", "/tmp/g.png", "/tmp/g4.png"], check=True)
S = (1080, 1350)
Image.blend(g.resize(S, Image.LANCZOS), Image.open("/tmp/g4.png").convert("RGB").resize(S, Image.LANCZOS), .6).save(C + "cover_bg.png")
for n, b in dict(sejong=(0, 90, 1490, 690), rally=(0, 0, 1128, 700), money=(0, 60, 1136, 740), basket=(0, 0, 1137, 645), rogoff=(150, 10, 960, 474), blue=(160, 60, 950, 560)).items():
    o(n).crop(b).save(f"{C}{n}.png")
# 7장 막대
W, H = 1000, 600
im = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(im)
d.text((44, 34), "연평균 물가상승률 (1973~88년)", font=F("SemiBold", 30), fill=(90, 92, 98))
y = 100
for lab, rows, col in (("중앙은행 독립성 낮은 편", (("이탈리아", 12.5), ("뉴질랜드", 12.2)), (190, 192, 198)), ("독립성 가장 높음", (("독일", 3.4), ("스위스", 3.1)), (255, 216, 77))):
    d.text((44, y), lab, font=F("ExtraBold", 32), fill=(24, 24, 28)); y += 58
    for n, v in rows:
        d.text((44, y + 32), n, font=F("SemiBold", 34), fill=(24, 24, 28), anchor="lm")
        x1 = 210 + round(v * 47); d.rounded_rectangle((210, y + 4, x1, y + 60), 8, fill=col)
        d.text((x1 + 18, y + 32), f"{v}%", font=F("Black", 42), fill=(24, 24, 28), anchor="lm"); y += 76
    y += 32
im.save(C + "bars.png")
R = [("sejong", "사진: Minseong Kim(CC BY-SA 4.0)", "정부가 23일 발표한 2차 공공기관 이전 계획", "한국은행 새 주소로\n'세종시'가 적혔다", ""),
 ("rally", "사진: 연합뉴스(2026.12.21)", "멀어서가 아니다. 반대하는 쪽이 걱정하는 건", "정부가 “가라” 하면 가는 은행\n'금리'도 그럴까 봐", ""),
 ("money", "사진: 사진공동취재단(2023.1.16 설 자금 방출)", "만약 금리를 정치가 정한다면", "선거 앞두고 '돈'을\n풀고 싶어질 수 있다", "당장은 경기가 살아나 보이니까"),
 ("basket", "사진: 연합뉴스(2022.7.17)", "문제는 사람들도 그걸 다 안다는 것", "“어차피 또 풀겠지”\n안 믿으면 '물가'만 뛴다", "밤만 되면 깨지는 다이어트 결심처럼, 약속할 때와\n지킬 때 마음이 달라지는 것. 이게 “시간비일관성”이다"),
 ("rogoff", "사진: 한국은행 제공(2026.11.12)", "그래서 로고프 하버드대 교수가 낸 답", "물가 상승을 '더 싫어하는'\n사람에게 금리를 맡기자", "정치와 떨어진 “독립된 중앙은행”이 필요하다는 이유"),
 ("bars", "자료: 알레시나·서머스 논문(1993)", "실제로 16개 나라를 비교해 봤더니", "독립성이 높은 나라일수록\n'물가'가 덜 올랐다", "성장률·실업률에서는 뚜렷한 차이가 없었다"),
 ("blue", "사진: 뉴스1 / 이재명 대통령 엑스(2026.12.20)", "하지만 대통령 생각은 다르다", "'세종'에 있다고 독립적으로\n일 못 하는 건 아니다", "정부는 균형발전에 예외가 없다는 입장이다.\n실제로 옮기려면 국회가 한국은행법을 고쳐야 한다")]
json.dump([dict(theme="light", kind="single", fit="contain", box_w=1000, cap_max_h=700, title_size=60, cap=f"{C}{c}.png", src=s, sub=b, title=t, out=f"{D}{i:02d}.jpg", **({"body": x} if x else {})) for i, (c, s, b, t, x) in enumerate(R, 2)], open(D + "spec_light.json", "w"), ensure_ascii=False, indent=1)
json.dump([dict(out=D + "09.jpg", sub="누리꾼 반응", title="", note="온라인 커뮤니티 반응(2026.12.21~24)", items=[
 "중앙은행을 왜 굳이 세종으로 보내는거야\n서울에 있어야 하지 않나",
 "행정부 한마디에 깨갱하며 이전해야 하는 중앙은행이 독립성이 있다고 누가 믿어줄 것인가",
 "애초에 독립적으로 분리되어 있는 기관을 지 마음대로 이래라 저래라 하는 게 문제지",
 "한은이 제일 경제랑 관련된 곳인데 그걸 이전시키면서 경제수도 서울 육성은 도대체 뭔 논리냐…"])], open(D + "react.json", "w"), ensure_ascii=False, indent=1)
