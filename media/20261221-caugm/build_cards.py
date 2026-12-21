"""20261221-caugm 중앙대 학생총회 하이라이트 모음 — 안쪽 영상 장(6번 흰 배경 single 틀 + 말자막, 원본 소리) + 반응 장(react_light).
영상 장 만드는 법은 20261221-junghyuk/build_cards.py(4번 single + 말자막 오버레이)를 6번 light로 옮김.
말자막: transcribe(small) 받아쓰기(12.21) 그대로, 일반인 학생 이름은 자막·장 문구에 쓰지 않음.
사용: python media/20261221-caugm/build_cards.py [all|02|03|...|react]"""
import json, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageChops
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R)); sys.path.insert(0, str(R / "scripts"))
import video_cap_card as V
D = Path(__file__).resolve().parent
VD = D / "video"
BW = 1000

# 장: (출력, 원본, 시작, 끝, crop(원본 좌표), 출처, sub, title, [(a, b, 누가, 말)])
SLIDES = [
    ("02.mp4", "y2.mp4", 6.0, 36.0, (0, 170, 1580, 1080), "영상: 채널A 현장영상(12.21)",
     "13년 만의 학생총회, 밤 8시 56분", "4시간 반 기다려\n'2384명' 다 모였다",
     [(8.0, 10.3, "", "현재 시각은 21시인데요"),
      (11.0, 17.5, "", "20시 56분 18초에 개의 정족수\n'2384명'이 달성됐습니다"),
      (27.5, 34.6, "", "현재 참석 인원은\n'2458명'입니다")]),
    ("03.mp4", "y1.mp4", 8.0, 47.0, (420, 30, 1500, 705), "영상: KNN뉴스(12.21)",
     "자유발언대에 오른 한 학생", "첫마디부터\n'이재명, 안녕하신가?'",
     [(10.1, 15.6, "", "대한민국 제21대 대통령 이재명"),
      (16.8, 19.4, "", "'안녕하신가?'"),
      (23.7, 27.5, "", "내 언제 자네와"),
      (27.5, 33.0, "", "얼굴 마주 보고\n'악수 한번' 해보고 싶소"),
      (40.8, 45.7, "", "자네의 생각은 어떤지 궁금하네")]),
    ("04.mp4", "y1.mp4", 47.0, 91.0, (420, 30, 1500, 705), "영상: KNN뉴스(12.21)",
     "이어서 화살은 김어준에게", "\"죄의 대가는 반드시\"\n'알았나, 김어준'",
     [(47.5, 51.4, "", "그리고 그간 인간의 존엄성과"),
      (51.4, 56.8, "", "사랑의 가치를 무참히 짓밟아 온"),
      (56.8, 61.7, "", "한 뉴스 공장장에게 한마디 한다"),
      (61.7, 65.7, "", "'적악여앙'이다"),
      (65.7, 71.9, "", "죄의 대가는 더딜지언정\n반드시 뒤따른다"),
      (71.9, 76.5, "", "'알았나, 김어준'"),
      (80.7, 84.1, "", "그리고 이재명 장남"),
      (84.1, 88.6, "", "카리나한테 무릎 꿇고 사죄해라")]),
    ("05.mp4", "y1.mp4", 91.0, 142.0, (420, 30, 1500, 705), "영상: KNN뉴스(12.21)",
     "결국 의장이 나섰다", "종료 요청에도 이어가자\n'발언 제한' 선언",
     [(101.4, 104.3, "의장", "발언 종료해 주시면\n감사드리겠습니다"),
      (120.9, 126.2, "의장", "발언 종료 요청에도 불구하고\n계속해서 발언을 이어갔습니다"),
      (126.2, 131.0, "의장", "원활한 회의 진행과\n동등한 발언 기회를 보장하기 위해"),
      (131.4, 134.4, "의장", "'현 시점부터\n해당 발언을 제한합니다'"),
      (134.6, 141.0, "의장", "의장 결정에 대한 이의는\n정해진 절차에 따라 제기하실 수 있습니다")]),
    ("06.mp4", "v4.mp4", 122.0, 167.0, (380, 150, 1560, 840), "영상: 중앙대 방송국 UBS 생중계(12.21)",
     "다른 학생은 조목조목 반박", "'군대 사고' 비유로\n탄핵 논리 꼬집었다",
     [(122.7, 127.2, "", "상식적으로 결재 같은 간단한 업무를\n대법원장이 진행하겠습니까?"),
      (127.7, 130.8, "", "그런 업무는 법원행정처장이\n진행하는 걸로 알고 있습니다"),
      (130.8, 138.0, "", "그 잘못이 대법원장이라고 하는 것은\n군대에서 사고가 일어났으니까"),
      (138.0, 142.5, "", "이재명 대통령이 다 책임지고\n'탄핵당해라, 하야해라'랑 다를 게 없다"),
      (155.8, 161.6, "", "한 명의 시민으로서\n한 명의 대학생으로서"),
      (161.6, 166.5, "", "그리고 '한 명의 예비역 병장'으로서\n그 탄핵을 규탄하고자 합니다")]),
    ("07.mp4", "v6.mp4", 0.0, 35.4, (200, 180, 1600, 800), "영상: KNN뉴스(12.21)",
     "그리고 밤 11시 10분, 표결 결과", "찬성 2521 · 반대 '7'\n탄핵 규탄 결의 가결", []),
]


def slide_bg(src, sub, title, bh):
    ph = Image.new("RGB", (BW, bh), (255, 0, 255)); ph.save("/tmp/cau_ph.png")
    s = {"kind": "single", "theme": "light", "cap": "/tmp/cau_ph.png", "fit": "cover", "box_w": BW, "box_h": bh,
         "src": src, "sub": sub, "title": title}
    im = V.single(s)
    px = im.load(); xs, ys = [], []
    for y in range(0, im.height, 2):
        for x in range(0, im.width, 2):
            r, g, b = px[x, y]
            if r > 200 and g < 60 and b > 200: xs.append(x); ys.append(y)
    box = (min(xs), min(ys), max(xs) + 2, max(ys) + 2)
    Image.new("RGB", (BW, bh), (20, 20, 22)).save("/tmp/cau_ph.png")  # 모서리에 분홍이 남지 않게 어두운 바탕으로 다시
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
    spec = [{"out": str(D / "08.jpg"), "sub": "누리꾼 반응",
             "items": ["하오 ㅋㅋㅋㅋㅋ",
                       "죄의 댓가는 시차는 있어도\n오차는 없다",
                       "와 속이 시원하다 짱~~~~",
                       "개웃기네 ㅋㅋㅋㅋㅋㅋ\n댓글들도 개그콘서트 같음",
                       "멋지다!!!! 쾌남"],
             "title": "", "note": "KNN뉴스 유튜브 영상 댓글(2026.12.21)"}]
    json.dump(spec, open(D / "react.json", "w"), ensure_ascii=False, indent=1)
    subprocess.run([sys.executable, str(R / "scripts/react_light.py"), str(D / "react.json")], check=True, cwd=R)


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    for sl in SLIDES:
        if what in ("all", sl[0][:2]): build(sl); print("ok", sl[0])
    if what in ("all", "react"): react(); print("ok react")
