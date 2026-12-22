"""20261222-pnujun 부산대 학생총회 이준혁 자유발언 — 안쪽 영상 장(6번 흰 배경 single 틀 + 말자막, 원본 소리) + 반응 장(react_light).
20261221-caugm(같은 시리즈, 사용자 승인본)과 같은 틀. 말자막은 받아쓰기(medium) 시간 + 영상 자막으로 문구 대조.
사용: python media/20261222-pnujun/build_cards.py [all|02|03|...|react]"""
import json, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageChops
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R)); sys.path.insert(0, str(R / "scripts"))
import video_cap_card as V
D = Path(__file__).resolve().parent
VD = D / "video"
BW = 1000
TG = sys.argv[1] if len(sys.argv) > 1 else ""  # 장별 임시 파일 이름(같이 돌려도 안 섞이게)

SP = (100, 512, 808, 965)  # 발언 화면: 위 검은 제목·왼쪽 위 딱지·아래 이름표를 뺀 구간
CR = "영상: 채널PNU 부산대학교 방송국"
# full.mp4 = f1 + f2 이어 붙인 것(f2 는 32.1초부터, 끊김 없이 이어짐). 원본에 박힌 자막은 아래 검은 띠로 덮고 우리 말자막을 얹는다.
SLIDES = [
    ("02.mp4", "full.mp4", 0.0, 15.2, SP, CR,
     "8년 만에 열린 부산대 총회에서 21학번이 물었다", "당신들은 '민주화 운동'\n우리는 '극우 운동'?",
     [(0.0, 3.6, "", "당신들은 정녕\n역사에 부끄럽지 않습니까?"),
      (4.0, 9.04, "", "당신들이 1980년대에 했던\n학생 운동은 '민주화 운동'이고"),
      (9.04, 12.3, "", "당신들이 기득권이 된 지금\n우리가 하는 학생 운동은"),
      (12.3, 15.2, "", "그저 '극우 운동'입니까?")]),
    ("03.mp4", "full.mp4", 16.2, 34.7, SP, CR,
     "그러고는 '가르치고 계몽하려는' 시선을 정면으로 받아쳤다", "\"여러분\n우리가 '극우'입니까?\"",
     [(16.3, 22.2, "", "당신들이 대학생이었을 때는\n'깨어있는 민주 시민'이었고"),
      (22.2, 28.1, "", "지금 대학생들은 그저 가르치고\n계몽해야 할 '극우 청년들'입니까?"),
      (28.2, 31.2, "", "여러분, 우리가 극우입니까?"),
      (31.4, 34.7, "", "'우리는 극우가 아닙니다'")]),
    ("04.mp4", "full.mp4", 35.5, 56.4, SP, CR,
     "그럼 왜 모였을까, 그 답이 이날의 레전드 발언이 됐다", "민주주의를 '당신들로부터'\n수호하기 위해 모였다",
     [(35.6, 39.9, "", "우리는 특정 정당이나 개인을\n지지할 생각도 없습니다"),
      (40.2, 45.9, "", "우리는 그저\n당신들이 그토록 외쳐 왔던"),
      (45.9, 52.3, "", "당신들이 그토록 지키고자 했던\n'민주주의'를"),
      (52.3, 56.3, "", "'당신들로부터 수호하기 위해'\n이 자리에 모인 겁니다")]),
    ("05.mp4", "full.mp4", 57.6, 68.05, SP, CR,
     "그리고 마지막 한마디는 '기준'에 대한 경고였다", "그 '이중 잣대'\n더는 좌시하지 않겠다",
     [(57.9, 63.3, "", "우리 청년들은 권력의 주체에 따라\n달라지는 '민주주의의 기준'과"),
      (63.5, 68.05, "", "당신들의 그 '이중 잣대'를\n더 이상 좌시하지 않을 겁니다")]),
    ("06.mp4", "../../20261222-pnulee/video/sbs.mp4", 135.2, 143.8, (90, 178, 1080, 792), "영상: 채널PNU 부산대학교 방송국 / SBS(12.22)",
     "그날 밤 3500여 명이 새벽 1시까지 남아 표결했다", "찬성 3487 · 반대 '14'\n탄핵 규탄 결의 가결", []),
]


def slide_bg(src, sub, title, bh):
    ph = Image.new("RGB", (BW, bh), (255, 0, 255)); ph.save(f"/tmp/pnj_ph{TG}.png")
    s = {"kind": "single", "theme": "light", "cap": f"/tmp/pnj_ph{TG}.png", "fit": "cover", "box_w": BW, "box_h": bh,
         "src": src, "sub": sub, "title": title}
    im = V.single(s)
    px = im.load(); xs, ys = [], []
    for y in range(0, im.height, 2):
        for x in range(0, im.width, 2):
            r, g, b = px[x, y]
            if r > 200 and g < 60 and b > 200: xs.append(x); ys.append(y)
    box = (min(xs), min(ys), max(xs) + 2, max(ys) + 2)
    Image.new("RGB", (BW, bh), (20, 20, 22)).save(f"/tmp/pnj_ph{TG}.png")  # 모서리에 분홍이 남지 않게 어두운 바탕으로 다시
    return V.single(s), box


def sub_png(box, who, text, path):
    im = Image.new("RGBA", (1080, 1350), (0, 0, 0, 0))
    x0, y0, x1, y1 = box; hh = y1 - y0
    g = Image.new("L", (1, hh), 0)
    for y in range(hh):
        g.putpixel((0, y), 0 if y < hh * 0.52 else min(255, int(255 * (y - hh * 0.52) / (hh * 0.17))))
    g = g.resize((x1 - x0, hh))
    mask = Image.new("L", (x1 - x0, hh), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, x1 - x0 - 1, hh - 1), 18, fill=255)
    im.paste(Image.new("RGBA", (x1 - x0, hh), (0, 0, 0, 255)), (x0, y0), ImageChops.multiply(g, mask))
    txt = Image.new("RGBA", (x1 - x0, hh), (0, 0, 0, 0))
    V.subtitle(txt, text, hh - 34, size=48)
    if who:
        d = ImageDraw.Draw(txt); f = V.F("ExtraBold", 30); f48 = V.F("ExtraBold", 48)
        n = len(V.wrap(d, V.plain(text), f48, txt.width - 140))
        pitch = round(48 * 78 / 58)
        top = hh - 34 - f48.getbbox("가")[3] - pitch * (n - 1)
        w = d.textlength(who, font=f); cx = txt.width / 2
        d.rounded_rectangle((cx - w / 2 - 16, top - 60, cx + w / 2 + 16, top - 14), 10, fill=(255, 255, 255, 255))
        d.text((cx - w / 2, top - 56), who, font=f, fill=(12, 12, 14, 255))
    im.alpha_composite(txt, (x0, y0)); im.save(path)


def build(sl):
    out, srcf, t0, t1, crop, src, sub, title, subs = sl
    cw, ch = crop[2] - crop[0], crop[3] - crop[1]
    bh = round(BW * ch / cw / 2) * 2
    bg, box = slide_bg(src, sub, title, bh)
    x0, y0, x1, y1 = box; bw, bh = (x1 - x0) // 2 * 2, (y1 - y0) // 2 * 2
    bg.save(D / f"_{TG}bg.png")
    mask = Image.new("L", (bw, bh), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, bw - 1, bh - 1), 18, fill=255)
    mask.save(D / f"_{TG}mask.png")
    ins = ["-loop", "1", "-i", str(D / f"_{TG}bg.png"), "-ss", str(t0), "-t", str(t1 - t0), "-i", str(VD / srcf), "-loop", "1", "-i", str(D / f"_{TG}mask.png")]
    fc = [f"[1:v]crop={cw}:{ch}:{crop[0]}:{crop[1]},scale={bw}:{bh}:flags=lanczos,format=rgba[v]",
          "[2:v]format=gray[m]", "[v][m]alphamerge[vm]", f"[0:v][vm]overlay={x0}:{y0}:shortest=1[b0]"]
    last = "b0"
    rel = [(max(a, t0) - t0, min(b, t1) - t0, w, t) for a, b, w, t in subs if b > t0 and a < t1]
    if rel:  # 말자막 사이에도 원본 자막이 비치지 않게 띠를 계속 깐다
        edges = [r[0] for r in rel[1:]] + [t1 - t0]
        rel = [(0 if i == 0 else a, edges[i], w, t) for i, (a, b, w, t) in enumerate(rel)]
    for i, (a, b, who, t) in enumerate(rel):
        p = D / f"_{TG}sub{i}.png"; sub_png((x0, y0, x0 + bw, y0 + bh), who, t, p)
        ins += ["-loop", "1", "-i", str(p)]
        fc.append(f"[{last}][{3+i}:v]overlay=0:0:enable='gte(t,{a:.2f})*lt(t,{b:.2f})'[s{i}]"); last = f"s{i}"
    fc.append(f"[{last}]fps=30,format=yuv420p[o]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(fc), "-map", "[o]", "-map", "1:a",
                    "-c:v", "libx264", "-preset", "veryfast", "-profile:v", "high", "-crf", "20", "-c:a", "aac", "-ar", "48000", "-b:a", "160k",
                    "-movflags", "+faststart", "-t", str(round(t1 - t0 - 0.05, 2)), str(D / out)], check=True)
    # 미리보기용 정지 화면(첫 말자막 시점)
    tt = (rel[0][0] + 0.8) if rel else 3
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{tt:.2f}", "-i", str(D / out), "-frames:v", "1", "-q:v", "3",
                    str(D / out.replace(".mp4", "_still.jpg"))], check=True)
    for f in list(D.glob(f"_{TG}sub*.png")) + [D / f"_{TG}bg.png", D / f"_{TG}mask.png"]: f.unlink()


def react():
    spec = [{"out": str(D / "07.jpg"), "sub": "누리꾼 반응",
             "items": ["말 정말 잘하네.\n나는 어버버하다 내려올 것 같은데",
                       "이준혁 학생 정말 말 잘하네\n정말 바른 청년....",
                       "기득권이 된 당시 운동권 세대가\n지금 운동하고자 하는 학생들을 탄압한다면\n그 시절 독재와 다를 게 무엇이냐",
                       "멋있네요"],
             "title": "", "note": "온라인 커뮤니티 반응(2026.12.22)"}]
    json.dump(spec, open(D / "react.json", "w"), ensure_ascii=False, indent=1)
    subprocess.run([sys.executable, str(R / "scripts/react_light.py"), str(D / "react.json")], check=True, cwd=R)


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    for sl in SLIDES:
        if what in ("all", sl[0][:2]): build(sl); print("ok", sl[0])
    if what in ("all", "react"): react(); print("ok react")
