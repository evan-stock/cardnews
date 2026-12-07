"""20261207-kiyosaki 전체 렌더: 1 표지(lay one) + 2~8 6번 흰 캡처 장 + 9 CTA. 사용: python build.py [표지안 A|B|C]"""
import os, sys, shutil
from pathlib import Path
R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path(__file__).resolve().parent
C = D / "cand"
COVERS = {
 "A": "'폭락 때 파는 건 가난한 사람'이라더니\n부자아빠, 코인 '100% 매도'",
 "B": "2주 전엔 '더 산다', 오늘은 '다 팔았다'\n부자아빠의 '오락가락' 비트코인",
 "C": "산다→다 팔았다→또 산다\n부자아빠 '비트코인 일주일'",
}
which = sys.argv[1] if len(sys.argv) > 1 else "all"
face = str(C / "cover_face.jpg")
if which == "all":
    for k, t in COVERS.items():
        f = render([{"t": t, "b": "", "lay": "one", "image": face}], str(D / "_r"))[0]
        Path(f).replace(C / f"cover_{k}.jpg")
    (D / "_r").rmdir(); sys.exit()
slides = [{"t": COVERS[which], "b": "", "lay": "one", "image": face}]
for n in range(2, 9):
    slides.append({"t": "", "b": "", "raw": True, "image": str(C / f"w{n:02d}.jpg")})
slides.append({"t": "'폭락 때 파는 건 가난한 사람'\n그 말, 본인한테 먼저 했어야", "b": "부자아빠 믿고 코인 산 친구에게 보내주세요", "image": face})
files = render(slides, str(D / "_r"))
for i, f in enumerate(files, 1):
    Path(f).replace(D / f"{i:02d}.jpg")
shutil.rmtree(D / "_r", ignore_errors=True)
