"""20261209-sejongkim v2 (사용자 12.09 18:09: "펨코 반응을 주 내용으로"). 표지 오늘 법원 출석(뉴스1) → 발언 2장 → 펨코 반응 2장 → 사건 → 기각·송치 → 누리꾼 반응.
6번(light) + react_light. 저장소 루트에서 실행. v1은 v1/에 보관."""
import json, os, subprocess, sys, shutil
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image
from cardnews.render import render
D = Path("media/20261209-sejongkim"); C = D / "cand"
CARDS = [
    ("02", "ph_hood", "사진: 뉴스1(12.09 대전지법 구속적부심 출석)",
     "남자에게 가혹한 법 완화하라며\n\"계속 '칼부림' 사건이 터질 것\""),
    ("03", "ph_wheel", "사진: 뉴스1(12.02 영장실질심사)",
     "스토킹 피해자를 두고는\n\"피해자인지도 '정확히 모르겠다'\""),
    ("04", "cap_fm_100", "에펨코리아 댓글 화면(12.09, 닉네임 가림)",
     "인터뷰를 본 펨코 이용자들\n\"앤 ㄹㅇ '무조건 펨코할듯'\""),
    ("05", "cap_fm_best", "에펨코리아 베스트 댓글 화면(12.09, 닉네임 가림)",
     "추천 485개 받은 베스트 댓글\n\"펨코에서 '개추' 받던 발언이잖아\""),
    ("06", "ph_mourn", "사진: 뉴스1(12.01 사건 학교 앞 추모)",
     "그가 숨지게 한 행정실 직원(43)은\n어린 '두 아이 엄마'였다"),
    ("07", "ph_notice", "자료: 세종경찰청 신상정보 공개(12.04)",
     "법원은 구속적부심 '기각'\n오늘 보복살인 혐의로 송치"),
]
spec = [{"kind": "single", "theme": "light", "out": str(D / f"{n}.jpg"), "cap": str(C / f"{img}.jpg"),
         "fit": "contain", "box_bg": [255, 255, 255], "src": src, "title": t, "box_w": 1000, "cap_max_h": 820}
        for n, img, src, t in CARDS]
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)
reacts = [
    {"out": str(D / "08.jpg"), "sub": "누리꾼 반응",
     "items": ["사람 죽인 놈이 뭔말이 저래 많아?",
               "동문서답 하지말고 그러니까 아무 상관없는 사람은 왜 죽였냐고",
               "와 말하는거 보니까 전혀 반성의기미가없네\n변명과 불만이 가득한것같네",
               "와 신상공개했는데도 가려주는건 뭐야",
               "범죄자 모자,마스크 착용금지 법안좀 상정해라"],
     "title": "두 아이 엄마를 죽이고도 '남 탓'",
     "note": "출처: JTBC News 유튜브 [현장영상] 댓글(12.09)"},
]
for k, r in enumerate(reacts):
    p = D / f"react{k}.json"; p.write_text(json.dumps([r], ensure_ascii=False, indent=1))
    subprocess.run([sys.executable, "scripts/react_light.py", str(p)], check=True)
COVER = "세종 중학교 살해범 김건학 법원 앞 인터뷰\n듣자마자 '펨코'가 놀랐다"
f = render([{"t": COVER, "b": "", "lay": "one", "image": str(C / "cover_v2_bg.jpg")},
            {"t": "x", "b": "", "image": str(C / "cover_v2_bg.jpg")}], str(D / "_r"))
Path(f[0]).replace(D / "01.jpg"); Path(f[1]).unlink(); (D / "_r").rmdir()
(D / "09.jpg").unlink(missing_ok=True)
ims = [Image.open(D / f"{k:02d}.jpg") for k in range(1, 9)]
sheet = Image.new("RGB", (4 * 540, 2 * 675), "white")
for k, im in enumerate(ims):
    sheet.paste(im.resize((540, 675)), ((k % 4) * 540, (k // 4) * 675))
sheet.save(D / "all.jpg", quality=85); print("ok")
