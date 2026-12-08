"""20261207-jsh3pump 아프간 여성 취업박람회 면접 '히잡 벗을 수 있어요?' 4번 stack 캐러셀. 저장소 루트에서 실행.
원본: 울산MBC 다큐 「안테바신2」(2024 취업박람회 촬영), 다큐왕국 채널 재업로드. v1.mp4 1080x596, 원본 자막·로고 박힘
→ crop [175,0,980,503]으로 위 로고(인데비신·다큐왕국)와 아래 자막띠를 잘라 16:10, 자막은 원본 자막 그대로 다시 씀."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path("media/20261207-jsh3pump"); V = str(D / "video/v1.mp4")
SRC = "영상: 울산MBC 「안테바신2」"
C = [175, 0, 980, 503]
CARDS = [  # (장, [(시각, 원본 자막), (시각, 원본 자막)])
    ("02", [(9, "외모가 한국하고 다르다 보니까\n'이것도 벗고' 해야 되는데 가능할까요?"),
            (16, "어…\n'안 돼요'")]),
    ("03", [(21, "그러면 호텔 분야에서는\n제약이 많이 따를 것 같은데 어떡해?"),
            (28, "우리는 무슬림 사람이니까\n계속 '히잡 써야' 되기 때문에")]),
    ("04", [(36, "내가 여기서 취직을 해야 되잖아요?\n'한국 문화에 들어가야' 되잖아요?"),
            (49, "그걸 자기가 어느 정도\n'맞춰야' 될 것 같은데 어떡해")]),
    ("05", [(64, "히잡은 무슬림 여성에게 있어\n'모든 것'을 상징하며"),
            (72, "앞으로 직장을 구하는 데 있어서\n'가장 큰 고민' 중 하나일 것입니다")]),
]
spec = [{"kind": "stack", "out": str(D / f"{n}.jpg"), "src": SRC,
         "frames": [{"video": V, "t": t, "crop": C, "sub": s} for t, s in fr]} for n, fr in CARDS]
spec.append({"kind": "single", "out": str(D / "06.jpg"), "video": V, "t": 75, "crop": C,
             "src": "영상: 울산MBC 「안테바신2」(2024년 부산 취업박람회)",
             "title": "울산과학대 다니는 '아프간 출신' 조흐라 씨\n한국 취업 위해 박람회에 나섰다"})
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)
COVER = "한국에서 취업하고 싶은 이슬람 여성이\n'절대 포기 못하는 것'"
CTA = "히잡 쓰고 호텔 프런트\n'여러분 생각은?'"
CTA_B = "다음엔 외국인 취업 실제 조건을 이어서 올립니다"
files = render([{"t": COVER, "b": "", "lay": "one", "f1": "PretendardT", "image": str(D / "cand/coverG.jpg")},
                {"t": CTA, "b": CTA_B, "image": str(D / "cand/coverG.jpg")}], str(D / "_r"))
Path(files[0]).replace(D / "01.jpg"); Path(files[1]).replace(D / "07.jpg"); (D / "_r").rmdir()
