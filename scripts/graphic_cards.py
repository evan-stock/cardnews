"""장 유형별 그래픽 카드 (2026.11.26, 사용자 선택: ho.ongs_ '로리 황 입장문' 게시물 디자인 방향).
1080x1350. 공통 틀: 배경(표지 사진 흑백·흐리고 아주 어둡게, 없으면 검정) → 가운데 노란 꼬리표(sub) → 그래픽 →
가운데 결론 1~2줄(title, '강조' 노랑) → 회색 각주(note) → 하단 로고. 내용 묶음은 세로 가운데로 자동 배치.
우리 브랜드로 바꾼 점: 강조색은 노랑(#FFD84D)만(빨강·주황 안 씀), Pretendard, today.worthy 로고.
사용: python scripts/graphic_cards.py spec.json   (spec = 장 리스트)

유형(kind)과 필드
- number   : 큰 숫자.        big("30"), unit("배", 노랑, 선택), desc(회색 설명 줄, 선택)
- versus   : 두 칸 비교.      left{"h","items","mark"}, right{"h","items","mark"} (왼쪽 노랑 윗줄, 오른쪽 회색)
- bars     : 막대 비교.       bars:[{"label","value_text","ratio":0~1}] (첫 막대 노랑, 나머지 회색)
- timeline : 타임라인.        head(왼쪽 큰 제목), rows:[{"d","t","s"}], 마지막 d가 "지금"이면 회색
- quote    : (옛) 말풍선 인용. 사진이 있으면 faces를 쓴다.     bubbles:[{"who","t"} 또는 "발언"] 최대 2(지그재그), face/face_crop/name/role(선택, 얼굴 사진)
- faces    : 사람 사진+네모 발언(말풍선 장 기본, 2026.12.02). rows:[{"face","crop","name","role","t","side"}] 최대 2줄 지그재그
- reports  : 보도 목록.       rows:[{"m":"매체\\n11.25","t":"요약 제목","s":"회색 한 줄"}] (최대 4)
- reactions: 누리꾼 반응.   items:["댓글\\n둘째 줄"] 흰 상자+노란 테두리에 굵은 검정 글(실제 댓글만)
- boxes    : 흰 박스 글 모음.  items:["반응 글", ...] (노랑 테두리, 최대 5), size(글자 크기, 기본 42)
- capture  : 캡처 + 딱지.     cap, cap_crop(선택), stamp(노란 테두리 딱지 글)
(2026.12.04 홍스 최신형, 위 왼쪽 kicker+head 제목 + 둥근 패널. 정보 정리 장은 이쪽을 우선)
- table    : 표.             rows:[{"k":"항목","v":"'값'"}], foot(패널 안 회색 마지막 줄, 선택)
- checks   : 체크리스트.      items:["버스 우회 '100개 이하'", ...] (노란 원 체크)
- comments : 실제 댓글 캡처.  caps:[{"cap","crop"}] 흰 카드 왼쪽·오른쪽 지그재그
- summary  : 한 장 요약.      groups:[["줄","'강조' 줄"],...] 문단 묶음 + quote/who(노란 세로 막대 인용, 맨 아래)
- rundown  : 총정리 목록.     가운데 kicker+head(둘째 줄 노랑) + rows:[{"d":"3월","t":"이름","s":"회색 설명"}] 세로선·노란 고리 점
- numbered : 번호 목록.       items:[...], hl:[5](노랑 강조 번호). bg 없이 검정이 기본
  공통: kicker(노란 작은 줄), head(굵은 제목, '강조' 노랑), note(패널 아래 회색)
공통: out, bg(배경 사진), sub, title, note
"""
import json
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
from xpost_cards import W, H, BG, MU, YE, LN, F  # noqa: E402
from video_cap_card import parts, plain, wrap, fix_quotes, draw_rich_center, logo  # noqa: E402

WHITE = (255, 255, 255)
DIM = (110, 114, 122)
PANEL = (24, 25, 28, 235)
CX = W // 2


def background(path, s=None):
    """s(장 spec)에 bg_dim(검정 덮는 정도, 기본 0.84)·bg_blur(기본 4)·bg_color(true면 컬러 유지) 를 주면 사진이 더 보인다(2026.12.07)."""
    s = s or {}
    if not path:
        return Image.new("RGB", (W, H), BG)
    im = ImageOps.fit(Image.open(path).convert("RGB"), (W, H), centering=(0.5, 0.3))
    if not s.get("bg_color"):
        im = ImageOps.grayscale(im).convert("RGB")
    blur = s.get("bg_blur", 4)
    if blur:
        im = im.filter(ImageFilter.GaussianBlur(blur))
    return Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), s.get("bg_dim", 0.84))


def tag(d, y, text, s=None):
    f = F("Black", 30)
    w = d.textlength(text, font=f)
    d.rounded_rectangle((CX - w / 2 - 20, y, CX + w / 2 + 20, y + 52), 6, fill=YE)
    d.text((CX - w / 2, y + 7), text, font=f, fill=(12, 12, 14))
    y += 52
    if s and s.get("topic"):  # 꼬리표 아래 큰 흰 주제 줄(선택, 2026.12.07: 항목별 정리 장에서 '무슨 얘기인지' 먼저 보이게)
        ft = F("Black", s.get("topic_size", 66))
        for ln in fix_quotes(wrap(d, s["topic"], ft, 940)):
            draw_rich_center(d, CX, y + 26, ln, ft)
            y += round(ft.size * 1.25)
        y += 26
    return y


def rich_left(d, x, y, text, font, base=WHITE):
    for p, hl in parts(text):
        d.text((x, y), p, font=font, fill=YE if hl else base)
        x += d.textlength(p, font=font)


def face_img(path, size, crop=None, border=YE):
    im = Image.open(path).convert("RGB")
    if crop:
        im = im.crop(tuple(crop))
    im = ImageOps.fit(im, (size, size), Image.LANCZOS)
    out = Image.new("RGB", (size + 8, size + 8), border)
    out.paste(im, (4, 4))
    return out


def panel(im, box, r=14, fill=PANEL):
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(ov).rounded_rectangle(box, r, fill=fill)
    return Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")


def footer(im, s, y):
    d = ImageDraw.Draw(im)
    if s.get("title"):
        f = F("Black", 52)
        for i, ln in enumerate(fix_quotes(wrap(d, s["title"], f, 900))):
            draw_rich_center(d, CX, y + i * 70, ln, f)
            last = y + i * 70 + 60
        y = last + 18
    if s.get("note"):
        f = F("Medium", 24)
        w = d.textlength(s["note"], font=f)
        d.text((CX - w / 2, y), s["note"], font=f, fill=DIM)
        y += 36
    if y > H - 100:
        print("경고: 로고와 겹칠 수 있음", s["out"], y)
    return y


def k_number(im, s):
    d = ImageDraw.Draw(im)
    y = tag(d, s["_y0"], s["sub"], s) + 60
    sz = 190
    while True:
        fb, fu = F("Black", sz), F("Black", round(sz * 0.58))
        wb = d.textlength(s["big"], font=fb)
        wu = d.textlength(s.get("unit", ""), font=fu) + (24 if s.get("unit") else 0)
        if wb + wu <= 920 or sz <= 90:
            break
        sz -= 6
    x = CX - (wb + wu) / 2
    d.text((x, y), s["big"], font=fb, fill=WHITE)
    if s.get("unit"):
        d.text((x + wb + 24, y + round(sz * 0.33)), s["unit"], font=fu, fill=YE)
    y += round(sz * 1.2) + 10
    if s.get("desc"):
        f = F("Medium", 34)
        w = d.textlength(s["desc"], font=f)
        d.text((CX - w / 2, y), s["desc"], font=f, fill=MU)
        y += 70
    return im, footer(im, s, y + 20)


def k_versus(im, s):
    d = ImageDraw.Draw(im)
    y = tag(d, s["_y0"], s["sub"], s) + 40
    if s.get("face"):
        fc = face_img(s["face"], 150, s.get("face_crop"))
        im.paste(fc, (CX - fc.width // 2, y))
        d = ImageDraw.Draw(im)
        y += fc.height + 14
        for txt, f, c in ((s.get("name", ""), F("Black", 32), WHITE), (s.get("role", ""), F("Medium", 24), MU)):
            if txt:
                w = d.textlength(txt, font=f)
                d.text((CX - w / 2, y), txt, font=f, fill=c)
                y += 42
        y += 16
    cw, gap, x0 = 440, 20, (W - 2 * 440 - 20) // 2
    rows = max(len(s["left"]["items"]), len(s["right"]["items"]))
    ch = 90 + rows * 62 + 20
    for i, (side, col, mark) in enumerate(((s["left"], YE, "O"), (s["right"], DIM, "?"))):
        x = x0 + i * (cw + gap)
        im = panel(im, (x, y, x + cw, y + ch))
        d = ImageDraw.Draw(im)
        d.rectangle((x, y, x + cw, y + 7), fill=col)
        d.text((x + 28, y + 26), side["h"], font=F("Black", 36), fill=col)
        for j, it in enumerate(side["items"]):
            yy = y + 96 + j * 62
            d.text((x + 28, yy), side.get("mark", mark), font=F("Black", 30), fill=col)
            rich_left(d, x + 68, yy, it, F("SemiBold", 30))
    return im, footer(im, s, y + ch + 50)


def k_bars(im, s):
    d = ImageDraw.Draw(im)
    y = tag(d, s["_y0"], s["sub"], s) + 70
    x0, x1 = 110, 970
    for i, b in enumerate(s["bars"]):
        col = YE if i == 0 else (150, 156, 164)
        d.text((x0, y), b["label"], font=F("SemiBold", 32), fill=WHITE)
        f = F("Black", 34)
        w = d.textlength(b["value_text"], font=f)
        d.text((x1 - w, y - 2), b["value_text"], font=f, fill=col)
        y += 56
        im = panel(im, (x0, y, x1, y + 60), r=6, fill=(255, 255, 255, 28))
        d = ImageDraw.Draw(im)
        bw = max(18, round((x1 - x0) * b["ratio"]))
        d.rounded_rectangle((x0, y, x0 + bw, y + 60), 6, fill=col)
        y += 60 + 44
    return im, footer(im, s, y + 30)


def k_timeline(im, s):
    d = ImageDraw.Draw(im)
    y = s["_y0"]
    rich_left(d, 110, y, s["head"], F("Black", 58))
    y += 120
    n = len(s["rows"])
    step = 120
    lx = 250
    d.line((lx, y + 20, lx, y + 20 + step * (n - 1)), fill=LN, width=3)
    for r in s["rows"]:
        col = DIM if r["d"] == "지금" else YE
        d.text((110, y), r["d"], font=F("Black", 32), fill=col)
        d.ellipse((lx - 9, y + 11, lx + 9, y + 29), fill=col)
        d.text((290, y - 2), r["t"], font=F("Black", 36), fill=WHITE)
        if r.get("s"):
            d.text((290, y + 46), r["s"], font=F("Medium", 26), fill=MU)
        y += step
    end = y - step + 80
    if s.get("note"):
        end = footer(im, {"note": s["note"], "out": s["out"]}, y + 10)
    return im, end


def bubble(im, x, y, w, text, tail_left=True):
    d = ImageDraw.Draw(im)
    f = F("Black", 38)
    lines = fix_quotes(wrap(d, text, f, w - 70))
    h = 50 + 54 * len(lines)
    d.rectangle((x, y, x + w, y + h), fill=WHITE)  # 2026.12.02 사용자: 말풍선 꼭지 없이 네모
    for i, ln in enumerate(lines):
        xx = x + 36
        for p, hl in parts(ln):
            d.text((xx, y + 24 + i * 54), p, font=f, fill=(200, 150, 0) if hl else (12, 12, 14))
            xx += d.textlength(p, font=f)
    return y + h


def k_quote(im, s):
    d = ImageDraw.Draw(im)
    y = tag(d, s["_y0"], s["sub"], s) + 60
    b = [x if isinstance(x, dict) else {"t": x} for x in s["bubbles"]]
    if s.get("face"):
        fc = face_img(s["face"], 200, s.get("face_crop"))
        im.paste(fc, (110, y))
        d = ImageDraw.Draw(im)
        d.text((110, y + fc.height + 14), s["name"], font=F("Black", 34), fill=WHITE)
        if s.get("role"):
            d.text((110, y + fc.height + 58), s["role"], font=F("Medium", 24), fill=MU)
        by = bubble(im, 370, y + 40, 600, b[0]["t"])
        end = max(by, y + fc.height + 100)
        if len(b) > 1:
            end = bubble(im, 110, end + 60, 680, b[1]["t"], tail_left=False)
    else:
        end = y - 30
        for i, q in enumerate(b[:2]):
            left = i % 2 == 0
            x = 110 if left else 250
            if q.get("who"):
                d = ImageDraw.Draw(im)
                f = F("Black", 30)
                tw = d.textlength(q["who"], font=f)
                wx = x + 40 if left else x + 720 - 40 - tw
                d.text((wx, end + 30), q["who"], font=f, fill=YE)
                end += 44
            end = bubble(im, x, end + 50, 720, q["t"], tail_left=left)
    return im, footer(im, s, end + 60)


def k_quote_faces(im, s):
    """말한 사람 사진 + 네모 상자(2026.12.02 사용자 확정, 버핏 별세 5장). rows 각 줄: face, crop, name, role, t, side(left|right).
    지그재그: 첫 줄 사진 왼쪽·상자 오른쪽, 둘째 줄 상자 왼쪽·사진 오른쪽. 말풍선 꼭지 없음."""
    d = ImageDraw.Draw(im)
    y = tag(d, s["_y0"], s["sub"], s) + 56 if s.get("sub") else s["_y0"]
    FS = 190
    for r in s["rows"]:
        fc = face_img(r["face"], FS, r.get("crop"))
        f = F("Black", 40)
        bw = 640
        lines = fix_quotes(wrap(d, r["t"], f, bw - 72))
        bh = 56 + 58 * len(lines)
        left = r.get("side", "left") == "left"
        fx = 100 if left else W - 100 - fc.width
        bx = fx + fc.width + 30 if left else fx - 30 - bw
        block = max(fc.height + 86, bh)
        fy = y
        im.paste(fc, (fx, fy)); d = ImageDraw.Draw(im)
        for i, (txt, ft, col) in enumerate(((r["name"], F("Black", 30), WHITE), (r.get("role", ""), F("Medium", 22), MU))):
            if txt:
                w = d.textlength(txt, font=ft)
                d.text((fx + fc.width / 2 - w / 2, fy + fc.height + 12 + i * 40), txt, font=ft, fill=col)
        by = fy + (fc.height - bh) // 2
        d.rectangle((bx, by, bx + bw, by + bh), fill=WHITE)
        for i, ln in enumerate(lines):
            xx = bx + 36
            for p, hl in parts(ln):
                d.text((xx, by + 26 + i * 58), p, font=f, fill=(200, 150, 0) if hl else (12, 12, 14))
                xx += d.textlength(p, font=f)
        y += block + 50
    return im, footer(im, s, y + 10)


def k_reports(im, s):
    d = ImageDraw.Draw(im)
    y = tag(d, s["_y0"], s["sub"], s) + 50
    for r in s["rows"]:
        h = 132
        im = panel(im, (90, y, 990, y + h), r=10)
        d = ImageDraw.Draw(im)
        for i, ln in enumerate(r["m"].split("\n")):
            d.text((122, y + 34 + i * 38), ln, font=F("Black", 28), fill=YE)
        d.text((300, y + 30), r["t"], font=F("Black", 34), fill=WHITE)
        if r.get("s"):
            d.text((300, y + 80), r["s"], font=F("Medium", 24), fill=MU)
        y += h + 18
    return im, footer(im, s, y + 40)


def k_capture(im, s):
    d = ImageDraw.Draw(im)
    y = tag(d, s["_y0"], s["sub"], s) + 40
    cap = Image.open(s["cap"]).convert("RGB")
    if s.get("cap_crop"):
        cap = cap.crop(tuple(s["cap_crop"]))
    bw = s.get("cap_w", 860)  # 긴 캡처를 통째로 넣을 땐 폭을 줄인다
    cap = cap.resize((bw, round(cap.height * bw / cap.width)), Image.LANCZOS)
    cap = cap.crop((0, 0, bw, min(cap.height, s.get("cap_max_h", 620))))
    mask = Image.new("L", cap.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, cap.width - 1, cap.height - 1), 14, fill=255)
    cx0 = (W - bw) // 2
    im.paste(cap, (cx0, y), mask)
    if s.get("stamp"):
        f = F("Black", 34)
        w = round(ImageDraw.Draw(im).textlength(s["stamp"], font=f)) + 44
        st = Image.new("RGBA", (w, 66), (0, 0, 0, 0))
        sd = ImageDraw.Draw(st)
        sd.rounded_rectangle((0, 0, w - 1, 65), 8, fill=(12, 12, 14, 235), outline=YE, width=4)
        sd.text((22, 10), s["stamp"], font=f, fill=YE)
        st = st.rotate(6, expand=True, resample=Image.BICUBIC)
        im.paste(st, (cx0 + bw - st.width + 30, y - 34), st)
    return im, footer(im, s, y + cap.height + 60)


def k_reactions(im, s):
    """누리꾼 반응: 흰 상자(노란 테두리) 속 굵은 검정 댓글을 세로로 쌓는다(2026.11.29 사용자 참고 이미지).
    items: ["댓글\n두 번째 줄", ...] (실제 댓글만, 4~5개)"""
    d = ImageDraw.Draw(im)
    y = tag(d, s["_y0"], s["sub"], s) + 40 if s.get("sub") else s["_y0"]
    f = F("Black", 40)
    x0, x1 = 70, W - 70
    for it in s["items"]:
        lines = []
        for para in it.split("\n"):
            lines += wrap(d, para, f, x1 - x0 - 64)
        h = 52 * len(lines) + 52
        d.rectangle((x0, y, x1, y + h), fill=WHITE, outline=YE, width=5)
        for i, ln in enumerate(lines):
            d.text((x0 + 32, y + 24 + i * 52), plain(ln), font=f, fill=(12, 12, 14))
        y += h + 26
    return im, footer(im, s, y + 14)



def k_boxes(im, s):
    """흰 박스 반응 모음(2026.11.29 사용자 요청: 반응을 캡처 대신 박스에 글로). 테두리는 브랜드 노랑."""
    d = ImageDraw.Draw(im)
    y = tag(d, s["_y0"], s["sub"], s) + 44 if s.get("sub") else s["_y0"]
    f = F("Black", s.get("size", 42))
    lh = round(f.size * 1.36)
    bw, pad = 900, 34
    x0 = (W - bw) // 2
    for it in s["items"]:
        lines = wrap(d, it, f, bw - pad * 2 - 16)
        bh = pad * 2 + lh * len(lines) - (lh - f.size) + 6
        d.rectangle((x0, y, x0 + bw, y + bh), fill=YE)
        d.rectangle((x0 + 9, y + 9, x0 + bw - 9, y + bh - 9), fill=WHITE)
        for i, ln in enumerate(lines):
            d.text((x0 + pad + 4, y + pad + i * lh - 4), ln, font=f, fill=(12, 12, 14))
        y += bh + 30
    return im, footer(im, s, y + 30)


# ── 2026.12.04 홍스 최신 게시물(서울 도심 마라톤 6~8장) 반영: 왼쪽 위 제목 + 둥근 패널 장 ──
# 위 왼쪽: 노란 작은 꼬리말(kicker, SemiBold 34) → 굵은 제목 2줄(Black 68, 줄간격 84, '강조' 노랑).
# 아래: 반투명 둥근 패널(x 60~1020, 둥글기 28) 안에 표(table) / 체크리스트(checks), 또는 실제 댓글 캡처 지그재그(comments).
# 패널 아래 회색 각주(note). 홍스는 꼬리말이 주황이지만 우리 강조색은 노랑만 쓴다. 로고는 우리 규칙대로 아래 가운데.
LX, PX0, PX1 = 80, 60, W - 60
SOFT = (214, 216, 222)
LINE = (62, 64, 70)


def head_left(d, s, y=170):
    if s.get("kicker"):
        d.text((LX, y), s["kicker"], font=F("SemiBold", 34), fill=YE)
        y += 62
    f = F("Black", 68)
    for ln in fix_quotes(wrap(d, s.get("head", ""), f, W - LX * 2)):
        rich_left(d, LX, y, ln, f)
        y += 84
    return y + 66


def rich_right(d, x1, y, text, font):
    rich_left(d, x1 - d.textlength(plain(text), font=font), y, text, font)


def note_left(im, s, y):
    d = ImageDraw.Draw(im)
    if s.get("note"):
        rich_left(d, LX, y, s["note"], F("Medium", 28), base=(150, 154, 162))
        y += 44
    if y > H - 100:
        print("경고: 로고와 겹칠 수 있음", s["out"], y)
    return y


def k_table(im, s):
    """표: rows [{"k":"서울시 공동주최","v":"'3개'"}], foot(패널 안 마지막 회색 줄, '강조' 노랑, 선택)"""
    d = ImageDraw.Draw(im)
    y0 = head_left(d, s)
    rh, pad = 108, 26
    h = pad * 2 + rh * len(s["rows"]) + (84 if s.get("foot") else 0)
    im = panel(im, (PX0, y0, PX1, y0 + h), r=28, fill=(30, 31, 34, 225))
    d = ImageDraw.Draw(im)
    y = y0 + pad
    fk, fv = F("Medium", 36), F("ExtraBold", 40)
    for i, r in enumerate(s["rows"]):
        d.text((PX0 + 44, y + 32), r["k"], font=fk, fill=SOFT)
        rich_right(d, PX1 - 44, y + 30, r["v"], fv)
        if i < len(s["rows"]) - 1 or s.get("foot"):
            d.line((PX0 + 44, y + rh, PX1 - 44, y + rh), fill=LINE, width=2)
        y += rh
    if s.get("foot"):
        rich_left(d, PX0 + 44, y + 26, s["foot"], F("Medium", 32), base=(170, 174, 182))
    return im, note_left(im, s, y0 + h + 34)


def check_icon(d, cx, cy, r=25):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=YE)
    d.line([(cx - 12, cy + 1), (cx - 3, cy + 10), (cx + 13, cy - 9)], fill=(20, 20, 22), width=6, joint="curve")


def k_checks(im, s):
    """체크리스트: items ["버스 우회 노선 '100개 이하'", ...] (최대 6)"""
    d = ImageDraw.Draw(im)
    y0 = head_left(d, s)
    rh, pad = 104, 30
    h = pad * 2 + rh * len(s["items"])
    im = panel(im, (PX0, y0, PX1, y0 + h), r=28, fill=(30, 31, 34, 225))
    d = ImageDraw.Draw(im)
    f = F("ExtraBold", 40)
    for i, it in enumerate(s["items"]):
        cy = y0 + pad + i * rh + rh // 2
        check_icon(d, PX0 + 72, cy)
        rich_left(d, PX0 + 122, cy - 26, it, f)
    return im, note_left(im, s, y0 + h + 34)


def k_comments(im, s):
    """실제 댓글 캡처 지그재그: caps [{"cap","crop"(선택)}] 2~4개. 흰 카드(가로 740)를 왼쪽·오른쪽 번갈아 쌓는다."""
    d = ImageDraw.Draw(im)
    y = head_left(d, s) - 10
    cw = 740
    for i, c in enumerate(s["caps"]):
        cap = Image.open(c["cap"]).convert("RGB")
        if c.get("crop"):
            cap = cap.crop(tuple(c["crop"]))
        cap = cap.resize((cw, round(cap.height * cw / cap.width)), Image.LANCZOS)
        x = PX0 if i % 2 == 0 else PX1 - cw
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rectangle((x + 8, y + 10, x + cw + 8, y + cap.height + 10), fill=(0, 0, 0, 120))
        im = Image.alpha_composite(im.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(10))).convert("RGB")
        im.paste(cap, (x, y))
        y += cap.height + 34
    return im, note_left(im, s, y + 6)


def k_summary(im, s):
    """한 장 요약(홍스 '이지영 한 장 요약' 8장): 위 왼쪽 kicker+head → 문단 묶음(groups: [["줄1","'강조' 줄2"], ...], Medium 38)
    → 맨 아래 노란 세로 막대 인용(quote, who)."""
    d = ImageDraw.Draw(im)
    y = head_left(d, s) + 10
    f = F("Medium", 38)
    for g in s.get("groups", []):
        for ln in g:
            rich_left(d, LX, y, ln, f, base=SOFT)
            y += 70
        y += 46
    if s.get("quote"):
        fq = F("ExtraBold", 38)
        ql = wrap(d, s["quote"], fq, W - LX * 2 - 40)
        qh = 60 * len(ql) + (50 if s.get("who") else 0)
        qy = max(y + 10, H - 150 - qh)
        d.rectangle((LX, qy, LX + 8, qy + qh), fill=YE)
        for i, ln in enumerate(ql):
            d.text((LX + 36, qy + i * 60), ln, font=fq, fill=WHITE)
        if s.get("who"):
            d.text((LX + 36, qy + 60 * len(ql) + 8), "— " + s["who"], font=F("Medium", 28), fill=(150, 154, 162))
        y = qy + qh + 20
    return im, note_left(im, s, y)


def k_rundown(im, s):
    """총정리(홍스 '9개 중 몇 개 먹어봤어?' 12장): 가운데 kicker + 굵은 제목(둘째 줄 노랑) →
    세로 노란 선 + 노란 고리 점 목록. rows: [{"d":"3월","t":"이름","s":"회색 설명"}] 최대 9."""
    d = ImageDraw.Draw(im)
    y = 170
    if s.get("kicker"):
        fk = F("SemiBold", 34)
        d.text((CX - d.textlength(s["kicker"], font=fk) / 2, y), s["kicker"], font=fk, fill=YE)
        y += 64
    fh = F("Black", 58)
    for i, ln in enumerate(s.get("head", "").split("\n")):
        draw_rich_center(d, CX, y, ln if (i == 0 or "'" in ln) else "'" + ln + "'", fh)
        y += 78
    y += 50
    n = len(s["rows"])
    rh = min(92, (H - 170 - y) // max(n, 1))
    xd, xl = 250, 220
    d.line((xd, y + rh // 2, xd, y + rh * (n - 1) + rh // 2), fill=(150, 128, 50), width=3)
    fd, ft, fs = F("SemiBold", 32), F("ExtraBold", 44), F("Medium", 28)
    for r in s["rows"]:
        cy = y + rh // 2
        d.text((xl - d.textlength(r["d"], font=fd), cy - 20), r["d"], font=fd, fill=SOFT)
        d.ellipse((xd - 15, cy - 15, xd + 15, cy + 15), fill=(12, 12, 14), outline=YE, width=5)
        d.ellipse((xd - 6, cy - 6, xd + 6, cy + 6), fill=YE)
        d.text((xd + 44, cy - 28), r["t"], font=ft, fill=WHITE)
        if r.get("s"):
            d.text((xd + 44 + d.textlength(r["t"], font=ft) + 20, cy - 12), r["s"], font=fs, fill=(170, 174, 182))
        y += rh
    return im, note_left(im, s, y + 20)


def k_numbered(im, s):
    """번호 목록(홍스 '출산 후 남편이 꼭 챙겨야 할 신청'): 검정 바탕 위 왼쪽 굵은 제목 → 1. 2. … 목록(Medium 37),
    hl(강조할 번호, 1부터) 줄은 노란 SemiBold. 배경 사진 없이 검정이 기본."""
    d = ImageDraw.Draw(im)
    y = head_left(d, s, y=150) + 20
    f, fh = F("Medium", 37), F("SemiBold", 37)
    hl = set(s.get("hl", []))
    for i, it in enumerate(s["items"], 1):
        on = i in hl
        for j, ln in enumerate(wrap(d, f"{i}.  {it}", fh if on else f, W - LX * 2)):
            d.text((LX + (0 if j == 0 else 46), y), plain(ln), font=fh if on else f, fill=YE if on else WHITE)
            y += 62
        y += 20
    return im, note_left(im, s, y + 10)


V2 = {"table", "checks", "comments", "summary", "rundown", "numbered"}


KINDS = {"boxes": k_boxes, "number": k_number, "versus": k_versus, "bars": k_bars, "timeline": k_timeline,
         "quote": k_quote, "faces": k_quote_faces, "reports": k_reports, "capture": k_capture, "reactions": k_reactions,
         "table": k_table, "checks": k_checks, "comments": k_comments,
         "summary": k_summary, "rundown": k_rundown, "numbered": k_numbered}


def main():
    for s in json.load(open(sys.argv[1], encoding="utf-8")):
        s["_y0"] = 200  # 1차로 그려 높이를 잰 뒤 세로 가운데로 다시 그림(V2 유형은 위 왼쪽 제목 고정이라 그대로)
        if s["kind"] not in V2:
            _, end = KINDS[s["kind"]](background(s.get("bg"), s), s)
            s["_y0"] = max(90, round((1250 - (end - 200)) / 2))
        im, _ = KINDS[s["kind"]](background(s.get("bg"), s), s)
        logo(im, 0, H - 78, 40, center=True)
        Path(s["out"]).parent.mkdir(parents=True, exist_ok=True)
        im.save(s["out"], quality=93)
        print(s["out"])


if __name__ == "__main__":
    main()
