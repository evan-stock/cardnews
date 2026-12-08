"""20261208-djrobbery 대전 도안동 강도살인 피의자 지성오 신상공개. 표지 lay one + 안쪽 6번(light) 자료사진 장. CTA 없음.
저장소 루트에서 실행. 사진은 debug shot 기사 화면에서 잘라 cand/ph_*.jpg (워터마크·확대 아이콘 잘라냄)."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageFilter
from cardnews.render import render
D = Path("media/20261208-djrobbery"); C = D / "cand"
CARDS = [
    ("02", "ph_scene", "사진: 대전소방본부(범행 현장 인근 도로변)",
     "12월 1일 저녁 6시, 대전 도안동 골목\n30대 여성이 '흉기'에 찔려 숨졌다"),
    ("03", "ph_car", "사진: 범인이 몬 렌터카 CCTV(독자 제공·연합뉴스)",
     "범인은 피해자가 '처음 본' 남자\n흉기로 위협해 렌터카에 태웠다"),
    ("04", "ph_cctv", "사진: 범행 현장 CCTV(아티브뉴스 보도)",
     "'61만원' 뺏고 돈 더 구해오라 협박\n도망치자 쫓아가 끌고 갔다"),
    ("05", "ph_witness", "사진: JTBC 「사건반장」 방송 화면(목격 주민 촬영)",
     "주민이 카메라를 켜자 '찍어'\n쓰러진 피해자를 차로 치고 달아났다"),
    ("06", "ph_court", "사진: 뉴스1(12.03 영장실질심사)",
     "빚 2천만원에 쫓기던 32세\n대전 고른 이유 '날 몰라봐서'"),
    ("07", "ph_notice", "자료: 대전경찰청 신상정보 공개(12.08)",
     "경찰은 '계획 범행'으로 판단\n얼굴·이름 1월 7일까지 공개"),
]
spec = [{"kind": "single", "theme": "light", "out": str(D / f"{n}.jpg"), "cap": str(C / f"{img}.jpg"),
         "fit": "contain", "box_bg": [255, 255, 255], "src": src, "title": t, "box_w": 1000, "cap_max_h": 820}
        for n, img, src, t in CARDS]
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)
bg = Image.open(C / "ph_mug.jpg").convert("RGB").resize((1080, 1350), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
bg.save(C / "cover_bg.jpg", quality=95)
COVER = "처음 본 여성에게 61만원 뺏고 살해\n32세 '지성오' 얼굴 공개"
files = render([{"t": COVER, "b": "", "lay": "one", "image": str(C / "cover_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
Path(files[0]).replace(D / "01.jpg"); Path(files[1]).unlink(); (D / "_r").rmdir()
ims = [Image.open(D / f"{k:02d}.jpg") for k in range(1, 8)]
sheet = Image.new("RGB", (4 * 540, 2 * 675), "white")
for k, im in enumerate(ims):
    sheet.paste(im.resize((540, 675)), ((k % 4) * 540, (k // 4) * 675))
sheet.save(D / "all.jpg", quality=85)
