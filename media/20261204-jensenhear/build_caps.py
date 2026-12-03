"""젠슨 황 상원 청문회: 기사 화면에서 제목·해당 문단만 잘라 흰 여백으로 붙인다."""
from PIL import Image
D = "media/20261204-jensenhear/cand/"
def stack(src, boxes, out, gap=36, pad=(40, 30)):
    im = Image.open(D + src).convert("RGB")
    parts = [im.crop(b) for b in boxes]
    w = max(p.size[0] for p in parts) + pad[0] * 2
    h = sum(p.size[1] for p in parts) + gap * (len(parts) - 1) + pad[1] * 2
    c = Image.new("RGB", (w, h), (255, 255, 255)); y = pad[1]
    for p in parts:
        c.paste(p, (pad[0], y)); y += p.size[1] + gap
    c.save(D + out, quality=92); print(out, c.size)
# 헤럴드경제: 제목(사이트 원래 어두운 띠) + 밴 홀런 질문 문단(2024년 말~올해 초)
stack("herald.jpg", [(430, 285, 1480, 470), (430, 1435, 1500, 1690)], "c_her_period.jpg")
# 헤럴드경제: 크레이머 문단
stack("herald.jpg", [(430, 2205, 1500, 2510)], "c_her_love.jpg")
# 아이뉴스24: 제목 + 밀반입 인정 문단
stack("inews_n.jpg", [(20, 1215, 1240, 1425), (20, 3670, 1240, 3900)], "c_in_smuggle.jpg")
# 헤럴드경제: 상무부 조사·판매 금지 기간에도 관계 지속
stack("herald.jpg", [(430, 1765, 1500, 2125)], "c_her_nosell.jpg")
