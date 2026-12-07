"""20261207-nukesim 미·러 핵전쟁 시뮬레이션(Future of Life Institute, 2023.6.29) 4번 stack 캐러셀. 저장소 루트에서 실행.
원본 v1.mp4(1280x720, 영어 자막 박힘) → crop [160,0,1120,600]으로 자막띠 아래쪽을 잘라 16:10."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path("media/20261207-nukesim"); V = str(D / "video/v1.mp4")
SRC = "영상: Future of Life Institute(2023.6)"
C = [160, 0, 1120, 600]
CARDS = [  # (장, [(시각, 자막), (시각, 자막)])
    ("02", [(16, "한쪽이 핵미사일을 쏘면\n상대는 '맞기 전에' 맞받아 쏜다"),
            (26, "미 잠수함 미사일은 '약 10분' 뒤 러시아에\n러시아 미사일은 몇 분 뒤 미국에")]),
    ("03", [(36.5, "첫 공격은 하늘 높이 터뜨리는 'EMP'\n전자기기·전력망이 타버린다"),
            (58, "지상에서 쏜 대륙간탄도미사일은\n도착까지 '약 30분'")]),
    ("04", [(77, "폭발마다 '태양 중심'만큼\n뜨거운 불덩이가 생긴다"),
            (86, "가까이 있던 사람은 '증발'하고\n멀리 있으면 불이 붙고 눈이 먼다")]),
    ("05", [(94, "영국·프랑스도 나토 조약으로 미국 편\n그래서 러시아는 '그들도' 친다"),
            (108, "도시는 '화염 폭풍'에 휩싸이고\n아스팔트는 녹아 '불붙는 액체'가 된다")]),
    ("06", [(138, "그런데 최악은 폭발도 방사능도 아닌\n'핵겨울'이다"),
            (144, "검은 연기가 성층권까지 올라가\n'최대 10년' 햇빛을 가린다")]),
    ("07", [(172, "한여름에도 미국 캔자스 농지가\n'약 20도' 떨어지고"),
            (178, "다른 지역은 '거의 두 배'\n더 추워진다")]),
    ("08", [(182.5, "연구 결과 '50억 명 이상'이\n굶어 죽을 수 있다"),
            (188.5, "미국·유럽·러시아·중국은\n'약 99%'가 굶주림으로 숨진다")]),
]
spec = [{"kind": "stack", "out": str(D / f"{n}.jpg"), "src": SRC,
         "frames": [{"video": V, "t": t, "crop": ([250, 0, 1210, 600] if 70 < t < 110 else C), "sub": s} for t, s in fr]} for n, fr in CARDS]
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)
COVER = "과학자들이 재현한 미·러 핵전쟁\n폭발보다 '더 무서운 것'"
CTA = "승자는 없다\n'패자만' 남을 뿐"
CTA_B = "다음엔 한국은 버틸 수 있는지 이어서 올립니다"
files = render([{"t": COVER, "b": "", "lay": "one", "image": str(D / "cand/cover.jpg")},
                {"t": CTA, "b": CTA_B, "image": str(D / "cand/cover.jpg")}], str(D / "_r"))
Path(files[0]).replace(D / "01.jpg"); Path(files[1]).replace(D / "09.jpg"); (D / "_r").rmdir()
