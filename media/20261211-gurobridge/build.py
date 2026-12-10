"""20261211-gurobridge: 구로 다리 '장난' 사건(12.08) 6장.
표지·CTA = 1번 lay one(KBS CCTV 장면). 2·4·5장 = 4번 영상 stack. 3장 = 5번 타임라인. 저장소 루트에서 실행."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageEnhance, ImageFilter
D = Path("media/20261211-gurobridge"); S = D / "src"
W, H = 1080, 1350

# 표지 배경: KBS CCTV 다리 위 장면(빨간 원 포함), 세로 4:5로 자르고 키움
cv = Image.open(S / "kbs_lift.png").convert("RGB").crop((372, 0, 932, 700)).resize((W, H), Image.LANCZOS)
cv = ImageEnhance.Contrast(cv).enhance(1.12).filter(ImageFilter.UnsharpMask(2, 60, 2))
cv.save(S / "cover_bg.jpg", quality=95)
# 타임라인 배경: 낮 다리 장면 흐리게
tb = Image.open(S / "sbs_bridge_day.png").convert("RGB").crop((30, 375, 720, 806))
from PIL import ImageOps
tb = ImageOps.fit(tb, (W, H)).filter(ImageFilter.GaussianBlur(6))
tb.save(S / "tl_bg.jpg", quality=92)

NOTE = "출처: SBS 8뉴스·KBS·채널A(12.10), 파이낸셜뉴스(12.11) 보도"
spec = [
 {"kind": "stack", "out": str(D / "02.jpg"), "src": "영상: KBS 뉴스(12.10)",
  "frames": [
   {"img": str(S / "kbs_stop.png"), "crop": [240, 0, 1040, 500],
    "sub": "지난 8일 밤 11시 40분쯤\n서울 구로구의 '한 다리 위'"},
   {"img": str(S / "kbs_lift.png"), "crop": [240, 20, 1040, 520],
    "sub": "함께 걷던 남성이 여성을\n'번쩍' 들어 난간 밖으로"}]},
 {"kind": "timeline", "out": str(D / "03.jpg"), "bg": str(S / "tl_bg.jpg"),
  "head": "떨어뜨린 뒤 '1시간'을 서성였습니다",
  "rows": [{"d": "8일 밤", "t": "다리 위에서 범행", "s": "아는 사이인 10대 여성을 난간 밖으로"},
           {"d": "직후", "t": "약 1시간 주변 배회", "s": "CCTV에 그대로 남아"},
           {"d": "이후", "t": "직접 인근 병원으로", "s": "여성은 크게 다쳐 중환자실로"},
           {"d": "9일 새벽", "t": "피해자 가족이 신고", "s": "구로경찰서 수사 시작"},
           {"d": "9일", "t": "자택에서 긴급체포", "s": "살인미수 혐의, 구속영장 신청"}],
  "note": NOTE},
 {"kind": "stack", "out": str(D / "04.jpg"), "src": "영상: KBS·SBS 8뉴스(12.10)",
  "frames": [
   {"img": str(S / "kbs_5m.png"), "crop": [120, 0, 1000, 550],
    "sub": "떨어진 높이는\nKBS '5m', SBS '약 10m'"},
   {"img": str(S / "sbs_under.png"), "crop": [60, 375, 720, 787],
    "sub": "여성은 아직 의식을 찾지 못한 채\n'중환자실'에 있습니다"}]},
 {"kind": "stack", "out": str(D / "05.jpg"), "src": "영상: SBS 8뉴스(12.10)",
  "frames": [
   {"img": str(S / "sbs_arrest.png"), "crop": [60, 375, 720, 787],
    "sub": "20대 남성 A씨는 경찰에\n\"술을 마셔 기억이 잘 안 나지만\""},
   {"img": str(S / "sbs_bridge_day.png"), "crop": [60, 375, 720, 787],
    "sub": "\"'장난'이었다\"\n고 말한 것으로 전해졌습니다"}]},
]
stacks = [s for s in spec if s["kind"] == "stack"]; graphs = [s for s in spec if s["kind"] != "stack"]
(D / "spec.json").write_text(json.dumps(stacks, ensure_ascii=False, indent=1))
(D / "graphics.json").write_text(json.dumps(graphs, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)
subprocess.run([sys.executable, "scripts/graphic_cards.py", str(D / "graphics.json")], check=True)

if os.environ.get("NORENDER"): sys.exit(0)
from cardnews.render import render
COVER = os.environ.get("COVER", "10대 여성 다리 밖으로 던지고\n\"'장난'이었다\"")
CTA_T = os.environ.get("CTA_T", "'장난'이라는 말로\n끝날 일일까요")
CTA_B = os.environ.get("CTA_B", "생각나는 친구에게 보내주세요")
files = render([{"t": COVER, "b": "", "lay": "one", "image": str(S / "cover_bg.jpg"), "shade": float(os.environ.get("SHADE", 0.55)), "shade_top": 0.1},
                {"t": CTA_T, "b": CTA_B, "image": str(S / "tl_bg.jpg")}], str(D / "_r"))
Path(files[0]).replace(D / "01.jpg"); Path(files[1]).replace(D / "06.jpg")
for f in (D / "_r").glob("*"): f.unlink()
(D / "_r").rmdir()
ims = [Image.open(D / f"0{i}.jpg").resize((360, 450)) for i in range(1, 7)]
a = Image.new("RGB", (360 * 3, 450 * 2))
for i, im in enumerate(ims): a.paste(im, ((i % 3) * 360, (i // 3) * 450))
a.save(D / "all.jpg", quality=88)
print("ok")
