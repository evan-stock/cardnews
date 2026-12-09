"""20261210-jiseongo v6s: 사용자 12.10 "6번 양식에서 사진을 4번처럼 위아래로 쓰고 자막 넣는 건". 미색 바탕(6번) + 둥근 흰 테두리 장면 두 개 위아래(그림자) + 장면 안 말자막(4번) + 회색 출처 + 검정 로고 하단. 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R)); sys.path.insert(0, str(R / "scripts"))
from PIL import Image, ImageDraw, ImageFilter
from video_cap_card import frame_img, shade, subtitle, logo, F
D = Path("media/20261210-jiseongo"); FD = D / "cand" / "f"; O = D / "v6s"; O.mkdir(exist_ok=True)
W, H = 1080, 1350; BGC = (247, 246, 242); BW, BH = 1000, 560; X = 40; Y1, Y2 = 70, 660; RAD = 22
TOPCUT = {27: 34, 32: 34}
PAGES = [  # 사용자 12.10 "링크 줬던 거처럼 말하는 거": 자막을 내레이션 문장(습니다체, SBS 자막뉴스 원문)으로
 (79, "대전 도심에서 처음 본 30대 여성을\n살해한 '지성오(32)'", 37, "그의 과거 행적이\n'잇따라' 드러나고 있습니다"),
 (27, "약 10년 전부터 '지노 복서'로\n구독자 '10만 명'을 모은 유튜버로", 32, "한때 '월 2천만 원' 넘는\n수익을 올리기도 했습니다"),
 (49, "하지만 '초등학생 폭행' 논란이\n불거진 뒤 채널을 닫았고", 55, "이후 '폭력적인 성향'을\n드러내기 시작했습니다"),
 (43, "전 여자친구를 흉기로 위협하고\n'안와·갈비뼈 골절'이 될 정도로 폭행해", 61, "구치소에 수감됐던\n전력도 있습니다"),
 (67, "수감 동기는 \"매일 밤\n'정신과 약'을 먹었다\"고 증언했습니다", 73, "\"멀쩡하다가도 갑자기\n'눈빛이 변했다'\"고 합니다"),
 (88, "같은 방 '청주 전 연인 살인범'\n김영우를 깍듯하게 대하며", 82, "'우러러보는' 듯한\n태도까지 보였다고 합니다"),
 (2, "출소 후 일용직을 전전하며\n'2천만 원' 빚에 시달리던 지성오는", 97, "지난 1일 대전 도안동에서\n'강도살인'을 저질렀습니다"),
 (103, "범행 사흘 전부터 포털과 AI에\n'납치 살해', '칼 구입'을 검색했고", 109, "당일 새벽 편의점에서\n흉기를 '미리' 샀습니다"),
 (115, "피해자를 렌터카에 감금한 채\n'61만 원'을 빼앗고", 121, "달아나는 피해자를 쫓아가 살해한 뒤\n'차로 치기까지' 했습니다"),
]
def scene(t, sub):
    k = str(t); base = int(k.rstrip("b"))
    fr = {"img": str(FD / f"f{base}.png")}
    if k.endswith("b"): fr["crop"] = [300, 150, 972, 570]  # 같은 영상 다른 부분(사용자 지적: 같은 사진 반복 금지 → 크게 다르게 자름)
    elif base in TOPCUT: fr["crop"] = [0, TOPCUT[base], 972, 608]
    f = shade(frame_img(fr, (BW, BH)), start=0.45, alpha=170)
    subtitle(f, sub, BH - 40, size=50)
    return f
for i, (a, sa, b, sb) in enumerate(PAGES):
    im = Image.new("RGB", (W, H), BGC)
    m = Image.new("L", (BW, BH), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, BW - 1, BH - 1), RAD, fill=255)
    for (t, sub), y in (((a, sa), Y1), ((b, sb), Y2)):
        sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((X, y + 10, X + BW, y + BH + 10), RAD, fill=60)
        im.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), sh.filter(ImageFilter.GaussianBlur(18)))
        im.paste(scene(t, sub), (X, y), m)
    d = ImageDraw.Draw(im); fs = F("Medium", 22); src = "영상: SBS 뉴스(12.09)"
    d.text((X + BW - 6 - d.textlength(src, font=fs), Y2 + BH + 16), src, font=fs, fill=(140, 142, 148))
    logo(im, 0, H - 40 - 34, 34, alpha=1, center=True, dark=True)
    im.save(O / f"{i + 2:02d}.jpg", quality=93)
Image.open(D / "v2" / "01.jpg").save(O / "01.jpg", quality=95)
ims = [Image.open(O / f"{k:02d}.jpg") for k in range(1, 11)]
sheet = Image.new("RGB", (5 * 360, 2 * 450), "white")
for k, im in enumerate(ims): sheet.paste(im.resize((360, 450)), ((k % 5) * 360, (k // 5) * 450))
sheet.save(O / "all.jpg", quality=85); print("ok")
