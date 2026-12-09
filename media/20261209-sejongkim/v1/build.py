"""20261209-sejongkim 세종 중학교 흉기 살인 김건학(35) 구속적부심 출석 발언·기각·송치(12.09).
표지 lay one(신상공개 사진 누끼 + 법원 출석 원형 + 그림자) + 안쪽 6번(light) 자료사진 장 + 마지막 누리꾼 반응(react_light). CTA 없음.
저장소 루트에서 실행. 사진은 debug shot 기사 화면에서 잘라 cand/ph_*.jpg, 누끼는 rembg(cand/mug_cut.png)."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
from cardnews.render import render
D = Path("media/20261209-sejongkim"); C = D / "cand"
W, H = 1080, 1350

CARDS = [
    ("02", "ph_hood", "사진: 뉴스1(12.09 대전지법 구속적부심 출석)",
     "남자에게 가혹한 법 완화하라며\n\"계속 '칼부림' 사건이 터질 것\""),
    ("03", "ph_mourn", "사진: 뉴스1(12.01 사건 학교 앞 추모)",
     "그가 숨지게 한 행정실 직원(43)은\n어린 '두 아이 엄마'였다"),
    ("04", "ph_police", "사진: 연합뉴스(세종남부경찰서 수사 브리핑)",
     "11월 30일 새벽, '택배기사' 옷 입고\n담 넘어 3시간 넘게 숨어 있었다"),
    ("05", "ph_letters", "사진: 뉴스1(사건 학교 앞 추모 손편지)",
     "원래 노린 건 스토킹 피해자\n그날 '휴가'라 학교에 없었다"),
    ("06", "ph_wheel", "사진: 뉴스1(12.02 영장실질심사)",
     "그 스토킹 피해자를 두고는\n\"피해자인지도 '정확히 모르겠다'\""),
    ("08", "ph_notice", "자료: 세종경찰청 신상정보 공개(12.04)",
     "법원은 구속적부심 '기각'\n오늘 보복살인 혐의로 송치"),
]
spec = [{"kind": "single", "theme": "light", "out": str(D / f"{n}.jpg"), "cap": str(C / f"{img}.jpg"),
         "fit": "contain", "box_bg": [255, 255, 255], "src": src, "title": t, "box_w": 1000, "cap_max_h": 820}
        for n, img, src, t in CARDS]
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)

react = [{"out": str(D / "09.jpg"), "sub": "누리꾼 반응",
          "items": ["사람 죽인 놈이 뭔말이 저래 많아?",
                    "동문서답 하지말고 그러니까 아무 상관없는 사람은 왜 죽였냐고",
                    "와 말하는거 보니까 전혀 반성의기미가없네\n변명과 불만이 가득한것같네",
                    "와 신상공개했는데도 가려주는건 뭐야",
                    "범죄자 모자,마스크 착용금지 법안좀 상정해라"],
          "title": "두 아이 엄마를 죽이고도 '남 탓'",
          "note": "출처: JTBC News 유튜브 [현장영상] 댓글(12.09)"}]
(D / "react.json").write_text(json.dumps(react, ensure_ascii=False, indent=1))
# 사용자 12.09: 펨코 반응 엮기(원출처 에펨코리아 글·댓글, 엑스 공유글은 출처로 안 씀)
fm = [{"out": str(D / "07.jpg"), "sub": "에펨코리아 반응",
       "items": ["세종 흉기살인범 김건학 쟤 백퍼 펨코할듯",
                 "펨코에서 개추 받던 발언이잖아 ㄷㄷ",
                 "펨코 주류 논리인데 손절가나요",
                 "현실 커뮤 구분을 진짜 못하나봐",
                 "펨코대변인"],
       "title": "그의 말에 먼저 놀란 건 '펨코'",
       "note": "출처: 에펨코리아 게시글·댓글(12.09)"}]
(D / "react_fm.json").write_text(json.dumps(fm, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react_fm.json")], check=True)
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)

# 표지: 법원 출석 장면을 흐리고 어둡게 깐 배경 + 오른쪽 위 원형(오늘 출석 얼굴) + 신상공개 사진 누끼 + 그림자
src = Image.open(C / "ph_court.jpg").convert("RGB")
s = max(W / src.width, H / src.height); src = src.resize((round(src.width * s), round(src.height * s)), Image.LANCZOS)
l = (src.width - W) // 2; base = src.crop((l, 0, l + W, H)).filter(ImageFilter.GaussianBlur(18))
base = ImageEnhance.Brightness(ImageEnhance.Color(base).enhance(0.5)).enhance(0.45)
CX, CY, DIA, bd = 812, 300, 380, 9
hood = Image.open(C / "ph_hood.jpg").convert("RGB")
fr = hood.crop((230, 300, 1130, 1200)).resize((DIA, DIA), Image.LANCZOS)
m = Image.new("L", (DIA, DIA), 0); ImageDraw.Draw(m).ellipse((0, 0, DIA - 1, DIA - 1), fill=255)
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).ellipse((CX - DIA // 2 - bd, CY - DIA // 2 - bd + 10, CX + DIA // 2 + bd, CY + DIA // 2 + bd + 10), fill=150)
base.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)))
ImageDraw.Draw(base).ellipse((CX - DIA // 2 - bd, CY - DIA // 2 - bd, CX + DIA // 2 + bd, CY + DIA // 2 + bd), fill=(255, 255, 255))
base.paste(fr, (CX - DIA // 2, CY - DIA // 2), m)
cut = Image.open(C / "mug_cut.png").convert("RGBA")
ps = 1260 / cut.height; cut = cut.resize((round(cut.width * ps), 1260), Image.LANCZOS)
layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); px = 430 - cut.width // 2; layer.paste(cut, (px, H - cut.height + 20))
a = layer.split()[3]
shadow = Image.new("L", (W, H), 0); shadow.paste(a.point(lambda v: int(v * 0.8)), (22, 16))
base.paste(Image.new("RGB", (W, H)), (0, 0), shadow.filter(ImageFilter.GaussianBlur(24)))
base.paste(layer, (0, 0), layer)
base.save(C / "cover_bg.jpg", quality=95)
COVER = "세종 중학교 교직원 살해한 35세 김건학\n법원 가며 꺼낸 '한마디'"
files = render([{"t": COVER, "b": "", "lay": "one", "image": str(C / "cover_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
Path(files[0]).replace(D / "01_v1.jpg"); Path(files[1]).unlink(); (D / "_r").rmdir()
subprocess.run([sys.executable, str(D / "build_cover_v2.py")], check=True)
import shutil; shutil.copy(D / "01_v2.jpg", D / "01.jpg")  # 사용자 12.09: 오늘자 기자회견 사진 표지
ims = [Image.open(D / f"{k:02d}.jpg") for k in range(1, 10)]
sheet = Image.new("RGB", (3 * 540, 3 * 675), "white")
for k, im in enumerate(ims):
    sheet.paste(im.resize((540, 675)), ((k % 3) * 540, (k // 3) * 675))
sheet.save(D / "all.jpg", quality=85)
print("ok")
