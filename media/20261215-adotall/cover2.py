"""20261215-adotall 표지 v2 (12.15 사용자: 최태원·김희영 투샷 + 제미나이로 자연스럽게 + 제목 교체).
배경 = 데일리안 게재 게티이미지코리아 사진(2023.10.14 파리 행사)을 크롬 제미나이 웹(규리 계정)으로 화질 개선·배경 로고 제거·4:5 재구성(cand/twoshot_gemini.jpg).
에이닷올 '최태원 김희영' 답변 캡처 카드를 머리 위 빈 벽에 두고, 두 사람 누끼가 카드 아래 끝을 덮게. 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter
from cardnews.render import render
D = Path("media/20261215-adotall"); C = D / "cand"; W, H = 1080, 1350
bg = Image.open(C / "twoshot_gemini.jpg").convert("RGB").resize((W, H))
mk = C / "twoshot_mask_final.png"  # 12.15 제미나이 초록 배경판에서 뽑은 매트(경계 깔끔)
if not mk.exists():
    from rembg import remove, new_session
    remove(bg, session=new_session("u2net_human_seg"), only_mask=True).save(mk)
pm = Image.open(mk).convert("L")
card = Image.open(C / "x2_kimhy.jpg").convert("RGB").crop((25, 40, 857, 395))
cw = int(os.environ.get("CW", 560)); card = card.resize((cw, round(card.height * cw / card.width)), Image.LANCZOS)
cx0 = int(os.environ.get("CX0", (W - cw) // 2)); cy0 = int(os.environ.get("CTOP", 40))
cm = Image.new("L", card.size, 0); ImageDraw.Draw(cm).rounded_rectangle((0, 0, card.width - 1, card.height - 1), radius=24, fill=255)
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx0, cy0 + 16, cx0 + cw, cy0 + card.height + 16), radius=24, fill=140)
cover = bg.copy()
cover.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(22)))
cover.paste(card, (cx0, cy0), cm)
s2 = Image.new("L", (W, H), 0); s2.paste(pm.point(lambda v: int(v * .45)), (16, 12))
cover.paste(Image.new("RGB", (W, H)), (0, 0), s2.filter(ImageFilter.GaussianBlur(22)))
cover.paste(bg, (0, 0), pm)
cover.save(C / "cover2_bg.jpg", quality=95)
COVER = os.environ.get("COVER", "정부 AI에 최태원 소송 묻자\n'\"언급하지 않도록 학습되었습니다\"'")  # 12.15 제목 스레드 1순위(이혼→소송: 그 답은 '최태원 소송' 질문에 나옴)
files = render([{"t": COVER, "b": "", "lay": "one", "image": str(C / "cover2_bg.jpg"), "shade": float(os.environ.get("SHADE", 0.5)), "shade_top": 0.6},
                {"t": "x", "b": "", "image": str(C / "cover2_bg.jpg")}], str(D / "_r"))
out = os.environ.get("OUT", str(D / "01.jpg"))
Image.open(files[0]).convert("RGB").save(out, quality=94); os.remove(files[0]); Path(files[1]).unlink(); (D / "_r").rmdir()
print(out)
