"""20261208-soonchae 이삭토스트 알바생 이순채 후속(영상 2개 2,200만 뷰 + 댓글 밈 '1순채'). 표지 lay one + 안쪽 6번(light). CTA 없음.
저장소 루트에서 실행. 캡처는 크롬으로 유튜브 채널·댓글을 직접 열어 찍음(댓글 아이디·프사 흐림, 공식 계정만 그대로)."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image
from cardnews.render import render
D = Path("media/20261208-soonchae"); C = D / "cand"
V1 = "유튜브 「이삭토스트 1인칭 알바생 시점」 댓글"
V2 = "유튜브 「진짜 몰랐음」 댓글"
CARDS = [
    ("02", "channel", "화면: 유튜브 '이순채' 채널(12.08 기준)",
     "영상 딱 2개 올렸는데\n조회수 '2,200만' 넘었다"),
    ("03", "cm_official", f"{V1}(이삭토스트 공식 계정)",
     "본사가 댓글로 등판하더니\n진짜 '500만원' 들고 찾아갔다"),
    ("04", "cm_name", V2,
     "그다음 사람들이 꽂힌 건\n'이름'"),
    ("05", "cm_unit", V2,
     "이젠 다른 매장 직원 실력도\n'0.7순채' 단위로 잰다"),
    ("06", "cm_karina", V1,
     "화제성 비교 대상이\n무려 '산타 카리나'"),
    ("07", "cm_owner", V1,
     "다른 매장 점주라는 댓글까지\n'매출 2배' 늘었다고"),
    ("08", "cm_chair", V2,
     "공감 2.6만 받은 한 줄\n'2대 회장' 서사 시작"),
]
spec = [{"kind": "single", "theme": "light", "out": str(D / f"{n}.jpg"), "cap": str(C / f"{img}.jpg"),
         "fit": "contain", "box_bg": [255, 255, 255], "src": src, "title": t, "box_w": 1000, "cap_max_h": 820}
        for n, img, src, t in CARDS]
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)
COVER = "말없이 토스트만 굽던 이삭 알바생\n결국 '1순채'라는 단위 생김"
files = render([{"t": COVER, "b": "", "lay": "one", "image": str(C / "cover_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
Path(files[0]).replace(D / "01.jpg"); Path(files[1]).unlink(); (D / "_r").rmdir()
N = len(CARDS) + 1
ims = [Image.open(D / f"{k:02d}.jpg") for k in range(1, N + 1)]
sheet = Image.new("RGB", (4 * 540, 2 * 675), "white")
for k, im in enumerate(ims):
    sheet.paste(im.resize((540, 675)), ((k % 4) * 540, (k // 4) * 675))
sheet.save(D / "all.jpg", quality=85)
