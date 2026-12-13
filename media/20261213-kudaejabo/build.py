"""20261213-kudaejabo 고려대 '조희대 탄핵 반대' 대자보 게시판 훼손 논란(12.13 사진 확산, 한국경제 보도).
표지·2장·마지막 장 lay one(1번) + 안쪽 5번 그래픽 장. 저장소 루트에서 실행. PICK=A|B|C 로 표지 고름."""
import json, os, subprocess, sys, shutil
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image
from cardnews.render import render

D = Path("media/20261213-kudaejabo"); C = D / "cand"
P1, P2 = str(C / "p1.jpg"), str(C / "p2.jpg")

COVERS = {"A": "고려대 '조희대 탄핵 반대' 대자보 붙자\n하룻밤 새 '벌어진 일'",
          "B": "\"삼권은 띄어 써야\" 대자보 붙은 고려대\n밤사이 '갈기갈기'",
          "C": "탄핵 반대 대자보 10여 장 붙은 게시판\n다음 날 '바닥에서' 발견"}
SLIDE2 = {"sub": "13일 온라인에 퍼진 사진", "t": "게시판은 텅 비고\n바닥엔 '찢긴 종이'",
          "b": "고려대 교내 게시판 앞 보도에 구겨지고 찢긴 대형 종이 10여 장이 흩어져 있습니다. 유리 안엔 테이프 자국만 남았습니다.",
          "image": P2}
CTA = {"t": "종이는 찢겨도\n'목소리'는 안 찢긴다", "b": "생각나는 친구에게 보내주세요", "image": P1}

for k, t in COVERS.items():
    files = render([{"t": t, "b": "", "lay": "one", "image": P1, "shade": 1.0},
                    {**SLIDE2, "image": P2}, CTA], str(D / "_r"))
    shutil.copy(files[0], C / f"cover_{k}.jpg")
    if k == "A":
        shutil.copy(files[1], D / "02.jpg"); shutil.copy(files[2], D / "07.jpg")
    for f in files: Path(f).unlink()
(D / "_r").rmdir()
shutil.copy(C / f"cover_{os.environ.get('PICK', 'A')}.jpg", D / "01.jpg")

G = [
 {"kind": "timeline", "out": str(D / "03.jpg"), "bg": P1,
  "head": "사흘 사이 '이 게시판'에서",
  "rows": [{"d": "12.10", "t": "대법원장 탄핵소추 가결", "s": "찬성 169표, 조희대 대법원장 직무 정지"},
           {"d": "12.11", "t": "고려대에 반대 대자보 10여 장", "s": "총학 비대위·전 총학생회장·재학생 이름으로"},
           {"d": "12.13", "t": "게시판 훼손 사진 확산", "s": "밤사이 찢긴 종이가 바닥에"}],
  "note": "출처: 조선일보(12.11), 한국경제(12.13) 보도"},
 {"kind": "quote", "out": str(D / "04.jpg"), "bg": P2, "sub": "찢기기 전 붙어 있던 글",
  "bubbles": [{"who": "김서영 전 총학생회장 (12·3 계엄 규탄 학생총회 주도)", "t": "삼권은 띄어 써야 합니다"},
              {"who": "경영학과 22학번 '반성문'", "t": "당파적 이익에 눈이 멀어 통과시킨\n탄핵소추안은 묵과할 수 없는 부정"}],
  "title": "2년 전 계엄 반대했던 학생들이\n이번엔 '탄핵 반대'",
  "note": "출처: 한국경제(12.13), 조선일보(12.11) 보도 속 대자보 문구"},
 {"kind": "table", "out": str(D / "05.jpg"), "bg": P1,
  "kicker": "아직 남은 물음표", "head": "누가, 왜\n'찢었나'",
  "rows": [{"k": "찢은 사람", "v": "'아직 모른다'"},
           {"k": "이유", "v": "알려진 것 없음"},
           {"k": "찢긴 종이", "v": "전부 탄핵 대자보인지 불분명"},
           {"k": "다른 가능성", "v": "기간 끝난 게시물 정리?"}],
  "foot": "허락 없이 훼손하면 형법상 '재물손괴죄'",
  "note": "출처: 한국경제(12.13) 보도"},
 {"kind": "versus", "out": str(D / "06.jpg"), "bg": P2, "sub": "지금 대학가는",
  "left": {"h": "탄핵 반대", "items": ["고려대·연세대·이화여대", "한양대·중앙대·동아대", "대구과학고 첫 고교 선언"], "mark": "·"},
  "right": {"h": "탄핵 찬성", "items": ["건국대 '학생 그룹'", "(노동자연대) 대자보"], "mark": "·"},
  "title": "대자보로 '맞붙은' 캠퍼스",
  "note": "출처: 한국경제(12.12·12.13), 이투데이(12.11) 보도"},
]
(D / "graphics.json").write_text(json.dumps(G, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/graphic_cards.py", str(D / "graphics.json")], check=True)

ims = [Image.open(D / f"{k:02d}.jpg") for k in range(1, 8)]
sheet = Image.new("RGB", (4 * 432, 2 * 540), "white")
for k, im in enumerate(ims): sheet.paste(im.resize((432, 540)), ((k % 4) * 432, (k // 4) * 540))
sheet.save(D / "all.jpg", quality=85)
cs = Image.new("RGB", (len(COVERS) * 540, 675), "white")
for k, key in enumerate(COVERS): cs.paste(Image.open(C / f"cover_{key}.jpg").resize((540, 675)), (k * 540, 0))
cs.save(C / "cover_compare.jpg", quality=85)
print("ok")
