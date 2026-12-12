"""20261212-jigunyang '지구냥이'(오르비 4개월 25등급) MBC 단독 첫 인터뷰 후속. 표지 lay one + 안쪽 6번(light) + 누리꾼 반응(react_light).
구성은 사용자 참고 게시물(기사 본문 캡처 + 빨간 밑줄) 따름. 저장소 루트에서 실행."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter, ImageOps
from cardnews.render import render
D = Path("media/20261212-jigunyang"); C = D / "cand"; W, H = 1080, 1350
def cp(src, box, out):
    im = Image.open(C / src).convert("RGB")
    (im.crop(box) if box else im).save(C / out, quality=95)
cp("mbc_header.png", (30, 300, 1480, 730), "c_header.jpg")
cp("t0_jingyeok.png", (0, 360, 1042, 1075), "c_t0.jpg")
cp("t1_snu_b4.png", (0, 0, 1023, 820), "c_t1.jpg")
cp("mbc6_jeophyeon.png", None, "c_note.jpg")
cp("t3_linear.png", (0, 170, 1064, 1050), "c_t3.jpg")
cp("t4_delete.png", (0, 0, 1080, 900), "c_t4.jpg")
M = "MBC 뉴스(2026.12.11) · 밑줄 편집"
CARDS = [
 ("02", "c_header", "MBC 뉴스(2026.12.11)", "결국 '지구냥이' 본인이\nMBC '첫 인터뷰'에 응했다", 1000, 600),
 ("03", "c_t0", M, "'진격의 거인'에서 세상을,\n'RPG 게임'에서 수학을 배웠다", 1000, 820),
 ("04", "c_t1", M, "공부법보다 '가장 먼저' 고민한 건\n'B4 시험지 넘기는 스냅'", 1000, 820),
 ("05", "c_note", "MBC 보도 화면(해명글 노트 재구성)", "해명으로 올린 노트엔\n중3 수학 '접현각'", 1000, 700),
 ("06", "c_t3", "MBC 서면 인터뷰(2026.12.11) · 밑줄 편집", "진도율 10% 미만 해명은\n'양자역학 원래 알았다'", 1000, 840),
 ("07", "c_t4", M, "글 지운 이유는 '개인정보',\n성적표 AI 조작은 '0%'", 1000, 840),
]
spec = [{"kind": "single", "theme": "light", "out": str(D / f"{n}.jpg"), "cap": str(C / f"{img}.jpg"), "fit": "contain",
         "box_bg": [255, 255, 255], "src": src, "title": t, "box_w": bw, "cap_max_h": mh, "title_size": 60}
        for n, img, src, t, bw, mh in CARDS]
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)
react = [{"out": str(D / "08.jpg"), "sub": "누리꾼 반응",
          "items": ["게임에서 삼각함수 수준도 안 나오고\n애니에서 고전문학 안 가르침",
                    "이거 진짜일려면 수성 금성에서\n공부하는 초사이어인이어야 함",
                    "하 요새 현타오네 AI 딸깍하면 될걸\n하루 8시간씩 수학에 박고 있었다니",
                    "지구 공부해본 사람이면\n지구본 얘기를 할 수가 없음",
                    "재시험 치르게 하면 금방 판명될텐데"],
          "title": "해명할수록 커지는 '의문'",
          "note": "출처: MBC 기사 댓글(12.12) · 오르비 댓글(12.06)"}]
(D / "react.json").write_text(json.dumps(react, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)
# 표지 배경: 해명글 책 더미 사진(MBC 보도 화면) + 3장 밑줄 캡처 카드
bg = Image.open(C / "mbc4_note_books.png").convert("RGB").crop((660, 0, 1290, 819))
base = ImageOps.fit(bg, (W, H), centering=(0.35, 0.3))
base.save(C / "cover_bg.jpg", quality=95)
COVERS = {"A": "4달 만에 수능 1등급 '지구냥이'\nAI 부정 의혹에 '첫 입장'",
          "B": "AI 부정 의혹 '지구냥이'\n첫 인터뷰서 한 '해명'"}
LABELS = ['"진격의 거인에서 세상을 배웠고"', '"RPG 게임에서 수학을 배웠다"']
from PIL import ImageFont
def label(im):
    f = ImageFont.truetype("assets/fonts/Pretendard-ExtraBold.otf", 50)
    d0 = ImageDraw.Draw(im); y = 700
    for t in LABELS:
        w = d0.textlength(t, font=f); x0 = (W - w) / 2 - 34
        ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        od.rounded_rectangle((x0, y, W - x0, y + 96), 16, fill=(24, 24, 26, 225))
        im.paste(ov, (0, 0), ov); ImageDraw.Draw(im).text(((W - w) / 2, y + 18), t, font=f, fill=(255, 255, 255))
        y += 112
    return im
for k, t in COVERS.items():
    files = render([{"t": t, "b": "", "lay": "one", "image": str(C / "cover_bg.jpg"), "shade": 1.0, "shade_top": 0.42},
                    {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
    label(Image.open(files[0]).convert("RGB")).save(C / f"cover_{k}.jpg", quality=94)
    for f in files: Path(f).unlink()
(D / "_r").rmdir()
import shutil; shutil.copy(C / f"cover_{os.environ.get('PICK', 'A')}.jpg", D / "01.jpg")
ims = [Image.open(D / f"{k:02d}.jpg") for k in range(1, 9)]
sheet = Image.new("RGB", (4 * 432, 2 * 540), "white")
for k, im in enumerate(ims): sheet.paste(im.resize((432, 540)), ((k % 4) * 432, (k // 4) * 540))
sheet.save(D / "all.jpg", quality=85)
cs = Image.new("RGB", (len(COVERS) * 540, 675), "white")
for k, key in enumerate(COVERS): cs.paste(Image.open(C / f"cover_{key}.jpg").resize((540, 675)), (k * 540, 0))
cs.save(C / "cover_compare.jpg", quality=85)
print("ok")
