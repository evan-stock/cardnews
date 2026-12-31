"""2~10장: 6번 흰 배경 틀. 원본 영상 장면 + 우리 한국어 정보 띠(날짜·근거·확률) + 말 자막. 저장소 맨 위에서 실행: python build.py <원본영상>"""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, "scripts")
import numpy as np
from PIL import Image, ImageDraw
import video_cap_card as v
from xpost_cards import F
D = "media/20270101-ai2027/"; SRC = sys.argv[1]
CR = "영상: Kevin Xu(알파AI) / 클로드 제작, 2026.12.27"
BW, VH, PH = 1000, 500, 170; X = 40
RED, NAVY, YE = (214, 10, 30), (10, 16, 40), (255, 216, 77)
def fit(d, t, w, s, mx):
    while d.textlength(t, font=F(w, s)) > mx: s -= 1
    return F(w, s)
def panel(date, kick, head, basis, label, num):
    p = Image.new("RGB", (BW, PH), NAVY); d = ImageDraw.Draw(p)
    d.rectangle((0, 0, 180, PH), fill=RED); d.rectangle((BW - 210, 0, BW, PH), fill=(250, 250, 248))
    a, b = date; mx = BW - 210 - 208 - 16
    d.text((90, 52), a, font=F("Black", 42), fill="white", anchor="mm"); d.text((90, 112), b, font=F("Black", 58), fill="white", anchor="mm")
    d.text((208, 36), kick, font=F("ExtraBold", 27), fill=YE, anchor="lm")
    d.text((208, 85), head, font=fit(d, head, "Black", 44, mx), fill="white", anchor="lm")
    d.text((208, 134), basis, font=fit(d, basis, "SemiBold", 29, mx), fill=(200, 206, 222), anchor="lm")
    d.text((BW - 105, 40), label, font=F("ExtraBold", 26), fill=(90, 92, 98), anchor="mm")
    d.text((BW - 105, 108), num, font=fit(d, num, "Black", 74, 190), fill=(17, 17, 20), anchor="mm")
    return p
def alpha(draw, w, h, out):
    o = []
    for bg in ((0, 0, 0), (255, 255, 255)):
        im = Image.new("RGB", (w, h), bg); draw(im); o.append(np.asarray(im).astype("int32"))
    al = (255 - (o[1] - o[0]).max(2)).clip(0, 255); rgb = (o[0] * 255 / np.maximum(al, 1)[..., None]).clip(0, 255)
    Image.fromarray(np.dstack([rgb, al]).astype("uint8"), "RGBA").save(out)
def make(n, end, hold, sub, title, segs, subs):
    """segs: [(시작, crop x, panel 인자)] 원본을 끊지 않고 end까지 이어 튼다. 끝 화면 hold초"""
    a = segs[0][0]; L = end - a; T = L + hold; k = len(segs)
    key = Image.new("RGB", (BW, VH + PH), (255, 0, 255)); key.save(f"/tmp/k{n}.png")
    base = v.single({"kind": "single", "theme": "light", "box_w": BW, "cap": f"/tmp/k{n}.png", "cap_max_h": 900, "src": CR, "sub": sub, "title": title})
    px = base.load(); Y = next(y for y in range(1350) if px[540, y] == (255, 0, 255)) - 2; base.save(f"/tmp/b{n}.png")
    q = Image.new("L", (BW, VH + PH), 0); ImageDraw.Draw(q).rounded_rectangle((0, 0, BW - 1, VH + PH - 1), 18, fill=255)
    q.crop((0, 0, BW, VH)).save(f"/tmp/m{n}.png")
    ins = []
    for i, (s, cx, pn) in enumerate(segs):
        pp = panel(*pn).convert("RGBA"); pp.putalpha(q.crop((0, VH, BW, VH + PH))); pp.save(f"/tmp/p{n}_{i}.png"); ins.append((f"/tmp/p{n}_{i}.png", Y + VH, X, s - a, segs[i + 1][0] - a if i < k - 1 else T + 1))
    bd = Image.new("RGB", (200, 86), RED); bdd = ImageDraw.Draw(bd); bdd.rectangle((0, 48, 200, 86), fill=NAVY)
    bdd.text((100, 25), "가상 뉴스", font=F("Black", 32), fill="white", anchor="mm"); bdd.text((100, 67), "AI 시뮬레이션", font=F("SemiBold", 24), fill="white", anchor="mm"); bd.save(f"/tmp/g{n}.png")
    ins.append((f"/tmp/g{n}.png", Y + 31, X + 800, 0, T + 1))
    for i, (s, t) in enumerate(subs):
        f = f"/tmp/s{n}_{i}.png"; alpha(lambda im: v.subtitle(im, t, VH - 30, size=46), BW, VH, f)
        ins.append((f, Y, X, max(0, s - a), subs[i + 1][0] - a if i < len(subs) - 1 else T + 1))
    w = round(784 * BW / VH); ex = str(segs[-1][1])
    for i in range(k - 2, -1, -1): ex = f"if(lt(t,{segs[i+1][0]-a:.3f}),{segs[i][1]},{ex})"
    cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-r", "30", "-i", f"/tmp/b{n}.png", "-loop", "1", "-r", "30", "-i", f"/tmp/m{n}.png", "-ss", str(a), "-t", str(L), "-i", SRC]
    fc = (f"[2:v]setpts=PTS-STARTPTS,fps=30,crop={w}:784:x='{ex}':y=0,scale={BW}:{VH}:flags=lanczos,setsar=1,tpad=stop_mode=clone:stop_duration={hold+1},format=rgba[cr];"
          f"[1:v]format=gray[mk];[cr][mk]alphamerge[c];[0:v][c]overlay={X}:{Y}[b0]")
    for i, (f, y, x, s, e) in enumerate(ins):
        cmd += ["-i", f]; fc += f";[b{i}][{i+3}:v]overlay={x}:{y}:enable='gte(t,{s:.3f})*lt(t,{e:.3f})'[b{i+1}]"
    fc += f";[2:a]aresample=48000,afade=t=in:d=0.05,afade=t=out:st={L-0.25}:d=0.25,apad[ao]"
    subprocess.run(cmd + ["-filter_complex", fc, "-map", f"[b{len(ins)}]", "-map", "[ao]", "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p",
        "-r", "30", "-c:a", "aac", "-b:a", "160k", "-t", f"{T:.2f}", "-movflags", "+faststart", f"{D}{n:02d}.mp4"], check=True)
    print(n, round(T, 1))
P = "AI 예측 확률"
def S(s, cx, m, dd, i, k, head, basis, num): return (s, cx, ((m, dd), i + " 예언 " + k, head, "근거: " + basis, P, num))
J = [
 (2, 2.7, 1.8, "미국 사업가가 AI에게 2027년을 물었더니", "무려 '100만 번' 돌려 보고\n'뉴스'까지 만들어 옴",
  [(0.05, 170, (("2026년", "12.27"), "누가?", "알파AI 대표 케빈 쉬", "클로드에게 2027년 예측을 부탁", "고민한 시간", "7시간"))],
  [(0.05, "2027년을 '100만 번' 시뮬레이션했습니다")]),
 (3, 11.85, 1.2, "그렇게 나온 1월 뉴스, 첫 달부터 정신없음", "미국 '국세청' 털리고\n'금리'는 1월부터 또 오름",
  [S(3.1, 170, "1월", "14일", "1월", "1/3", "트럼프, 쿠바전 중단안 거부", "미군 급유기 22대 이상 플로리다로", "60%"),
   S(6.8, 170, "1월", "25일", "1월", "2/3", "AI 해커, 미 국세청 뚫음", "12월 AI 해킹에 정부 서버 81대 뚫림", "15%"),
   S(9.95, 60, "1월", "27일", "1월", "3/3", "미국 기준금리 또 인상", "2026년 9월·12월에도 올림", "85%")],
  [(3.1, "의회가 쿠바 전쟁을 멈추자고 표결합니다"), (5.6, "트럼프가 '거부'합니다"), (6.8, "AI 해커가 '미 국세청'을 뚫습니다"), (8.7, "그래도 '세금은 내야' 합니다"), (9.95, "연준이 금리를 '또' 올립니다")]),
 (4, 20.7, 1.2, "2월엔 서학개미가 뜨끔할 예언까지", "'엔비디아' 실적 터져도\n주가는 '뚝' 떨어진다",
  [S(12.1, 180, "2월", "2일", "2월", "1/3", "아마존, 1만 명 해고", "최근 두 번 1만 4천·1만 6천 명 감원", "55%"),
   S(15.75, 170, "2월", "14일", "2월", "2/3", "49ers, 슈퍼볼 우승", "13승 1패로 우승 후보 1순위", "30%"),
   S(17.85, 200, "2월", "25일", "2월", "3/3", "엔비디아, 호실적에도 하락", "최근 8번 중 6번 발표 뒤 하락", "51%")],
  [(12.1, "2월, 아마존이 '1만 명'을 해고합니다"), (14.6, "주가는 '오릅니다'"), (15.75, "49ers가 '슈퍼볼'에서 우승합니다"), (17.85, "엔비디아, 실적은 예상을 넘었습니다"), (18.85, "주가는 '떨어집니다'"), (19.75, "이유는 '아무도 모릅니다'")]),
 (5, 31.85, 1.2, "봄이 와도 조용할 틈이 없는 미국", "오스카는 'AI 반대' 시위\n정부는 또 '셧다운'",
  [S(21.05, 170, "3월", "14일", "3~5월", "1/4", "오스카 AI 시위, '오디세이' 수상".replace("'", ""), "티모시 샬라메도 AI 규제 요구", "43%"),
   S(24.4, 170, "3월", "20일", "3~5월", "2/4", "미국 정부 셧다운", "예산 3월 19일 바닥, 2026년에도 2번", "60%"),
   S(26.2, 100, "4월", "9일", "3~5월", "3/4", "세일러, 비트코인 대량 매도", "배당금만 1년에 12억 7천만 달러", "45%"),
   S(29.05, 100, "5월", "8일", "3~5월", "4/4", "시위대, 머스크 시설 봉쇄", "멤피스, 새 데이터센터 135일 중단", "30%")],
  [(21.05, "3월, 할리우드가 'AI 반대' 시위를 합니다"), (22.7, "작품상은 '오디세이'가 받습니다"), (24.4, "정부가 '문을 닫습니다'"), (26.2, "마이클 세일러가 비트코인을\n'10억 달러'어치 팝니다"), (29.2, "시위대가 멤피스의 머스크\n'데이터센터'를 막습니다")]),
 (6, 42.55, 1.2, "여름부턴 빅테크가 판을 뒤집는다", "'오픈AI'는 주식 상장\n아이폰은 '19' 건너뜀",
  [S(32.1, 170, "6월", "10일", "6~9월", "1/4", "챗GPT 오픈AI, 주식 상장", "2026년 6월 비공개로 상장 신청", "54%"),
   S(34.4, 330, "7월", "13일", "6~9월", "2/4", "미 하원, 트럼프 또 탄핵", "2019·2021년 이어 세 번째", "55%"),
   S(37.0, 200, "9월", "14일", "6~9월", "3/4", "아이폰 19 없이 20 공개", "아이폰 20주년, 2017년엔 9 건너뜀", "60%"),
   S(40.65, 170, "9월", "22일", "6~9월", "4/4", "테슬라·스페이스X 합병", "12월 7일 몸값 차이로 협상 중단", "44%")],
  [(32.1, "6월, 오픈AI가 '상장'합니다"), (34.4, "7월, 하원이 트럼프를 '또' 탄핵합니다"), (36.95, "9월, 애플이 '아이폰 20'을 공개합니다"), (39.5, "'19'는 없었습니다"), (40.65, "테슬라와 스페이스X가 '합병'합니다")]),
 (7, 47.0, 1.5, "그런데 10월에 튀어나온 황당한 뉴스", "미국이 '외계인' 인정?\nAI도 확률은 '1%'",
  [(42.85, 230, (("10월", "28일"), "10월 예언", "미 국방부, 외계인 인정", "근거: \"그런 적 한 번도 없음\"", P, "1%"))],
  [(42.85, "10월, 미 국방부가 '외계인'을 인정합니다"), (45.2, "누군가 '한 시간 전'에 돈을 걸었습니다")]),
 (8, 53.4, 1.5, "그리고 2027년의 마지막 장면", "주가는 '사상 최고' 찍고\n올해의 인물은 'AI'",
  [S(47.2, 330, "11월", "16일", "11~12월", "1/3", "짐 크레이머 은퇴", "71세, 2005년부터 주식 방송 진행", "8%"),
   S(49.3, 170, "11월", "16일", "11~12월", "2/3", "S&P500 사상 최고치", "지금 최고 기록은 7,818.93", "83%"),
   S(51.25, 200, "12월", "9일", "11~12월", "3/3", "타임 올해의 인물에 AI", "2026년엔 AI 회사 대표가 뽑힘", "13%")],
  [(47.2, "11월, 주식 방송인 짐 크레이머가 '은퇴'합니다"), (49.3, "같은 날 증시는 '최고치'를 찍습니다"), (51.25, "12월, 타임 올해의 인물은 'AI'입니다")]),
]
only = [int(x) for x in sys.argv[2:]]
with ThreadPoolExecutor(3) as ex: list(ex.map(lambda j: make(*j), [j for j in J if not only or j[0] in only]))
# 9장: 18건 한눈에 (6번 흰 배경, 표는 새로 그림)
ROWS = [("1.14", "트럼프, 쿠바 전쟁 중단안 거부", 60), ("1.25", "AI 해커, 미 국세청 뚫음", 15), ("1.27", "미국 기준금리 인상", 85), ("2.2", "아마존 1만 명 이상 감원", 55),
 ("2.14", "49ers 슈퍼볼 우승", 30), ("2.25", "엔비디아 호실적에도 주가 하락", 51), ("3.14", "오스카 AI 반대 시위, '오디세이' 수상", 43), ("3.20", "미국 정부 셧다운", 60),
 ("4.9", "세일러, 비트코인 10억 달러 매도", 45), ("5.8", "시위대, 머스크 데이터센터 봉쇄", 30), ("6.10", "오픈AI 상장", 54), ("7.13", "미 하원, 트럼프 세 번째 탄핵", 55),
 ("9.14", "아이폰 19 건너뛰고 20 공개", 60), ("9.22", "테슬라·스페이스X 합병 합의", 44), ("10.28", "미 국방부, 외계인 인정", 1), ("11.16", "짐 크레이머(미 주식 방송인) 은퇴", 8),
 ("11.16", "S&P500 사상 최고치", 83), ("12.9", "타임 '올해의 인물'에 AI", 13)]
rh = 44; t = Image.new("RGB", (1000, 24 + rh * 18 + 24), (255, 255, 255)); d = ImageDraw.Draw(t)
for i, (dt, s, p) in enumerate(ROWS):
    y = 24 + rh * i
    if p >= 80: d.rectangle((16, y + 2, 984, y + rh - 2), fill=(255, 236, 150))
    if i: d.line((30, y, 970, y), fill=(232, 231, 226), width=1)
    d.text((40, y + 22), dt, font=F("Black", 28), fill=RED, anchor="lm"); d.text((160, y + 22), s, font=F("SemiBold", 30), fill=(24, 24, 28), anchor="lm")
    d.rectangle((735, y + 16, 865, y + 28), fill=(232, 231, 226)); d.rectangle((735, y + 16, 735 + max(2, round(130 * p / 100)), y + 28), fill=(24, 24, 28))
    d.text((965, y + 22), f"{p}%", font=F("Black", 32), fill=(24, 24, 28), anchor="rm")
t.save(D + "cand/table.png")
v.single({"kind": "single", "theme": "light", "box_w": 960, "cap": D + "cand/table.png", "cap_max_h": 1000, "src": "자료: Kevin Xu(알파AI) 영상, 2026.12.27", "sub": "1년 치 예언 18개, 확률까지 한눈에", "title": "과연 연말에 '몇 개'나\n'진짜' 뉴스로 나올까"}).save(D + "09.jpg", quality=93)
json.dump([{"kind": "reactions", "sub": "누리꾼 반응", "items": ["AI인척하고 사실 외계인이\n딸깍하고 있는거 아니냐", "1퍼짜리는 뭔뎈ㅋㅋㅋ", "아직 오지도 않은 미래인데\n왠지 다 맞는 것 같기도 해", "타임지 올해의 인물 AI 선정 (13%)\n이건 왠쥐 그럴듯 한데", "오 닥터 클로드의 타임스톤"],
  "title": "", "note": "온라인 커뮤니티 반응(2026.12.28~31)", "out": D + "10.jpg"}], open(D + "react.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/react_light.py", D + "react.json"], check=True)
