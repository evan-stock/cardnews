"""v2 재료 손질(2026.12.18 사용자 지적: 막걸리 게시물 그래픽 틀 재활용 금지 → 참고 bythepulse 구성대로 실제 보도 화면·원본 캡처 중심).
JTBC 보도 화면은 재생 막대를 잘라내고, 연합뉴스 기사·조국 페이스북 캡처는 제목+해당 문단만 흰 여백으로 붙이고 핵심 문장에 빨간 밑줄."""
from PIL import Image, ImageDraw, ImageFont
O = "media/20261218-kbonus/cand/"
RED = (226, 32, 32)
for n in ["jt_kms_speak", "jt_kms_walk", "jt_nam1", "jt_nam_doc", "jt_nam2"]:
    Image.open(O + n + ".jpg").convert("RGB").crop((0, 0, 1456, 752)).save(O + n + "_c.jpg", quality=95)

def underline(im, segs):
    d = ImageDraw.Draw(im)
    for x0, x1, y in segs:
        d.line((x0, y, x1, y), fill=RED, width=5)
    return im

def stack(parts, gap=30, padx=40, pady=40):
    w = max(p.width for p in parts) + 2 * padx
    h = sum(p.height for p in parts) + gap * (len(parts) - 1) + 2 * pady
    c = Image.new("RGB", (w, h), (255, 255, 255)); y = pady
    for p in parts: c.paste(p, (padx, y)); y += p.height + gap
    return c

title = Image.open(O + "yna_title.png").convert("RGB")
p1 = Image.open(O + "yna_p_kms.png").convert("RGB")
p2 = Image.open(O + "yna_p_taiwan.png").convert("RGB")
import os, json
U = json.loads(os.environ.get("U_KMS", "[]"))
underline(p1, U)
stack([title, p1, p2]).save(O + "yna_cap.png")

fb = Image.open(O + "fb_36b.jpg").convert("RGB").crop((20, 0, 1030, 712))
underline(fb, json.loads(os.environ.get("U_36", "[]")))
head = Image.open(O + "fb_head.jpg").convert("RGB").crop((20, 28, 1060, 150))
stack([head, fb], gap=20, padx=20, pady=24).save(O + "fb_36_card.png")
Image.open(O + "fb_cards.jpg").convert("RGB").crop((0, 218, 1316, 880)).save(O + "fb_cards_c.jpg", quality=95)
print("ok")
