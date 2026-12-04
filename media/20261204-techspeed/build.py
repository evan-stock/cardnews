"""20261204-techspeed: 인류 기술 발전 간격 캐러셀 (10장).
표지·CTA = 1번 lay one(render.py), 안쪽 = 5번 그래픽 장(graphic_cards.py 부품: 꼬리표·사진·큰 숫자·타임라인·막대).
사용: python media/20261204-techspeed/build.py
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageOps

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "scripts"))
sys.path.insert(0, str(R))
from graphic_cards import background, tag, rich_left, panel, WHITE, DIM, CX  # noqa: E402
from xpost_cards import W, H, MU, YE, LN, F  # noqa: E402
from video_cap_card import wrap, fix_quotes, draw_rich_center, logo  # noqa: E402

D = Path(__file__).resolve().parent
C = D / "cand"


def prep():
    """사진 손질: 투명 배경 채우기, 액자 자르기, 에르되시+단위거리 그림 합치기."""
    out = {}
    ed = Image.open(C / "edison.jpg").convert("RGB")
    w, h = ed.size
    out["edison"] = ed.crop((int(w * .23), int(h * .17), int(w * .78), int(h * .77)))
    lg = Image.open(C / "chatgpt_logo.jpg").convert("RGBA")
    a = lg.split()[3]
    g = Image.new("RGB", (1600, 1000), (16, 163, 127))  # 챗GPT 초록 바탕에 흰 로고
    wl = Image.new("RGB", lg.size, (255, 255, 255))
    lg_s = 620
    g.paste(wl.resize((lg_s, lg_s)), ((1600 - lg_s) // 2, (1000 - lg_s) // 2), a.resize((lg_s, lg_s)))
    out["chatgpt"] = g
    # 에르되시(왼쪽) + 평면 단위 거리 그래프(오른쪽)
    er = Image.open(C / "erdos.jpg").convert("RGB")
    er = er.crop((0, 40, er.width, 40 + int(er.width * 1.15)))
    ud = Image.open(C / "unitdist.jpg").convert("RGBA")
    box = Image.new("RGB", (1600, 1000), (245, 244, 238))
    er = ImageOps.fit(er, (720, 1000), Image.LANCZOS, centering=(0.5, 0.2))
    box.paste(er, (0, 0))
    udw = Image.new("RGBA", ud.size, (245, 244, 238, 255))
    ud = Image.alpha_composite(udw, ud).convert("RGB")
    # 선이 검정이라 어두운 바탕에서 안 보이면 밝게
    ud = ud.resize((820, 820), Image.LANCZOS)
    box.paste(ud, (750, 90))
    out["erdos"] = box
    for k in ("eniac", "next", "iphone"):
        out[k] = Image.open(C / f"{k}.jpg").convert("RGB")
    return out


def photo_box(im, pic, y, bw=860, bh=500, centering=(0.5, 0.5)):
    p = ImageOps.fit(pic, (bw, bh), Image.LANCZOS, centering=centering)
    m = Image.new("L", p.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, bw - 1, bh - 1), 18, fill=255)
    x = (W - bw) // 2
    im.paste(p, (x, y), m)
    ImageDraw.Draw(im).rounded_rectangle((x, y, x + bw - 1, y + bh - 1), 18, outline=(255, 255, 255, 60), width=2)
    return y + bh


def big_num(d, y, big, unit, sz=170):
    fb, fu = F("Black", sz), F("Black", round(sz * 0.55))
    wb = d.textlength(big, font=fb)
    wu = d.textlength(unit, font=fu) + 18
    x = CX - (wb + wu) / 2
    d.text((x, y), big, font=fb, fill=WHITE)
    d.text((x + wb + 18, y + round(sz * 0.38)), unit, font=fu, fill=YE)
    return y + round(sz * 1.12)


def footer(im, s, y):
    d = ImageDraw.Draw(im)
    if s.get("title"):
        f = F("Black", 52)
        for i, ln in enumerate(fix_quotes(wrap(d, s["title"], f, 900))):
            draw_rich_center(d, CX, y + i * 70, ln, f)
            last = y + i * 70 + 60
        y = last + 22
    for ln in s.get("notes", []):
        f = F("Medium", 25)
        w = d.textlength(ln, font=f)
        d.text((CX - w / 2, y), ln, font=f, fill=DIM)
        y += 36
    return y


def k_photo_num(im, s, pics):
    d = ImageDraw.Draw(im)
    y = tag(d, s["_y0"], s["sub"]) + 34
    y = photo_box(im, pics[s["pic"]], y, bh=s.get("bh", 500), centering=s.get("cen", (0.5, 0.5))) + 26
    d = ImageDraw.Draw(im)
    y = big_num(d, y, s["big"], s["unit"])
    f = F("SemiBold", 32)
    w = d.textlength(s["desc"], font=f)
    d.text((CX - w / 2, y), s["desc"], font=f, fill=MU)
    y += 70
    return im, footer(im, s, y)


def k_timeline(im, s, pics=None):
    d = ImageDraw.Draw(im)
    y = tag(d, s["_y0"], s["sub"]) + 50
    f = F("Black", 58)
    w = d.textlength(s["head"].replace("'", ""), font=f)
    rich_left(d, CX - w / 2, y, s["head"], f)
    y += 120
    n, step, x0, lx, tx = len(s["rows"]), 132, 120, 395, 440
    d.line((lx, y + 20, lx, y + 20 + step * (n - 1)), fill=LN, width=3)
    for r in s["rows"]:
        fd = F("Black", 34)
        d.text((lx - 40 - d.textlength(r["d"], font=fd), y), r["d"], font=fd, fill=YE)
        d.ellipse((lx - 10, y + 12, lx + 10, y + 32), fill=YE)
        d.text((tx, y - 4), r["t"], font=F("Black", 40), fill=WHITE)
        if r.get("s"):
            rich_left(d, tx, y + 50, r["s"], F("SemiBold", 31), base=MU)
        y += step
    return im, footer(im, s, y + 10)


def k_bars(im, s, pics=None):
    d = ImageDraw.Draw(im)
    y = tag(d, s["_y0"], s["sub"]) + 60
    x0, xb, x1 = 90, 420, 990
    mx = max(b["v"] for b in s["bars"])
    for i, b in enumerate(s["bars"]):
        last = i == len(s["bars"]) - 1
        col = YE if last else (150, 156, 164)
        fl = F("SemiBold", 29)
        d.text((xb - 24 - d.textlength(b["label"], font=fl), y + 8), b["label"], font=fl, fill=WHITE if last else (215, 218, 224))
        im = panel(im, (xb, y, x1, y + 52), r=6, fill=(255, 255, 255, 22))
        d = ImageDraw.Draw(im)
        bw = max(14, round((x1 - xb - 150) * b["v"] / mx))
        d.rounded_rectangle((xb, y, xb + bw, y + 52), 6, fill=col)
        fv = F("Black", 32)
        d.text((xb + bw + 16, y + 6), b["vt"], font=fv, fill=col)
        y += 52 + 34
    return im, footer(im, s, y + 30)


CARDS = [
    {"out": "02.jpg", "kind": k_timeline, "bg": "plow.jpg", "sub": "처음엔 이랬습니다",
     "head": "'수천 년' 단위의 인류",
     "rows": [{"d": "100만 년 전", "t": "불을 다루다"},
              {"d": "BC 1만 년", "t": "농업 혁명", "s": "불에서 '99만 년'"},
              {"d": "BC 1200년", "t": "철기 시대", "s": "농업에서 '8,800년'"},
              {"d": "1450년", "t": "구텐베르크 인쇄술", "s": "철기에서 '2,650년'"},
              {"d": "1769년", "t": "와트 증기기관", "s": "인쇄술에서 '320년'"}],
     "title": "그런데 여기서부터 간격이 '확' 줄어듭니다",
     "notes": ["연도는 학계 추정·대표 사건 기준"]},
    {"out": "03.jpg", "kind": k_photo_num, "pic": "edison", "bg": "edison.jpg", "sub": "증기기관 → 전기",
     "cen": (0.5, 0.35), "big": "113", "unit": "년", "desc": "1769 와트 증기기관 → 1882 에디슨 첫 발전소",
     "title": "도시에 '전깃불'이 들어오기까지", "notes": ["사진: 토머스 에디슨(퍼블릭 도메인)"]},
    {"out": "04.jpg", "kind": k_photo_num, "pic": "eniac", "bg": "eniac.jpg", "sub": "전기 → 컴퓨터",
     "big": "64", "unit": "년", "desc": "1882 발전소 → 1946 에니악 공개",
     "title": "방 하나를 채운 '첫 컴퓨터'", "notes": ["사진: 에니악, 미 육군(퍼블릭 도메인)"]},
    {"out": "05.jpg", "kind": k_photo_num, "pic": "next", "bg": "next.jpg", "sub": "컴퓨터 → 인터넷",
     "cen": (0.5, 0.4), "big": "45", "unit": "년", "desc": "1946 에니악 → 1991 월드와이드웹 공개",
     "title": "세계 첫 웹 서버는 '이 컴퓨터'", "notes": ["사진: CERN 팀 버너스리의 넥스트 컴퓨터, Coolcaesar(CC BY-SA 3.0)"]},
    {"out": "06.jpg", "kind": k_photo_num, "pic": "iphone", "bg": "next.jpg", "sub": "인터넷 → 스마트폰",
     "big": "16", "unit": "년", "desc": "1991 웹 공개 → 2007 아이폰 공개",
     "title": "인터넷이 '손안에' 들어오기까지", "notes": ["사진: Blake Patterson(CC BY 2.0)"]},
    {"out": "07.jpg", "kind": k_photo_num, "pic": "chatgpt", "bg": "eniac.jpg", "sub": "스마트폰 → 생성형 AI",
     "big": "15", "unit": "년", "desc": "2007 아이폰 → 2022 챗GPT 공개",
     "title": "물어보면 '대답하는' 기계", "notes": []},
    {"out": "08.jpg", "kind": k_photo_num, "pic": "erdos", "bg": "erdos.jpg", "sub": "생성형 AI → 수학 난제",
     "big": "3", "unit": "년 반", "desc": "2022.11 챗GPT → 2026.5 'AI가 80년 난제 반증'",
     "title": "1946년 에르되시의 추측을 'AI가' 뒤집었습니다",
     "notes": ["오픈AI 발표(2026.5.20), 외부 수학자 검토 · '평면 단위 거리' 문제",
               "사진: 폴 에르되시, Kmhkmh(CC BY 3.0) · 그래프: David Eppstein(CC0)"]},
    {"out": "09.jpg", "kind": k_bars, "bg": "eniac.jpg", "sub": "한눈에 보면",
     "bars": [{"label": "인쇄술→증기기관", "v": 320, "vt": "320년"},
              {"label": "증기기관→전기", "v": 113, "vt": "113년"},
              {"label": "전기→컴퓨터", "v": 64, "vt": "64년"},
              {"label": "컴퓨터→인터넷", "v": 45, "vt": "45년"},
              {"label": "인터넷→스마트폰", "v": 16, "vt": "16년"},
              {"label": "스마트폰→AI", "v": 15, "vt": "15년"},
              {"label": "AI→난제 해결", "v": 3.5, "vt": "3년 반"}],
     "title": "다음 '혁명'까지는 몇 년일까요?", "notes": []},
]


def inner():
    pics = prep()
    for s in CARDS:
        bg = str(C / s["bg"])
        s["_y0"] = 200
        _, end = s["kind"](background(bg), s, pics)
        s["_y0"] = max(80, round((1250 - (end - 200)) / 2))
        im, end = s["kind"](background(bg), s, pics)
        if end > H - 95:
            print("경고: 로고와 겹침", s["out"], end)
        logo(im, 0, H - 78, 40, center=True)
        im.save(D / s["out"], quality=93)
        print(s["out"], end)


def half_fade():
    """반반 표지(가운데 220px 페이드): 왼쪽 이집트 벽화 농부 / 오른쪽 챗GPT 로고."""
    import numpy as np
    pl = Image.open(C / "plow.jpg").convert("RGB")
    k = 1350 / pl.height
    pl = pl.resize((round(pl.width * k), 1350), Image.LANCZOS)
    L = pl.crop((236, 0, 236 + 650, 1350))
    Rt = Image.new("RGB", (650, 1350), (8, 14, 13))
    gd = ImageDraw.Draw(Rt)
    for r in range(520, 0, -8):  # 로고 뒤 은은한 초록 빛
        v = (520 - r) / 520
        gd.ellipse((380 - r, 470 - r, 380 + r, 470 + r), fill=(int(8 + 8 * v), int(14 + 120 * v ** 2), int(13 + 96 * v ** 2)))
    lg = Image.open(C / "chatgpt_logo.jpg").convert("RGBA")
    s_ = 400
    a = lg.split()[3].resize((s_, s_), Image.LANCZOS)
    Rt.paste(Image.new("RGB", (s_, s_), (255, 255, 255)), (380 - s_ // 2, 470 - s_ // 2), a)
    out = Image.new("RGB", (1080, 1350))
    out.paste(L.crop((0, 0, 540, 1350)), (0, 0))
    out.paste(Rt.crop((110, 0, 650, 1350)), (540, 0))
    la = np.asarray(L.crop((430, 0, 650, 1350)), dtype=float)
    ra = np.asarray(Rt.crop((0, 0, 220, 1350)), dtype=float)
    t = np.linspace(0, 1, 220)[None, :, None]
    t = t * t * (3 - 2 * t)
    out.paste(Image.fromarray((la * (1 - t) + ra * t).astype("uint8")), (430, 0))
    return out


def cover_cta():
    import os
    if os.path.exists("/opt/pw-browsers/chromium"):  # 채팅 작업공간: 미리 깔린 크로미움 사용
        from playwright.sync_api._generated import BrowserType
        _orig = BrowserType.launch
        BrowserType.launch = lambda self, **k: _orig(self, executable_path="/opt/pw-browsers/chromium", **k)
    from cardnews.render import render
    cov = half_fade()
    cov.save(C / "cover.jpg", quality=95)
    slides = [
        {"t": "불에서 농사까지 99만 년\n이제 '3년 반'이면 바뀐다", "b": "", "lay": "one", "image": str(C / "cover.jpg")},
        {"t": "'AI 다음'이 궁금한 친구에게\n보내주세요", "b": "팔로우하면 매일 화제 소식", "image": str(C / "cover.jpg")},
    ]
    tmp = D / "_r"
    files = render(slides, str(tmp))
    Path(files[0]).replace(D / "01.jpg")
    Path(files[1]).replace(D / "10.jpg")
    tmp.rmdir()


if __name__ == "__main__":
    inner()
    if "nocover" not in sys.argv:
        cover_cta()
