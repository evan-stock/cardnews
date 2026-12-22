"""20261222-pnulee 부산대 학생총회 이상혁 자유발언 — 안쪽 영상 장(6번 흰 배경 single 틀 + 말자막, 원본 소리) + 반응 장(react_light).
20261221-caugm(같은 시리즈, 사용자 승인본)과 같은 틀. 말자막은 받아쓰기(medium) 시간 + SBS 자막으로 문구 대조.
사용: python media/20261222-pnulee/build_cards.py [all|02|03|...|react]"""
import json, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageChops
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R)); sys.path.insert(0, str(R / "scripts"))
import video_cap_card as V
D = Path(__file__).resolve().parent
VD = D / "video"
BW = 1000

SP = (430, 172, 1410, 780)  # 발언 화면: SBS 로고·자막 띠·작은 화면을 뺀 구간
CR = "영상: 채널PNU 부산대학교 방송국 / SBS(12.22)"
# 장: (출력, 원본, 시작, 끝, crop(원본 좌표), 출처, sub, title, [(a, b, 누가, 말)])
SLIDES = [
    ("02.mp4", "sbs.mp4", 14.7, 39.0, SP, CR,
     "대법원장 탄핵 규탄하려 8년 만에 열린 부산대 총회", "기말고사 얘기하다가\n'판사 교체'로 훅 들어왔다",
     [(14.9, 18.2, "", "여러분, 기말고사 잘 보셨습니까?"),
      (20.6, 22.45, "", "저는 잘 못 본 것 같습니다"),
      (22.45, 26.3, "", "그런데 요즘 세상\n참 편한 것 같습니다"),
      (26.3, 31.5, "", "시험 점수가 마음에 안 들면\n'교수님을 바꾸면' 되는 것 아닙니까?"),
      (33.2, 38.2, "", "판결이 마음에 안 들면\n'판사를 바꾸면' 되니까요")]),
    ("03.mp4", "sbs.mp4", 39.1, 64.4, SP, CR,
     "그러고는 '대학생이 뭘 아냐'는 말에 답했다", "\"채점한 사람을\n'쫓아내서는' 안 된다\"",
     [(39.2, 43.7, "", "그리고 요즘 우리를 두고\n이런 말들이 들립니다"),
      (43.8, 46.0, "", "'대학생들이 뭘 안다고'"),
      (46.2, 49.85, "", "네, 맞습니다\n저희는 아직 배우는 중입니다"),
      (49.85, 55.55, "", "그런데 매 학기 시험을 치르는 저희가\n누구보다 잘 아는 게 있습니다"),
      (55.6, 58.2, "", "'채점은 공정해야 한다'는 것"),
      (58.2, 60.8, "", "그리고 점수가 마음에 안 든다고"),
      (60.8, 64.35, "", "채점한 사람을\n'쫓아내서는 안 된다'는 것")]),
    ("04.mp4", "sbs.mp4", 64.4, 78.35, SP, CR,
     "이어서 시국선언을 '복붙'이라 한 정치인에게", "100개 대학이 말했으면\n복사가 아니라 '공감'",
     [(64.5, 70.2, "", "어떤 정치인은 우리의 시국선언문들을\n'복붙'이라고 했습니다"),
      (70.4, 75.1, "", "전국 100개가 넘는 대학의 학생들이\n같은 말을 했다면"),
      (75.1, 78.2, "", "그건 복사가 아니라\n'공감'입니다")]),
    ("05.mp4", "sbs.mp4", 78.3, 114.0, SP, CR,
     "그리고 마지막, '햄버거 먹으러 왔다'는 말에는", "\"그 햄버거\n'진짜 맛있었나' 봅니다\"",
     [(78.35, 84.2, "", "또 어떤 분은 고려대 학생들이\n햄버거를 먹으려고 총회에 모였다고 했습니다"),
      (84.4, 86.9, "", "간식으로 민주주의를 매수했다고요"),
      (86.95, 92.3, "", "2천 명이 햄버거 하나 때문에\n새벽 3시까지 자리를 지켰다니"),
      (92.5, 96.0, "", "'그 햄버거 진짜 맛있었나 봅니다'"),
      (96.7, 99.3, "", "그래서 미리 말씀드립니다"),
      (99.35, 104.7, "", "저희는 도시락 먹으려고, 핫팩 받으려고\n커피 쿠폰 받으려고"),
      (104.8, 108.4, "", "이 추운 날 넉넉한터에\n온 것이 아닙니다"),
      (108.9, 113.8, "", "'우리의 목소리'를 내러\n이곳, 이 자리에 함께 있습니다")]),
    ("06.mp4", "sbs.mp4", 135.2, 143.8, (90, 178, 1080, 792), CR,
     "그날 밤 3500여 명이 새벽 1시까지 남아 표결했다", "찬성 3487 · 반대 '14'\n탄핵 규탄 결의 가결", []),
]


def slide_bg(src, sub, title, bh):
    ph = Image.new("RGB", (BW, bh), (255, 0, 255)); ph.save("/tmp/pnu_ph.png")
    s = {"kind": "single", "theme": "light", "cap": "/tmp/pnu_ph.png", "fit": "cover", "box_w": BW, "box_h": bh,
         "src": src, "sub": sub, "title": title}
    im = V.single(s)
    px = im.load(); xs, ys = [], []
    for y in range(0, im.height, 2):
        for x in range(0, im.width, 2):
            r, g, b = px[x, y]
            if r > 200 and g < 60 and b > 200: xs.append(x); ys.append(y)
    box = (min(xs), min(ys), max(xs) + 2, max(ys) + 2)
    Image.new("RGB", (BW, bh), (20, 20, 22)).save("/tmp/pnu_ph.png")  # 모서리에 분홍이 남지 않게 어두운 바탕으로 다시
    return V.single(s), box


def sub_png(box, who, text, path):
    im = Image.new("RGBA", (1080, 1350), (0, 0, 0, 0))
    x0, y0, x1, y1 = box; hh = y1 - y0
    g = Image.new("L", (1, hh), 0)
    for y in range(hh):
        g.putpixel((0, y), 0 if y < hh * 0.5 else int(150 * ((y - hh * 0.5) / (hh * 0.5)) ** 1.3))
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
    bg.save(D / "_bg.png")
    mask = Image.new("L", (bw, bh), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, bw - 1, bh - 1), 18, fill=255)
    mask.save(D / "_mask.png")
    ins = ["-loop", "1", "-i", str(D / "_bg.png"), "-ss", str(t0), "-t", str(t1 - t0), "-i", str(VD / srcf), "-loop", "1", "-i", str(D / "_mask.png")]
    fc = [f"[1:v]crop={cw}:{ch}:{crop[0]}:{crop[1]},scale={bw}:{bh}:flags=lanczos,format=rgba[v]",
          "[2:v]format=gray[m]", "[v][m]alphamerge[vm]", f"[0:v][vm]overlay={x0}:{y0}:shortest=1[b0]"]
    last = "b0"
    rel = [(max(a, t0) - t0, min(b, t1) - t0, w, t) for a, b, w, t in subs if b > t0 and a < t1]
    for i, (a, b, who, t) in enumerate(rel):
        p = D / f"_sub{i}.png"; sub_png((x0, y0, x0 + bw, y0 + bh), who, t, p)
        ins += ["-loop", "1", "-i", str(p)]
        fc.append(f"[{last}][{3+i}:v]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})'[s{i}]"); last = f"s{i}"
    fc.append(f"[{last}]fps=30,format=yuv420p[o]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(fc), "-map", "[o]", "-map", "1:a",
                    "-c:v", "libx264", "-preset", "veryfast", "-profile:v", "high", "-crf", "20", "-c:a", "aac", "-ar", "48000", "-b:a", "160k",
                    "-movflags", "+faststart", "-t", str(round(t1 - t0 - 0.05, 2)), str(D / out)], check=True)
    # 미리보기용 정지 화면(첫 말자막 시점)
    tt = (rel[0][0] + 0.8) if rel else 3
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{tt:.2f}", "-i", str(D / out), "-frames:v", "1", "-q:v", "3",
                    str(D / out.replace(".mp4", "_still.jpg"))], check=True)
    for f in list(D.glob("_sub*.png")) + [D / "_bg.png", D / "_mask.png"]: f.unlink()


def react():
    spec = [{"out": str(D / "07.jpg"), "sub": "누리꾼 반응",
             "items": ["또 당신입니까 대상혁 ......",
                       "교수님! 학점이 잘못되었습니다.\n당신을 교체하러 왔습니다!",
                       "GOAT력 넘치네",
                       "저 추운날 밤에 쌀먹하려고\n밖에 나가겠냐",
                       "역시 상혁이"],
             "title": "", "note": "온라인 커뮤니티 반응(2026.12.22)"}]
    json.dump(spec, open(D / "react.json", "w"), ensure_ascii=False, indent=1)
    subprocess.run([sys.executable, str(R / "scripts/react_light.py"), str(D / "react.json")], check=True, cwd=R)


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    for sl in SLIDES:
        if what in ("all", sl[0][:2]): build(sl); print("ok", sl[0])
    if what in ("all", "react"): react(); print("ok react")
