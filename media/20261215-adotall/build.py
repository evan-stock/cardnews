"""20261215-adotall: 정부 '모두의AI' SKT 에이닷올, 최태원 회장 관련 질문만 막았다가 풀림(12.14~15 이용자 캡처).
표지 lay one(최태원 누끼 + 차단 답변 캡처 카드) + 안쪽 6번(light) + 누리꾼 반응(react_light). 저장소 루트에서 실행.
틀은 media/20261214-choiminseo/build.py."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R)); sys.path.insert(0, str(R / "scripts"))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter
from cardnews.render import render
D = Path("media/20261215-adotall"); C = D / "cand"
W, H = 1080, 1350
S_CL = "출처: 클리앙 이용자 게시물(12.15 오전)"
S_SNS = "출처: SNS 이용자 게시물(12.14 오후 6:31 화면)"


def crop(name, box, out):
    Image.open(C / name).convert("RGB").crop(box).save(C / out); return str(C / out)


def side(a, b, out, w=490, gap=20, bg=(32, 32, 32)):
    A = Image.open(C / a[0]).convert("RGB").crop(a[1]); B = Image.open(C / b[0]).convert("RGB").crop(b[1])
    A = A.resize((w, round(A.height * w / A.width)), Image.LANCZOS); B = B.resize((w, round(B.height * w / B.width)), Image.LANCZOS)
    im = Image.new("RGB", (2 * w + gap, max(A.height, B.height)), bg); im.paste(A, (0, 0)); im.paste(B, (w + gap, 0))
    ImageDraw.Draw(im).line((w + gap // 2, 0, w + gap // 2, im.height), fill=(70, 70, 70), width=2)
    im.save(C / out); return str(C / out)


def stack(a, b, out, w=756, gap=24, bg=(255, 255, 255)):
    A = Image.open(C / a[0]).convert("RGB").crop(a[1]); B = Image.open(C / b[0]).convert("RGB").crop(b[1])
    A = A.resize((w, round(A.height * w / A.width)), Image.LANCZOS); B = B.resize((w, round(B.height * w / B.width)), Image.LANCZOS)
    im = Image.new("RGB", (w, A.height + gap + B.height), bg); im.paste(A, (0, 0)); im.paste(B, (0, A.height + gap))
    ImageDraw.Draw(im).line((30, A.height + gap // 2, w - 30, A.height + gap // 2), fill=(225, 225, 225) if bg[0] > 128 else (70, 70, 70), width=2)
    im.save(C / out); return str(C / out)


def card(n, cap, title, src, sub="", box_w=1000, mh=760, ts=58, bg=(255, 255, 255)):
    return {"kind": "single", "theme": "light", "out": str(D / f"{n:02d}.jpg"), "cap": cap, "fit": "contain",
            "box_bg": list(bg), "pad": 0, "src": src, "title": title, "sub": sub, "box_w": box_w, "cap_max_h": mh, "title_size": ts}


spec = [
    card(2, crop("c0_clien_main.png", (0, 195, 840, 1152), "s02.png"),
         "'최태원 소송' 물으니 \"부적절한 표현\"\n이재용 소송은 '술술' 답했다", S_CL + " · 오전 9:29 화면",
         sub="12.15 문 연 정부 '모두의AI' · SKT 에이닷올", box_w=760, mh=880),
    card(3, crop("user_cap.webp", (0, 2049, 1280, 3392), "s03.png"),
         "'최태원 이혼' 물으니 \"부적절한 표현\"\n이부진 이혼은 '재산분할액'까지 답했다", "출처: 에이닷올 이용자 화면(12.15 오전 10:17)", box_w=740, mh=920, bg=(19, 19, 21)),
    card(4, stack(("x1_nosoyoung.jpg", (25, 40, 857, 625)), ("x2_kimhy.jpg", (25, 40, 857, 400)), "s04.png", w=832, bg=(32, 32, 32)),
         "최태원 노소영엔 소송 얘기까지\n최태원 김희영엔 \"'답변할 수 없는 내용'\"", S_SNS, box_w=760, mh=900, bg=(32, 32, 32)),
    card(5, crop("x3_bullyun.jpg", (25, 423, 857, 948), "s05.png"),
         "'최태원 불륜'엔 \"저는 불법적인 주제에\n대해 '대화할 수 없습니다'\"", S_SNS, box_w=1000, bg=(32, 32, 32)),
    card(6, crop("c1_1025.jpg", (0, 190, 756, 885), "s06.png"),
         "\"'언급하지 않도록' 학습되었습니다\"\n\"다른 AI는 말해주던데\" 따지자 그제야", S_CL + " 댓글 · 오전 10:25 화면", box_w=880, mh=800),
    card(7, stack(("c2_1027.jpg", (0, 0, 964, 368)), ("c3_1036.jpg", (0, 250, 756, 582)), "s07.png"),
         "10시 27분까지도 막혔는데\n10시 36분엔 '정상 답변'", S_CL + " 댓글 · 위 10:27 / 아래 10:36 화면", box_w=1000, mh=870),
]
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)

subprocess.run([sys.executable, str(D / "cover2.py")], check=True)  # 12.15 사용자: 투샷 표지로 교체
react = [{"out": str(D / "08.jpg"), "sub": "커뮤니티·SNS 반응",
          "items": ["이게 무슨 모두의 AI예요 ㅋㅋㅋㅋ",
                    "엄청 똑똑하네...",
                    "긁으면 됩니다",
                    "어 나 이거 경험해본 적 있는데?!",
                    "중국 따라하기는 역시"],
          "title": "'모두의 AI'인데 회장님 얘기는 '금지'?",
          "note": "출처: 클리앙 댓글·SNS 이용자 반응(12.14~15), 표현 일부 줄임"}]
(D / "react.json").write_text(json.dumps(react, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)
N = 8
ims = [Image.open(D / f"{k:02d}.jpg") for k in range(1, N + 1)]
sheet = Image.new("RGB", (4 * 405, 2 * 506), "white")
for k, im in enumerate(ims): sheet.paste(im.resize((405, 506)), ((k % 4) * 405, (k // 4) * 506))
sheet.save(D / "all.jpg", quality=85)
print("ok")
