"""v3(12.13 사용자: '양식은 6번') — 표지 lay one(cover_a) + 안쪽 6번 흰 배경 카드(사진·캡처 + 굵은 두 줄) + 6번 누리꾼 반응(react_light)."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R)
D = Path("media/20261213-bundang"); C = D / "cand"
CARDS = [
 ("02", "p_apt", "사진: 서울경제(양지마을 전경) · 내용: 한국경제(7.20)", "지난 7월",
  "29억에 집 팔면서\n산 사람에게 '17억7천' 근저당", 56),
 ("03", "p_debate", "사진: 연합뉴스(7.23 부동산 대토론회) · 내용: 한국경제(7.22)", "왜 '사금융' 논란이 됐나",
  "은행 대출은 최대 2억인데\n집주인 대출은 '17억7천'", 60),
 ("04", "c_nakw", "출처: 나경원 의원 엑스(7.21 오후 2:48) · 밑줄 편집", "야당 반응",
  "나경원 \"사실상 '외상'으로\n횡재 거래 가능했나\"", 60),
 ("05", "c_pres2", "출처: 이재명 대통령 엑스(12.13 오전 11:48) · 밑줄 편집", "등기부터 넘긴 이유",
  "대통령 \"매수인\n'조합원 자격' 문제 때문\"", 60),
 ("06", "c_crack", "출처: 이재명 대통령 엑스(12.13 오전 8:57) · 밑줄 편집", "같은 날 아침엔",
  "\"불법 투기는 처벌은 물론\n'투기이익 이상 환수'\"", 60),
 ("07", "c_pres1", "출처: 이재명 대통령 엑스(12.13 오전 11:48) · 문단 이어붙임·밑줄 편집", "3시간 뒤 직접 반박",
  "\"조작 비난은\n'명예훼손 범죄'\"", 64),
 ("08", "p_nw1c", "사진: 뉴시스(12.11) · 내용: 한국경제(7.22), 이재명 대통령 엑스(12.13)", "그런데 잔금 날짜가",
  "7월엔 '10월 말'이라더니\n오늘은 '11월'", 60),
]
spec = []
for n, img, src, sub, t, ts in CARDS:
    s = {"kind": "single", "theme": "light", "out": str(D / f"{n}.jpg"), "cap": str(C / f"{img}.jpg"), "fit": "contain",
         "box_bg": [255, 255, 255], "src": src, "title": t, "box_w": 1000, "cap_max_h": 760, "title_size": ts}
    if sub: s["sub"] = sub
    if img.startswith("c_"): s["pad"] = 24
    else: s["pad"] = 0
    spec.append(s)
(D / "spec_v3.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec_v3.json")], check=True)
react = [{"out": str(D / "09.jpg"), "sub": "대통령 글 아래 반응",
          "items": ["불법만 아니면 편법을 써도\n문제없다는 듯이 들립니다",
                    "그럼 일반인도 그렇게 하면 되는데\n일반인은 막히죠. 이게 특권남용",
                    "규제로 집 못 사게 해 놓고\n이제는 사금융을 오히려 권장하네",
                    "의문을 제기한 시민을\n범죄자로 몰아붙이는 건 다른 일입니다"],
          "title": "남이 하면 '사금융', 대통령이 하면 '잔금담보'?",
          "note": "출처: 이재명 대통령 엑스 게시물 답글(12.13), 표현 일부 다듬음"}]
(D / "react.json").write_text(json.dumps(react, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)
