"""20261230-nhis(건보공단 인건비 과다 집행) 안쪽 장. 저장소 맨 위에서 실행. 표지는 scripts/cover_lay_one.py, 막대는 chart.py."""
import json, subprocess, sys, os
from PIL import Image, ImageDraw
D = "media/20261230-nhis/"; C = D + "cand/"
def cap(n, out, lines, pad=26, x=0):
    a = Image.open(C + n).convert("RGB"); a = a.resize((a.width * 2, a.height * 2), Image.LANCZOS); d = ImageDraw.Draw(a)
    for x0, x1, y in lines: d.line((x0 * 2, y * 2, x1 * 2, y * 2), fill=(226, 32, 32), width=6)
    a = a.crop((x * 2, 0, a.width, a.height))
    z = Image.new("RGB", (a.width + pad * 2, a.height + pad * 2), (255, 255, 255)); z.paste(a, (pad, pad)); z.save(C + out)
cap("audit4.png", "p_docs.png", [(336, 694, 172)], x=66)
cap("audit5.png", "p_mute.png", [(88, 494, 188), (427, 746, 237), (24, 60, 236 + 49)])
PH = [("doc_o.jpg", (0, 0, 960, 624), "p_bai.png"), ("sed_o.jpg", (0, 0, 1120, 700), "p_desk.png"), ("hans.jpg", (0, 0, 600, 400), "p_hq.png")]
if os.path.exists(D + "photos.json"): PH += [tuple(x) for x in json.load(open(D + "photos.json"))]
for n, box, out in PH: Image.open(C + n).convert("RGB").crop(tuple(box)).save(C + out)
R = [("p_bai.png", "사진: 의협신문", "12월 29일 감사원이 공개한 건보공단 감사 결과", "8년간 정부 한도를 넘겨\n직원 인건비 '5,192억' 더 썼다"),
 ("p_desk.png", "사진: 연합뉴스(서울의 한 건보공단 지사)", "방법은 인건비 한도를 계산하는 엑셀이었다", "월급 적은 5·6급 직원 수를\n'4급' 칸에 넣어 한도 부풀리기"),
 ("p_chart.png", "자료: 감사원 감사보고서 표 8", "그렇게 생긴 여윳돈으로 해마다 월급을 올리면서", "초과액은 2016년 117억에서\n2023년 '1,320억'까지 불어남"),
 ("p_docs.png", "자료: 감사원 감사보고서", "몰랐던 것도 아니다. 2015년 내부 문서에 이미", "'추가 가용재원'이라고 적었고\n담당자는 \"좋은 기회\"라고 진술"),
 ("p_mute.png", "자료: 감사원 감사보고서", "2024년 결국 들켰는데, 그해 8월 기재부와 만난 자리", "노조 관리하라는 요구에\n공단은 '입막음' 해놨다고 답함"),
 ("p_hq.png", "사진: 국민건강보험공단", "그리고 12월, 위반 금액이 확정되고 보름 뒤", "성과급 '510억'을 지급했다\n규정보다 72억 많은 돈"),
 ("p_bill.png", "사진: 뉴스1(서울 종로구 건보공단 지사)", "8년간 더 쓴 5,192억 가운데", "건보료 등 보험 재정에서\n나간 돈만 '4,292억'"),
 ("p_left.png", "사진: 연합뉴스", "이걸 한 번에 안 깎고 12년에 나눠 깎기로 해서", "2035년까지 최대\n'7,717억'이 더 나갈 수 있다")]

rows = []
for i, (n, src, u, t) in enumerate(R):
    if not os.path.exists(C + n): print("사진 없음", n); continue
    rows.append(dict(kind="single", fit="contain", box_w=1000, cap_max_h=880, sub_pos="below", box_bg=[12, 12, 14] if n == "p_chart.png" else [255] * 3, cap=C + n, src=src, sub=u, title=t, out=f"{D}{i + 2:02d}.jpg"))
json.dump(rows, open(D + "spec4.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/video_cap_card.py", D + "spec4.json"], check=True)
r = json.load(open(D + "react.json")); r[0].update(kind="reactions", bg=D + "cand/cover_bg.jpg"); json.dump(r, open(D + "react.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/graphic_cards.py", D + "react.json"], check=True)
