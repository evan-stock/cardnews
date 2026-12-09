"""20261210-jiseongo v3 안쪽 장: 사용자 12.10 "6번 해야지" → 6번 흰 배경 캡처 카드(single light), 장마다 다른 SBS 자막뉴스 장면. 저장소 루트에서 실행."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
from PIL import Image
D = Path("media/20261210-jiseongo"); F = D / "cand" / "f"; O = D / "v3"; O.mkdir(exist_ok=True)
SRC = "영상: SBS 뉴스(12.09)"
PAGES = [  # 보낸 링크 장 순서 그대로, 한 장에 장면 하나
    (37, "처음 본 30대 여성을 살해한 지성오\n그의 과거가 '잇따라' 드러났다"),
    (27, "약 10년 전 '지노 복서'\n구독자 '10만' 복싱 유튜버였다"),
    (32, "우울증·공황장애 이기려 시작한 복싱\n한때 '월 2천만 원' 넘게 벌었다"),
    (49, "'초등생 폭행' 논란 뒤 채널 폐쇄\n그 뒤로 '폭력 성향'이 드러났다"),
    (43, "전 여자친구를 흉기로 위협하고\n'안와·갈비뼈 골절' 폭행"),
    (67, "구치소 동기 \"매일 밤 '정신과 약'\n멀쩡하다가도 눈빛이 변했다\""),
    (82, "같은 방 '청주 전 연인 살인범'을\n'우러러보는' 듯했다"),
    (103, "빚 2천만 원, 범행 사흘 전부터\n'납치 살해' '칼 구입' 검색"),
    (115, "렌터카에 감금해 '61만 원' 빼앗고\n달아나는 피해자를 쫓아가 살해"),
    (121, "그리고 '차로 치기까지' 했다\n경찰, 특수감금 혐의 추가 검토"),
]
TOPCUT = {27: 34, 32: 34}
spec = []
for i, (t, title) in enumerate(PAGES):
    im = Image.open(F / f"f{t}.png").convert("RGB")
    if t in TOPCUT: im = im.crop((0, TOPCUT[t], im.width, im.height))
    p = O / f"cap{t}.jpg"; im.save(p, quality=95)
    spec.append({"kind": "single", "theme": "light", "out": str(O / f"{i + 2:02d}.jpg"), "cap": str(p), "fit": "cover",
                 "box_w": 1000, "box_h": 625, "src": SRC, "title": title})
(O / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(O / "spec.json")], check=True)
Image.open(D / "v2" / "01.jpg").save(O / "01.jpg", quality=95)
ims = [Image.open(O / f"{k:02d}.jpg") for k in range(1, 12)]
sheet = Image.new("RGB", (6 * 360, 2 * 450), "white")
for k, im in enumerate(ims): sheet.paste(im.resize((360, 450)), ((k % 6) * 360, (k // 6) * 450))
sheet.save(O / "all.jpg", quality=85)
print("ok")
