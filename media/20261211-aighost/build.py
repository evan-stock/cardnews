"""20261211-aighost: AI 안경 쓰고 흉가 간 유튜버, AI가 '귀신 형체'를 말함 (Extreme han 유튜브 12.11).
표지·CTA = 1번 lay one. 2~10장 = 4번 영상 stack/single. 저장소 루트에서 실행.
영상: 맥북 도우미 구간 받기 — aighost(9:40~11:20) c(11:20~12:50) b(17:30~19:10) d(19:10~20:30)."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageEnhance, ImageFilter, ImageOps
D = Path("media/20261211-aighost"); S = D / "src"; S.mkdir(exist_ok=True)
V = {"a": "media/20261211-aighost/video/y1.mp4", "c": "media/20261211-aighost-c/video/y1.mp4",
     "b": "media/20261211-aighost-b/video/y1.mp4", "d": "media/20261211-aighost-d/video/y1.mp4"}
W, H = 1080, 1350
CROP = [120, 40, 1040, 615]  # 원본 박힌 자막(아래)·'AI는 실수할 수 있습니다' 문구(오른쪽 위) 잘라냄, 16:10
SRC = "영상: 유튜브 Extreme han(12.11)"

def fr(k, t, sub, **kw):
    d = {"video": V[k], "t": t, "crop": kw.pop("crop", CROP), "sub": sub}; d.update(kw); return d

def grab(k, t, out):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", V[k], "-frames:v", "1", "-q:v", "1", str(out)], check=True)
    return out

spec = [
 {"kind": "stack", "out": str(D / "02.jpg"), "src": SRC, "frames": [
   fr("a", 74, "로키드, 여기서 지금\n'소리'가 났거든?"),
   fr("a", 79, "AI: 파란색 상의를 입은 형체가\n'몸을 숙이고' 있어요")]},
 {"kind": "stack", "out": str(D / "03.jpg"), "src": SRC, "frames": [
   fr("a", 90, "여자야? 남자야?\n몇 살처럼 보여?"),
   fr("c", 3.5, "AI: 20대 중반 여자가\n'당신을 바라보고' 있어요")]},
 {"kind": "stack", "out": str(D / "04.jpg"), "src": SRC, "frames": [
   fr("c", 29, "AI: TV 앞에 '쪼그려 앉아'\n당신을 바라보고 있어요"),
   fr("c", 37.5, "AI: 여기서 '나가는 게'\n좋을 것 같아요", crop=[160, 60, 1040, 610])]},
 {"kind": "stack", "out": str(D / "05.jpg"), "src": SRC, "frames": [
   fr("c", 63, "이게 저는 '못 보는' 거잖아요\n지금"),
   fr("c", 69, "아무도 없는데 '주차 센서'로\n사물을 감지한다고 하잖아요")]},
 {"kind": "stack", "out": str(D / "06.jpg"), "src": SRC, "frames": [
   fr("b", 5, "AI: 보이지 않는 것들도\n제가 '감지'할 수 있어요"),
   fr("b", 35, "지금 이 지하실에서\n한기가 '엄청' 올라와요")]},
 {"kind": "stack", "out": str(D / "07.jpg"), "src": SRC, "frames": [
   fr("b", 62, "로키드, 지금 '지하실'로\n내려왔어"),
   fr("b", 86, "몇 명 있어?")]},
 {"kind": "stack", "out": str(D / "08.jpg"), "src": SRC, "frames": [
   fr("b", 90.5, "AI: 셀 수 없을 정도로\n'정말 많이' 있어요"),
   fr("b", 96, "지금 내 눈에는 안 보이거든?\n'너만' 느낄 수 있는 거지?")]},
 {"kind": "stack", "out": str(D / "09.jpg"), "src": SRC, "frames": [
   fr("d", 6, "일단 여기는\n'느낌이 좋지 않아요'", crop=[160, 60, 1040, 610]),
   fr("d", 38, "혹시나 '야간 투시경'을\n가져왔습니다")]},
 {"kind": "single", "out": str(D / "10.jpg"), "video": V["d"], "t": 68, "crop": CROP,
  "cap_sub": "아까 여기 있었지, 그 형체가", "src": SRC,
  "title": "사람 눈엔 안 보이는데\nAI만 본 '형체', 믿으시나요?"},
]
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)

if os.environ.get("NORENDER"): sys.exit(0)
from cardnews.render import render
# 표지 배경: AI가 '여자가 바라보고 있다'고 한 문 안쪽 장면(11:23) — 4:5로 문틈+방 안쪽
cv = Image.open(grab("c", 3.5, S / "door.jpg")).convert("RGB").crop((380, 0, 884, 630)).resize((W, H), Image.LANCZOS)
cv = ImageEnhance.Contrast(cv).enhance(1.08).filter(ImageFilter.UnsharpMask(2, 60, 2))
cv.save(S / "cover_bg.jpg", quality=95)
# CTA 배경: 지하실 장면
cb = Image.open(grab("b", 81, S / "base.jpg")).convert("RGB").crop((120, 40, 1040, 615))
ImageOps.fit(cb, (W, H)).filter(ImageFilter.GaussianBlur(6)).save(S / "cta_bg.jpg", quality=92)
COVER = os.environ.get("COVER", "흉가 지하실 \"몇 명 있어?\" 묻자\nAI \"'셀 수 없을 정도로'\"")
CTA_T = os.environ.get("CTA_T", "흉가 좋아하는 친구에게\n보내주세요")
CTA_B = os.environ.get("CTA_B", "팔로우하면 매일 화제 소식")
react = [{"kind": "reactions", "out": str(D / "11.jpg"), "bg": str(S / "cta_bg.jpg"), "sub": "유튜브 댓글 반응",
  "items": ["지하실에 사람 형체 여러 개가 쳐다보고 있다고 말한 게\n진짜 이 영상 중에 제일 무서웠네요",
            "ai가 주인님 성향 맞춰서 구라도 치고\n잘 놀아주네 ㅋㅋㅋ",
            "지하실에서 어지간한 사람이었으면\n소리 지르면서 뛰쳐 올라왔음..ㅠㅋㅋㅋㅋ",
            "영안이 트인 사람과 ai 안경을 쓰고\n흉가 체험 가는 콘텐츠 어떨까요?",
            "기술력이 더 발전해서 귀신을\n과학으로 해석할 수 있는 날이 오길"],
  "title": "AI가 본 건 '귀신'일까 '착각'일까", "note": "출처: 유튜브 Extreme han 영상 댓글(12.11)"}]
(D / "react.json").write_text(json.dumps(react, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/graphic_cards.py", str(D / "react.json")], check=True)
files = render([{"t": COVER, "b": "", "lay": "one", "image": str(S / "cover_ai.jpg"), "shade": float(os.environ.get("SHADE", 0.55)), "shade_top": 0.1}], str(D / "_r"))
Path(files[0]).replace(D / "01.jpg")
for f in (D / "_r").glob("*"): f.unlink()
(D / "_r").rmdir()
ims = [Image.open(D / f"{i:02d}.jpg").resize((360, 450)) for i in range(1, 12)]
a = Image.new("RGB", (360 * 4, 450 * 3))
for i, im in enumerate(ims): a.paste(im, ((i % 4) * 360, (i // 4) * 450))
a.save(D / "all.jpg", quality=88)
print("ok")
