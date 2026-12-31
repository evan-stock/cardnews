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
def panel(date, basis, label, num):
    p = Image.new("RGB", (BW, PH), NAVY); d = ImageDraw.Draw(p)
    d.rectangle((0, 0, 190, PH), fill=RED); d.rectangle((BW - 230, 0, BW, PH), fill=(250, 250, 248))
    a, b = date
    d.text((95, 52), a, font=F("Black", 42), fill="white", anchor="mm"); d.text((95, 112), b, font=F("Black", 58), fill="white", anchor="mm")
    d.text((222, 40), "이유는" if label == "AI 예측 확률" else "누가?", font=F("ExtraBold", 28), fill=YE, anchor="lm")
    for i, l in enumerate(basis.split("\n")): d.text((222, 84 + 46 * i), l, font=fit(d, l, "SemiBold", 35, BW - 230 - 222 - 20), fill="white", anchor="lm")
    d.text((BW - 115, 40), label, font=F("ExtraBold", 28), fill=(90, 92, 98), anchor="mm")
    d.text((BW - 115, 108), num, font=fit(d, num, "Black", 78, 210), fill=(17, 17, 20), anchor="mm")
    return p
def make(n, a, ve, ae, T, crop, pn, sub, title, subs):
    """a~ve 화면, a~ae 소리. 끝 화면을 멈춰 T초까지"""
    key = Image.new("RGB", (BW, VH + PH), (255, 0, 255)); key.paste(panel(*pn), (0, VH)); key.save(f"/tmp/k{n}.png")
    base = v.single({"kind": "single", "theme": "light", "box_w": BW, "cap": f"/tmp/k{n}.png", "cap_max_h": 900, "src": CR, "sub": sub, "title": title})
    px = base.load(); Y = next(y for y in range(1350) if px[540, y] == (255, 0, 255)) - 2; base.save(f"/tmp/b{n}.png")
    m = Image.new("L", (BW, VH), 255); q = Image.new("L", (BW, VH + 40), 0); ImageDraw.Draw(q).rounded_rectangle((0, 0, BW - 1, VH + 39), 18, fill=255); m = q.crop((0, 0, BW, VH)); m.save(f"/tmp/m{n}.png")
    cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-r", "30", "-i", f"/tmp/b{n}.png", "-loop", "1", "-r", "30", "-i", f"/tmp/m{n}.png", "-ss", str(a), "-t", str(max(ve, ae) - a), "-i", SRC]
    w = round(784 * BW / VH)
    fc = (f"[2:v]trim=0:{ve-a},setpts=PTS-STARTPTS,fps=30,crop={w}:784:{crop}:0,scale={BW}:{VH}:flags=lanczos,setsar=1,tpad=stop_mode=clone:stop_duration={T},format=rgba[cr];"
          f"[1:v]format=gray[mk];[cr][mk]alphamerge[c];[0:v][c]overlay={X}:{Y}[bz];[{3+len(subs)}:v]null[bg];[bz][bg]overlay={X+800}:{Y+31}[b0]")
    bd = Image.new("RGB", (200, 86), RED); bdd = ImageDraw.Draw(bd); bdd.rectangle((0, 48, 200, 86), fill=NAVY)
    bdd.text((100, 25), "가상 뉴스", font=F("Black", 32), fill="white", anchor="mm"); bdd.text((100, 67), "AI 시뮬레이션", font=F("SemiBold", 24), fill="white", anchor="mm"); bd.save(f"/tmp/g{n}.png")
    for i, (s, e, t) in enumerate(subs):
        o = []
        for bg in ((0, 0, 0), (255, 255, 255)):
            im = Image.new("RGB", (BW, VH), bg); v.subtitle(im, t, VH - 30, size=46); o.append(np.asarray(im).astype("int32"))
        al = (255 - (o[1] - o[0]).max(2)).clip(0, 255); rgb = (o[0] * 255 / np.maximum(al, 1)[..., None]).clip(0, 255)
        Image.fromarray(np.dstack([rgb, al]).astype("uint8"), "RGBA").save(f"/tmp/s{n}_{i}.png")
        cmd += ["-i", f"/tmp/s{n}_{i}.png"]; e = T if i == len(subs) - 1 else e - a
        fc += f";[b{i}][{i+3}:v]overlay={X}:{Y}:enable='gte(t,{max(0,s-a)})*lt(t,{e})'[b{i+1}]"
    cmd += ["-i", f"/tmp/g{n}.png"]
    fc += f";[2:a]atrim=0:{ae-a},aresample=48000,afade=t=in:d=0.05,afade=t=out:st={ae-a-0.2}:d=0.2,apad[ao]"
    subprocess.run(cmd + ["-filter_complex", fc, "-map", f"[b{len(subs)}]", "-map", "[ao]", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
        "-r", "30", "-c:a", "aac", "-b:a", "160k", "-t", str(T), "-movflags", "+faststart", f"{D}{n:02d}.mp4"], check=True)
P = "AI 예측 확률"
J = [
 (2, 0.05, 2.7, 2.85, 4.5, 170, (("2026년", "12.27"), "알파AI 대표 케빈 쉬가\n클로드에게 예측을 부탁", "고민한 시간", "7시간"), "미국 사업가가 AI에게 2027년을 물었더니", "무려 '100만 번' 돌려 보고\n'뉴스'까지 만들어 옴",
  [(0, 3, "2027년을 '100만 번' 시뮬레이션했습니다")]),
 (3, 10.0, 11.75, 11.85, 4.5, 60, (("1월", "27일"), "2026년 9월과 12월에\n이미 연달아 올렸음", P, "85%"), "AI가 가장 자신 있게 찍은 건 금리였다", "1월부터 미국 '금리'\n'또' 오른다는 AI",
  [(10, 12, "연준이 금리를 '또' 올립니다")]),
 (4, 12.1, 15.45, 15.75, 5.5, 180, (("2월", "2일"), "2025년 10월 1만 4천 명,\n2026년 1월 1만 6천 명 감원", P, "55%"), "그리고 엿새 뒤엔 대규모 해고 소식", "아마존 '1만 명' 자르는데\n주가는 '오른다'고 함",
  [(12.1, 14.6, "2월, 아마존이 '1만 명'을 해고합니다"), (14.6, 16, "주가는 '오릅니다'")]),
 (5, 17.85, 20.6, 20.85, 5, 200, (("2월", "25일"), "최근 8번 다 예상 넘겼는데\n그중 6번은 주가 하락", P, "51%"), "서학개미가 제일 뜨끔할 예언", "'엔비디아' 실적 터져도\n주가는 '뚝' 떨어진다", 
  [(17.85, 18.85, "엔비디아, 실적은 예상을 넘었습니다"), (18.85, 19.75, "주가는 '떨어집니다'"), (19.75, 21, "이유는 '아무도 모릅니다'")]),
 (6, 32.3, 33.75, 34.0, 4.5, 170, (("6월", "10일"), "2026년 6월 비공개 신청,\n몸값 1조 2,500억 달러", P, "54%"), "6월엔 챗GPT 만든 회사가 주식시장으로", "말만 많던 '오픈AI'\n드디어 '상장'까지",
  [(32.1, 34, "6월, 오픈AI가 '상장'합니다")]),
 (7, 37.0, 40.35, 40.45, 5.5, 200, (("9월", "14일"), "2027년이 아이폰 20주년,\n2017년에도 9를 건너뜀", P, "60%"), "9월엔 아이폰 이름에서 숫자 하나가 사라짐", "아이폰 '19'는 없고\n바로 '20' 나온다고 함",
  [(37, 39.5, "9월, 애플이 '아이폰 20'을 공개합니다"), (39.5, 41, "'19'는 없었습니다")]),
 (8, 42.9, 46.85, 46.95, 6, 230, (("10월", "28일"), "근거란엔 딱 한 줄\n\"그런 적 한 번도 없음\"", P, "1%"), "그런데 10월에 튀어나온 황당한 뉴스", "미국이 '외계인' 인정?\nAI도 확률은 '1%'",
  [(42.9, 45.2, "10월, 미 국방부가 '외계인'을 인정합니다"), (45.2, 47, "누군가 '한 시간 전'에 돈을 걸었습니다")]),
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
json.dump([{"kind": "reactions", "sub": "누리꾼 반응", "items": ["AI인척하고 사실 외계인이\n딸깍하고 있는거 아니냐", "1퍼짜리는 뭔뎈ㅋㅋㅋ", "외계인 침공하면 주식 휴장하냐?", "타임지 올해의 인물 AI 선정 (13%)\n이건 왠쥐 그럴듯 한데", "오 닥터 클로드의 타임스톤"],
  "title": "", "note": "온라인 커뮤니티 반응(2026.12.28~31)", "out": D + "10.jpg"}], open(D + "react.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/react_light.py", D + "react.json"], check=True)
