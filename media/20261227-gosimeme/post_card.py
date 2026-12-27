"""커뮤니티 글(제목·조회·추천·사진·본문)을 원문 그대로 흰 바탕 캡처 모양으로 옮긴다. 글쓴이·사이트 이름은 뺀다."""
from PIL import Image, ImageDraw, ImageFont
C = "media/20261227-gosimeme/cand/"; D = "./assets/fonts/Pretendard-"
f = lambda w, s: ImageFont.truetype(D + w + ".otf", s)
def make(out, title, meta, pics, body):
    W, x = 1040, 32; w = W - 2 * x
    ps = [p.resize((w, round(p.height * w / p.width)), Image.LANCZOS) for p in pics]
    H = 158 + sum(p.height for p in ps) + 14 * (len(ps) - 1) + 106
    im = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(im)
    d.text((x, 26), title, font=f("ExtraBold", 50), fill=(17, 17, 17))
    cx = x
    for t, b in meta:
        ft = f("SemiBold" if b else "Medium", 26); d.text((cx, 98), t, font=ft, fill=(110, 110, 110)); cx += d.textlength(t, font=ft)
    d.line((x, 142, W - x, 142), fill=(215, 215, 215), width=2)
    y = 158
    for p in ps: im.paste(p, (x, y)); y += p.height + 14
    d.text((x, y + 14), body, font=f("Medium", 46), fill=(17, 17, 17))
    im.save(C + out); print(out, im.size)
def meta(dt, a, b, c): return [(dt + "   조회 수 ", 0), (a, 1), ("   추천 수 ", 0), (b, 1), ("   댓글 ", 0), (c, 1)]
o = lambda n: Image.open(C + n).convert("RGB")
make("mbc_state.png", "지금 MBC 상태", meta("2026.12.27 14:09", "412230", "1756", "142"), [o("mbc_state_src.webp")], "이때와 달라지지않았음")
# 원글 사진 두 장 중 둘째 장만(위 검은 여백은 자름)
b = o("mbc_why2.webp"); b = b.crop((0, 58, b.width, b.height))
make("mbc_why.png", "mbc가 10대들한테 쳐맞는 이유", meta("2026.12.27 14:01", "379080", "1709", "321"), [b], "지들이 자초한거임ㅋㅋ")
