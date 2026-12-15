"""표지 후보(답 숨김): 펜 든 손 영상 장면(가로 1080로 거의 원본 크기) + 왼쪽 가운데 캡처 카드 + lay one.
A = 챗GPT에 보낸 질문 카드, B = 펜촉 궤적 복원 첫째 줄만 보이는 카드. 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter
from cardnews.render import render
D = Path("media/20261215-astra-post"); C = D / "cand"; W, H = 1080, 1350
T = "특이점이 온 것 같다는\n'GPT 아스트라 6.3' 근황"

def base():
    f = Image.open(C / "hand3.png").convert("RGB")
    fh = 920; fw = round(900 * fh / 576)  # 1438x920
    f = f.resize((fw, fh), Image.LANCZOS).crop((fw - W, 0, fw, fh))
    bg = Image.new("RGB", (W, H), (8, 8, 10)); bg.paste(f, (0, 0))
    fb = Image.new("L", (W, H), 0); d = ImageDraw.Draw(fb)
    for i in range(140):
        d.line((0, fh - 140 + i, W, fh - 140 + i), fill=int(255 * i / 140))
    d.rectangle((0, fh, W, H), fill=255)
    bg.paste(Image.new("RGB", (W, H), (8, 8, 10)), (0, 0), fb)
    return bg

def card(bg, img, cw, cx, cy):
    img = img.resize((cw, round(img.height * cw / img.width)), Image.LANCZOS)
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).rounded_rectangle((cx + 10, cy + 16, cx + cw + 10, cy + img.height + 16), 22, fill=170)
    bg.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
    fr = Image.new("RGB", (cw + 12, img.height + 12), (255, 255, 255))
    m = Image.new("L", fr.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, fr.width - 1, fr.height - 1), 22, fill=255)
    fr.paste(img, (6, 6)); bg.paste(fr, (cx - 6, cy - 6), m)
    return bg

q = Image.open(C / "fm_prompt.png").convert("RGB").crop((0, 0, 745, 500))
t = Image.open(D / "raw/fm_chat2.png").convert("RGB").crop((20, 320, 722, 478))
t2 = Image.open(D / "raw/fm_chat2.png").convert("RGB").crop((20, 320, 530, 625))
outs = {"A": card(base(), q, 500, 50, 280), "B": card(base(), t, 600, 50, 400), "E": card(base(), t2, 940, 70, 110), "F": card(card(base(), q, 560, 50, 120), t, 700, 330, 560)}
for k, im in outs.items():
    im.save(C / f"cover_{k}_bg.jpg", quality=95)
    files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(C / f"cover_{k}_bg.jpg")},
                    {"t": "x", "b": "", "image": str(C / f"cover_{k}_bg.jpg")}], str(D / "_r"))
    Image.open(files[0]).convert("RGB").save(C / f"cover_{k}.jpg", quality=94)
    for f_ in files: os.remove(f_)
    (D / "_r").rmdir()
cmp = Image.new("RGB", (2 * 540 + 20, 675), "white")
for i, p in enumerate([C / "cover_F.jpg", C / "cover_E.jpg"]):
    cmp.paste(Image.open(p).resize((540, 675)), (i * 560, 0))
cmp.save(C / "cover_compare2.jpg", quality=90)
