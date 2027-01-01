"""20270101-nhis2 2차안: 흰 바탕에 한 줄씩 쉬운 말로 설명(사용자 참고 게시물 방식). 표지는 그대로."""
import json, re, subprocess, sys
sys.path.insert(0, "scripts")
from PIL import Image, ImageDraw
from xpost_cards import W, H, YE, F
from video_cap_card import logo
D = "media/20270101-nhis2/"; X = 84
CARDS = {2: ("건보공단 사태, 쉽게 설명하면", ["직원들 직급을 부풀려 적어서\n인건비 '5,192억'을 더 씀", "직원 한 명당\n'3,200만 원'꼴", "그중 '4,292억'이\n건보료 같은 보험 재정에서 나감", "들킨 뒤 깎기로 한 돈은\n'1,443억'뿐"], "자료: 감사원(2026.12.29) · 한 명당 금액은 직원 1만 6,232명으로 나눈 값"),
 3: ("근데 이게 끝이 아님", ["그 1,443억도 한 번에 안 깎고\n'12년'에 나눠서 깎는 중", "그동안 부풀린 인건비 한도가 남아서\n최대 '7,717억'이 더 나갈 수 있음", "이미 쓴 돈이랑 합치면\n최대 '1조 2,909억'"], "자료: 감사원(2026.12.29) · 2035년까지 추산"),
 4: ("더 어이없는 건", ["2024년 위반액 확정 보름 뒤\n성과급 '510억'을 나눠 줌", "2026년, 감사 결과 나오기 전날\n상여금을 18%에서 '20%'로 올림", "그것도 1월분부터\n'소급'해서 줌", "징계받은 직원은 8명\n임원은 '0명'"], "자료: 감사원, 건보공단 보수규정, 2026년 10월 국정감사")}
for n, (head, groups, note) in CARDS.items():
    im = Image.new("RGB", (W, H), (247, 246, 242)); d = ImageDraw.Draw(im)
    f, fh, fn = F("Black", 58), F("SemiBold", 40), F("Medium", 24); LH, GAP = 80, 62
    total = 56 + 56 + sum(LH * (g.count("\n") + 1) for g in groups) + GAP * (len(groups) - 1)
    y = round(620 - total / 2); d.text((X, y), head, font=fh, fill=(90, 92, 98)); y += 112
    for g in groups:
        for ln in g.split("\n"):
            x = X
            for i, s in enumerate(re.split("'", ln)):
                w = d.textlength(s, font=f)
                if i % 2: d.rectangle((x - 4, y + 40, x + w + 4, y + 74), fill=YE)
                d.text((x, y), s, font=f, fill=(24, 24, 28)); x += w
            assert x < W - 60, (n, ln, x)
            y += LH
        y += GAP
    d.text((X, 1172), note, font=fn, fill=(140, 142, 148))
    logo(im, 0, H - 78, 40, center=True, dark=True); im.save(f"{D}{n:02d}.jpg", quality=92)
r = json.load(open(D + "v1/spec_light.json"))[1]
r.update(sub="그래서 공단이 내놓은 해명", title="지금까지 깎은 돈은 '577억'\n'최선'을 다하는 중이라고 함", out=D + "05.jpg")
json.dump([r], open(D + "spec_light.json", "w"), ensure_ascii=False, indent=1)
q = json.load(open(D + "v1/react.json")); q[0]["out"] = D + "06.jpg"
json.dump(q, open(D + "react.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/video_cap_card.py", D + "spec_light.json"], check=True)
subprocess.run([sys.executable, "scripts/react_light.py", D + "react.json"], check=True)
