"""표지·CTA: 고려대 정문 근조화환 사진(온라인 커뮤니티 확산) + lay one 제목. 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image
from cardnews.render import render
D = Path("media/20261215-kuwreath"); C = D / "cand"
T = os.environ.get("COVER", "시험기간 고려대 정문에 놓인 근조화환\n'\"이대남은 각성하라\"'")
CTA = os.environ.get("CTA", "대자보엔 대자보로\n'근조화환'은 답이 아니다")
files = render([{"t": T, "b": "", "lay": "one", "shade": 0.6, "image": str(C / "cover_bg.jpg")},
                {"t": CTA, "b": "고려대 대자보 논란, 다음에도 이어서 전해드릴게요", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / "01.jpg", quality=94)
Image.open(files[-1]).convert("RGB").save(D / "07.jpg", quality=94)
for f in files: os.remove(f)
(D / "_r").rmdir()
ims = [Image.open(D / f"{k:02d}.jpg") for k in range(1, 8)]
s = Image.new("RGB", (4 * 405, 2 * 506), "white")
for k, im in enumerate(ims): s.paste(im.resize((405, 506)), ((k % 4) * 405, (k // 4) * 506))
s.save(D / "all.jpg", quality=85)
