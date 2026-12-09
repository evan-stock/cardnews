"""20261210-jiseongo v5: 사용자 12.10 "양식5로도 해봐". 5번 그래픽(홍스형), 배경 = 표지 사진 어둡게. 10장(표지 포함). 저장소 루트에서 실행."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
from PIL import Image
D = Path("media/20261210-jiseongo"); V3 = D / "v3"; O = D / "v5"; O.mkdir(exist_ok=True)
BG = str(D / "cand" / "mug_hq.jpg"); N = "영상: SBS 뉴스(12.09)"
def cap(t): return str(V3 / f"cap{t}.jpg")
S = [
 {"kind": "capture", "sub": "대전 도안동 강도살인", "cap": cap(37), "stamp": "피의자 지성오(32)",
  "title": "처음 본 30대 여성 살해\n그의 과거가 '잇따라' 드러났다", "note": N},
 {"kind": "capture", "sub": "약 10년 전", "cap": cap(27), "stamp": "'지노 복서'",
  "title": "구독자 '10만 명'\n유명 복싱 유튜버였다", "note": N},
 {"kind": "number", "sub": "한때 월수입", "big": "2,000", "unit": "만 원+", "desc": "군 시절 우울증·공황장애를 이기려 시작한 복싱",
  "title": "유튜브로 '월 2천만 원' 넘게 벌었다", "note": "SBS 뉴스(12.09), 주변인 전언"},
 {"kind": "timeline", "head": "무너지기 시작한 과정", "rows": [
   {"d": "채널 폐쇄", "t": "'초등생 폭행' 논란", "s": "주변인 전언, 경제적·정신적 타격"},
   {"d": "지난해", "t": "전 여자친구 흉기 위협·폭행", "s": "안와·갈비뼈 골절, 구치소 수감"},
   {"d": "출소 후", "t": "일용직 전전", "s": "사채·카드론 빚 2천만 원"},
   {"d": "12.01", "t": "대전 도안동 강도살인", "s": "처음 본 30대 여성"}], "note": N},
 {"kind": "capture", "sub": "구치소 수감 동기 증언", "cap": cap(67), "stamp": "\"매일 밤 정신과 약\"",
  "title": "\"멀쩡하다가도 갑자기\n'눈빛이 변했다'\"", "note": N},
 {"kind": "capture", "sub": "같은 방 수감자", "cap": cap(82), "stamp": "청주 전 연인 살인범 김영우",
  "title": "깍듯하게 대하며\n'우러러보는' 듯했다", "note": N},
 {"kind": "checks", "kicker": "범행 전 3일", "head": "'계획 범죄'였다", "items": [
   "포털·AI에 '납치 살해' 검색", "'칼 구입' 검색", "당일 새벽 편의점에서 '흉기 구매'"], "note": N},
 {"kind": "number", "sub": "빼앗은 돈", "big": "61", "unit": "만 원", "desc": "렌터카에 태워 감금한 채",
  "title": "달아나는 피해자를 쫓아가 살해\n'차로 치기까지' 했다", "note": N},
 {"kind": "capture", "sub": "경찰", "cap": cap(121), "stamp": "특수감금 혐의 추가 검토",
  "title": "경고 신호는 '다' 있었다", "note": N},
]
for i, s in enumerate(S):
    s["out"] = str(O / f"{i + 2:02d}.jpg"); s["bg"] = BG
(O / "graphics.json").write_text(json.dumps(S, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/graphic_cards.py", str(O / "graphics.json")], check=True)
Image.open(D / "v2" / "01.jpg").save(O / "01.jpg", quality=95)
ims = [Image.open(O / f"{k:02d}.jpg") for k in range(1, 11)]
sheet = Image.new("RGB", (5 * 360, 2 * 450), "white")
for k, im in enumerate(ims): sheet.paste(im.resize((360, 450)), ((k % 5) * 360, (k // 5) * 450))
sheet.save(O / "all.jpg", quality=85)
print("ok")
