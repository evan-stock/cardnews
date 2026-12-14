"""20261214-leeyh: 검사 출신 이영훈 변호사 '조희대 대법원장 탄핵 반대' 쇼츠(12.14 유튜브).
참고 게시물(acmedia 12.14) 구성 그대로: 표지(영상 장면 + 발언 인용) + 4번 stack(두 장면 + 말자막) 7장.
저장소 루트에서 실행. 말자막은 transcribe(y1.srt) 기준 실제 말."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R)); sys.path.insert(0, str(R / "scripts"))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
import numpy as np, cv2
from PIL import Image
from cardnews.render import render
D = Path("media/20261214-leeyh"); C = D / "cand"; C.mkdir(exist_ok=True)
V = str(D / "video/y1.mp4")
S = "영상: 유튜브 '이영훈 변호사'(12.14)"
Y0 = int(os.environ.get("Y0", 480))
CROP = [0, Y0, 1080, Y0 + 675]  # 위 제목 자막(y 280~340)·아래 말자막(y 1180~)을 뺀 얼굴 구간

# (장, [(초, 말자막), (초, 말자막)])  말자막은 실제 말(받아쓰기 시각) 기준
CARDS = [
    (2, [(2.6, "구독자, 팔로워 떨어져 나가고\n광고 안 들어올 거 알면서도 말씀드립니다"),
         (5.6, "저는 조희대 대법원장 탄핵에 '반대'합니다")]),
    (3, [(12.3, "비상계엄, 대통령 재판, 대법관 제청…"),
         (22.6, "길게는 2년, 짧게는 4~5개월 전 일이에요")]),
    (4, [(25.3, "정말 중대한 탄핵 사유라고 판단했다면"),
         (28.2, "그때 바로 탄핵소추를 했어야죠")]),
    (5, [(31.9, "어차피 '내년 6월'이면\n정년퇴임으로 나갈 사람입니다"),
         (58.6, "인용·기각 결과 나오기 전에\n'각하'로 끝날 가능성이 매우 높습니다")]),
    (6, [(64.6, "그럼 탄핵심판 할 필요가 없는 거죠\n책장을 바로 덮는 거예요"),
         (67.0, "그런데 왜 '지금' 했을까요?")]),
    (7, [(36.6, "제 눈에는\n'사법부 길들이기용'으로밖에 안 보입니다"),
         (39.4, "삼권분립인 우리나라에서는\n매우 위험한 행동입니다")]),
    (8, [(72.0, "\"마음에 안 들게 재판하면\n'너희도 탄핵될 수 있어'\""),
         (76.0, "검사들은 이미 그렇게 길들여졌습니다\n'판사들도' 그렇게 될 겁니다")]),
]
def best(t):
    """t ±0.4초에서 눈 뜬(눈 주변 디테일이 가장 많은) 프레임 시각"""
    out = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(max(0, t - 0.4)), "-i", V, "-t", "0.8", "-vf",
                          "fps=10,crop=520:140:280:650,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    fr = np.frombuffer(out, np.uint8).reshape(-1, 140, 520)
    sc = [cv2.Laplacian(f, cv2.CV_64F).var() for f in fr]
    return round(max(0, t - 0.4) + int(np.argmax(sc)) / 10, 2)


spec = []
for n, sc in CARDS:
    fr = [{"video": V, "t": best(t), "crop": CROP, "sub": s} for t, s in sc]
    spec.append({"kind": "stack", "out": str(D / f"{n:02d}.jpg"), "src": S, "frames": fr})
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)

# 표지: 영상 장면 4:5(위 제목 자막 아래부터). 셔츠 위 빨강·흰 말자막은 지운다.
CT = float(os.environ.get("CT", 29.8))
p = C / "cover_src.png"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(CT), "-i", V, "-frames:v", "1", str(p)], check=True)
# 사진을 카드 끝까지 채운다(검은 띠 없음). 셔츠 위 말자막 띠는 바로 아래 셔츠 띠로 덮고 경계를 섞는다.
im = np.array(Image.open(p).convert("RGB")).astype(np.float32)
X0, X1, S0, S1 = 350, 730, 1172, 1252  # 말자막 상자(가운데)만, 바로 아래 같은 폭 셔츠로 덮음
patch = im[S1:S1 + (S1 - S0), X0:X1].copy()
from PIL import ImageFilter
mk = Image.new("L", (X1 - X0, S1 - S0), 0); from PIL import ImageDraw
ImageDraw.Draw(mk).rectangle((14, 10, X1 - X0 - 15, S1 - S0 - 11), fill=255)
w = np.array(mk.filter(ImageFilter.GaussianBlur(7))).astype(np.float32)[..., None] / 255
im[S0:S1, X0:X1] = im[S0:S1, X0:X1] * (1 - w) + patch * w
cy = int(os.environ.get("CY", 372))
Image.fromarray(im[cy:cy + 1350].astype(np.uint8)).save(C / "cover_bg.jpg", quality=95)
COVER = os.environ.get("COVER", "경찰대 수석·반부패부 검사 출신\n대법원장 탄핵 '반대' 이유")
files = render([{"t": COVER, "b": "", "lay": "one", "image": str(C / "cover_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / "01.jpg", quality=94); os.remove(files[0]); Path(files[1]).unlink(); (D / "_r").rmdir()
ims = [Image.open(D / f"{k:02d}.jpg") for k in range(1, 9)]
sheet = Image.new("RGB", (4 * 405, 2 * 506), "white")
for k, im2 in enumerate(ims): sheet.paste(im2.resize((405, 506)), ((k % 4) * 405, (k // 4) * 506))
sheet.save(D / "all.jpg", quality=85)
print("ok")
