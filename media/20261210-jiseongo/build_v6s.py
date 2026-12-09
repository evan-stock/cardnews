"""20261210-jiseongo v6s: 사용자 12.10 "6번 양식에서 사진을 4번처럼 위아래로 쓰고 자막 넣는 건". 미색 바탕(6번) + 둥근 흰 테두리 장면 두 개 위아래(그림자) + 장면 안 말자막(4번) + 회색 출처 + 검정 로고 하단. 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R)); sys.path.insert(0, str(R / "scripts"))
from PIL import Image, ImageDraw, ImageFilter
from video_cap_card import frame_img, shade, subtitle, logo, F
D = Path("media/20261210-jiseongo"); FD = D / "cand" / "f"; O = D / "v6s"; O.mkdir(exist_ok=True)
W, H = 1080, 1350; BGC = (247, 246, 242); BW, BH = 1000, 560; X = 40; Y1, Y2 = 70, 660; RAD = 22
TOPCUT = {27: 34, 32: 34}
PAGES = [
 (79, "대전 도심 강도살인 피의자\n'지성오(32)'", 37, "그의 과거가 잇따라\n'드러나고' 있다"),
 (27, "약 10년 전 '지노 복서'\n구독자 '10만 명' 유튜버", 32, "우울증 이기려 시작한 복싱\n한때 '월 2천만 원' 수익"),
 (49, "주변인에 따르면 '초등생 폭행'\n논란 뒤 채널을 폐쇄", 55, "경제적·정신적 타격 뒤\n'폭력 성향'을 드러냈다"),
 (43, "전 여자친구를 흉기로 위협\n'안와·갈비뼈 골절' 폭행", 61, "그 일로 구치소에\n'수감'됐던 전력"),
 (67, "수감 동기 \"매일 밤\n'정신과 약'을 먹었다\"", 73, "\"멀쩡하다가도 갑자기\n'눈빛이 변했다'\""),
 (88, "같은 방 '청주 전 연인 살인범'\n김영우를 깍듯하게 대하며", 82, "'우러러보는' 듯한\n태도를 보였다"),
 (2, "출소 후 일용직 전전\n사채·카드론 '2천만 원' 빚", 97, "12월 1일 대전 도안동\n'계획적 강도살인'"),
 (103, "범행 사흘 전 포털·AI에\n'납치 살해' '칼 구입' 검색", 109, "당일 새벽 편의점에서\n흉기를 '미리' 샀다"),
 (115, "렌터카에 감금한 채\n'61만 원'을 빼앗고", 121, "달아나는 피해자를 쫓아가 살해\n'차로 치기까지'"),
]
def scene(t, sub):
    fr = {"img": str(FD / f"f{t}.png")}
    if t in TOPCUT: fr["crop"] = [0, TOPCUT[t], 972, 608]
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
