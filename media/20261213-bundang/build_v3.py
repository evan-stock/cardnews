"""v3(12.13 사용자: '양식은 6번') — 표지 lay one(cover_a) + 안쪽 6번 흰 배경 카드(사진·캡처 + 굵은 두 줄) + 6번 누리꾼 반응(react_light)."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R)
D = Path("media/20261213-bundang"); C = D / "cand"
CARDS = [
 ("02", "p_apt", "사진: 서울경제(양지마을 전경) · 내용: 한국경제(7.20)", "발단은 지난 7월",
  "분당 집 29억에 팔면서\n산 사람에게 '17억7천' 근저당", 56),
 ("03", "p_debate", "사진: 연합뉴스(7.23 부동산 대토론회) · 내용: 한국경제(7.22)", "이게 왜 논란이었냐면",
  "일반인 은행 대출은 최대 2억\n집주인 대출은 '17억7천'", 58),
 ("04", "c_nakw", "출처: 나경원 의원 엑스(7.21 오후 2:48) · 밑줄 편집", "당시 야당도 같은 지적",
  "나경원 \"사실상 '외상'으로\n횡재 거래 가능했나\"", 60),
 ("05", "c_crack", "출처: 이재명 대통령 엑스(12.13 오전 8:57) · 밑줄 편집", "그리고 오늘(12.13) 아침, 대통령 글",
  "\"불법 투기는 처벌은 물론\n'투기이익 이상 환수'\"", 60),
 ("06", "c_pres1", "출처: 이재명 대통령 엑스(12.13 오전 11:48) · 문단 이어붙임·밑줄 편집", "비판이 이어지자 3시간 뒤",
  "\"조작 비난은\n'명예훼손 범죄'\"", 64),
 ("07", "c_pres2", "출처: 이재명 대통령 엑스(12.13 오전 11:48) · 밑줄 편집", "같은 글에서 해명도",
  "등기 먼저 넘겨준 건\n'매수인 조합원 자격' 때문", 58),
 ("08", "p_nw1c", "사진: 뉴시스(12.11) · 내용: 한국경제(7.22), 이재명 대통령 엑스(12.13)", "그런데 잔금 날짜는 달라",
  "7월 청와대는 '10월 말'\n오늘 대통령은 '11월'", 60),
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
react = [{"out": str(D / "09.jpg"), "sub": "반박 글 아래 반응은",
          "items": ["불법만 아니면 편법을 써도\n문제없다는 듯이 들립니다",
                    "그럼 일반인도 그렇게 하면 되는데\n일반인은 막히죠. 이게 특권남용",
                    "규제로 집 못 사게 해 놓고\n이제는 사금융을 오히려 권장하네",
                    "의문을 제기한 시민을\n범죄자로 몰아붙이는 건 다른 일입니다"],
          "title": "남이 하면 '사금융', 대통령이 하면 '잔금담보'?",
          "note": "출처: 이재명 대통령 엑스 게시물 답글(12.13), 표현 일부 다듬음"}]
(D / "react.json").write_text(json.dumps(react, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)
