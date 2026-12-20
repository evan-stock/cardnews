"""20261221-junghyuk 안쪽 장: 2장 영상(4번 single 틀 + 말자막, 원본 소리), 3장 4번 single, 4장 반응(graphic_cards reactions), 5장 CTA(lay one).
말자막: transcribe(small) 받아쓰기 + 스포츠서울(12.20) 기사 인용으로 맞춤. 받아쓰기가 불분명한 27~32초 구간은 자막 없이 둠."""
import json, os, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R)); sys.path.insert(0, str(R / "scripts"))
import video_cap_card as V
D = Path(__file__).resolve().parent
SRC = D / "video/v1.mp4"
CROP = (0, 0, 860, 470)  # 오른쪽 채팅창·왼쪽 아래 노래 자막 띠 잘라냄
BW, BH = 1000, 546
# (시작, 끝, 누가, 말) — 누가 확실한 줄만 이름표
SUBS = [(0.0, 2.3, "정혁", "그거 부모님한테 물어보면\n알려주실 것 같은데?"),
        (2.5, 4.9, "에일리", "'두 분 다 돌아가셨어요'"),
        (5.0, 7.4, "에일리", "'물어볼 수가 없어'"),
        (7.6, 11.9, "", "(그대로 얼어붙은 정혁)"),
        
        (22.4, 25.5, "정혁", "잠깐만…"),
        (31.9, 33.0, "정혁", "죄송합니다"),
        (33.0, 34.75, "에일리", "'괜찮아요, 괜찮아요'")]

def slide_bg(sub, title):
    ph = Image.new("RGB", (BW, BH), (255, 0, 255)); ph.save("/tmp/jh_ph.png")
    s = {"kind": "single", "cap": "/tmp/jh_ph.png", "fit": "cover", "box_w": BW, "box_h": BH,
         "src": "영상: 치지직 '쩡혁' 방송(12.19)", "sub": sub, "title": title}
    im = V.single(s)
    a = Image.new("L", im.size, 0)
    px = im.load(); m = a.load()
    xs, ys = [], []
    for y in range(0, im.height, 2):
        for x in range(0, im.width, 2):
            r, g, b = px[x, y]
            if r > 200 and g < 60 and b > 200: xs.append(x); ys.append(y)
    box = (min(xs), min(ys), max(xs) + 2, max(ys) + 2)
    return im, box

def sub_png(box, who, text, path):
    W, H = 1080, 1350
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    x0, y0, x1, y1 = box
    # 장면 아래쪽 옅은 그라데이션
    g = Image.new("L", (1, y1 - y0), 0)
    hh = y1 - y0
    for y in range(hh):
        g.putpixel((0, y), 0 if y < hh * 0.5 else int(150 * ((y - hh * 0.5) / (hh * 0.5)) ** 1.3))
    g = g.resize((x1 - x0, hh))
    mask = Image.new("L", (x1 - x0, hh), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, x1 - x0 - 1, hh - 1), 18, fill=255)
    from PIL import ImageChops
    g = ImageChops.multiply(g, mask)
    im.paste(Image.new("RGBA", (x1 - x0, hh), (0, 0, 0, 255)), (x0, y0), g)
    txt = Image.new("RGBA", (x1 - x0, hh), (0, 0, 0, 0))
    V.subtitle(txt, text, hh - 34, size=50)
    if who:
        d = ImageDraw.Draw(txt)
        f = V.F("ExtraBold", 32)
        f50 = V.F("ExtraBold", 50)
        n = len(V.wrap(d, V.plain(text), f50, txt.width - 140))
        pitch = round(50 * 78 / 58)
        top = hh - 34 - f50.getbbox("가")[3] - pitch * (n - 1)
        w = d.textlength(who, font=f)
        cx = txt.width / 2
        d.rounded_rectangle((cx - w / 2 - 16, top - 62, cx + w / 2 + 16, top - 14), 10, fill=(255, 216, 77, 255) if who == "에일리" else (255, 255, 255, 255))
        d.text((cx - w / 2, top - 58), who, font=f, fill=(12, 12, 14, 255))
    im.alpha_composite(txt, (x0, y0))
    im.save(path)

def build_video(out, t0, t1, sub, title):
    bg, box = slide_bg(sub, title)
    x0, y0, x1, y1 = box; bw, bh = x1 - x0, y1 - y0
    bg.save(D / "_bg2.png")
    still = None
    mask = Image.new("L", (bw, bh), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, bw - 1, bh - 1), 18, fill=255)
    mask.save(D / "_mask2.png")
    ins = ["-loop", "1", "-i", str(D / "_bg2.png"), "-ss", str(t0), "-t", str(t1 - t0), "-i", str(SRC), "-loop", "1", "-i", str(D / "_mask2.png")]
    fc = [f"[1:v]crop={CROP[2]-CROP[0]}:{CROP[3]-CROP[1]}:{CROP[0]}:{CROP[1]},scale={bw}:{bh}:flags=lanczos,unsharp=5:5:0.5,format=rgba[v]",
          "[2:v]format=gray[m]", "[v][m]alphamerge[vm]", f"[0:v][vm]overlay={x0}:{y0}:shortest=1[b0]"]
    last = "b0"
    subs = [(max(a, t0) - t0, min(b, t1) - t0, w, t) for a, b, w, t in SUBS if b > t0 and a < t1]
    for i, (a, b, who, t) in enumerate(subs):
        p = D / f"_sub{i}.png"; sub_png(box, who, t, p)
        ins += ["-loop", "1", "-i", str(p)]
        fc.append(f"[{last}][{3+i}:v]overlay=0:0:enable='between(t,{a},{b})'[s{i}]"); last = f"s{i}"
    fc.append(f"[{last}]fps=30,format=yuv420p[o]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(fc), "-map", "[o]", "-map", "1:a",
                    "-c:v", "libx264", "-profile:v", "high", "-crf", "19", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
                    "-t", str(round(t1 - t0 - 0.05, 2)), str(D / out)], check=True)
    for f in D.glob("_sub*.png"): f.unlink()
    (D / "_bg2.png").unlink(); (D / "_mask2.png").unlink()

def build_rest():
    s3 = {"kind": "single", "video": str(SRC), "t": 30.8, "crop": list(CROP), "box_w": BW, "box_h": BH,
          "src": "영상: 치지직 '쩡혁' 방송(12.19)", "sub": "\"죄송합니다\" 연신 사과하자",
          "title": "에일리는 '괜찮아요'\n오히려 정혁을 다독였다",
          "body": "두 사람은 모두 올해 1월부터 치지직에서\n방송하는 스트리머입니다"}
    V.single(s3).save(D / "03.jpg", quality=93)
    sys.argv = ["g"]
    import graphic_cards as G
    spec = [{"kind": "reactions", "out": str(D / "04.jpg"), "bg": str(D / "cand/cover_bg.jpg"), "sub": "누리꾼 반응",
             "items": ["상대가 에일리라 두 분 다 돌아가셨을\n거라고는 상상도 못 했을 듯",
                       "와… 머릿속이 새하얘졌을 듯 ㅋㅋㅋ",
                       "하필 생방에, 하필 같은 연예인\n동료한테… 식은땀 났겠다",
                       "중학교 때 똑같이 겪고 나서 남이 먼저\n안 꺼내면 가족 얘기 안 하게 됨"],
             "title": "'남 일 같지 않다'는 반응도", "note": "온라인 커뮤니티 반응"}]
    json.dump(spec, open(D / "react.json", "w"), ensure_ascii=False, indent=1)
    subprocess.run([sys.executable, str(R / "scripts/graphic_cards.py"), str(D / "react.json")], check=True)

if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("all", "video"):
        build_video("02.mp4", 0, 17.4, "12월 19일, 에일리와 합동 방송 중", "\"부모님한테 물어보면…\"\n에일리 대답에 '정적'")
        build_video("03.mp4", 17.4, 34.75, "\"잠깐만…\" 고개 못 든 정혁에게", "에일리는 '괜찮아요'\n오히려 다독였다")
    if what in ("all", "rest"): build_rest()
    print("ok")
