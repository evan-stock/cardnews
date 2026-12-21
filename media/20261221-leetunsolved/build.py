"""20261221-leetunsolved: 리트냥이 그알(SBS 그것이 알고 싶다 12.19 '비상한 천재의 추락') 블랙박스 합의금 편.
사용자 12.21: '자막 안 넣은 원본 4번 양식' → video_cap_card.py stack, 우리 말자막 없이 방송 원본 자막 그대로.
장면은 참고 게시물(wide.magazine) 방송 캡처. 그알 로고(왼쪽 위)는 잘라냄."""
import json, os, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = Path(__file__).resolve().parent; R = D.parents[1]; C = D / "cand"; P = C / "prep"; P.mkdir(exist_ok=True)
sys.path.insert(0, str(R))
SRC = "SBS 그것이 알고 싶다(12.19)"

def prep(n):
    im = Image.open(C / f"f{n}.png").convert("RGB")
    if n == "D":  # 판결 기록 화면: 위아래 검은 띠 → 16:10로 채움
        im = im.crop((0, 45, 1389, 765)); out = Image.new("RGB", (1389, 868)); out.paste(im, (0, 74)); im = out
    elif n == "19":  # 문자 화면: 왼쪽을 자르면 문자가 잘려 원본 그대로
        im = im.crop((0, 0, 1389, 868))
    elif n == "C":
        im = im.crop((240, 105, 1389, 823))
    else:
        im = im.crop((205, 128, 1389, 868))  # 그알 로고 자르기(16:10 유지)
    p = P / f"{n}.png"; im.save(p); return str(p)

pairs = [("00", "01"), ("02", "03"), ("06", "07"), ("09", "10"), ("12", "14"), ("15", "19"),
         ("16", "18"), ("17", "C")]  # 사용자 12.21: 10장 제한 → 야망·전과·과거 기록 장 빼고 한두 번→우연 아니었구나로 묶음
spec = []
for i, (a, b) in enumerate(pairs):
    spec.append({"kind": "stack", "out": str(D / f"{i+2:02d}.jpg"), "src": SRC,
                 "frames": [{"img": prep(a)}, {"img": prep(b)}]})
json.dump(spec, open(D / "spec4.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, str(R / "scripts/video_cap_card.py"), str(D / "spec4.json")], check=True, cwd=R)

# 마지막 장: 누리꾼 반응(디시 그것이 알고 싶다 갤러리 12.19~20 실제 글·댓글)
react = [{"kind": "reactions", "out": str(D / f"{len(pairs)+2:02d}.jpg"), "bg": str(C / "cover_bg.jpg"),
          "sub": "누리꾼 반응",
          "items": ["아니 스펙 업고 과외 일주일만\n뛰어도 그 돈 벌 텐데",
                    "그냥 용돈 벌이 아님? 오늘 돈 부족하네~\n한 판 뛰고 올까~ 하는 느낌?",
                    "근데 이진우한테 자동차 자해공갈은\n취미활동임????",
                    "11월에 죽었는데 10월까지\n못 멈추고 계속했음"],
          "title": "리트냥이 블박에 '취미활동'이냐는 반응", "note": "온라인 커뮤니티 반응(2026.12.20)"}]
json.dump(react, open(D / "react.json", "w"), ensure_ascii=False, indent=1)
