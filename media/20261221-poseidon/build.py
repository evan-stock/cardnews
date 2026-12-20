"""20261221-poseidon (AI '포세이돈의 키스' 변기 시뮬레이션). 참고 게시물 장 구성(표지→원글→영상→반응)을 6번 흰 배경으로.
1 표지 lay one(media/20261219-natreturn/cover.py) / 2 원글 캡처 6번 / 3 영상 6번(원본 소리) / 4 연구 노트 캡처 6번 / 5 반응 react_light.
영상·자료: github.com/noclipepe/poseidons-kiss (원 게시자 저장소)"""
import json, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R / "scripts"))
import video_cap_card as V
D = Path(__file__).resolve().parent
SRC = D / "video/src.mp4"
W, H = 1080, 1350

COVER = ["인류 난제 '포세이돈의 키스'", "AI가 결국 '해결'해 버렸다", "“우린 설계 결함을 안고 살았다”", "800", "0"]

def cover():
    fr = D / "cand/f_cover.png"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "3.3", "-i", str(SRC), "-frames:v", "1", str(fr)], check=True)
    im = Image.open(fr).convert("RGB")
    crop = im.crop((20, 80, 1270, 1062))          # 마네킹 + 변기 단면(가지 닿는 순간)
    sc = W / crop.width; ch = round(crop.height * sc)
    crop = crop.resize((W, ch), Image.LANCZOS)
    base = Image.new("RGB", (W, H), (8, 14, 24)); base.paste(crop, (0, 0))
    fade = Image.new("L", (W, H), 0); fd = ImageDraw.Draw(fade)
    for y in range(ch - 250, H):
        t = min(1, (y - (ch - 250)) / 250); fd.line((0, y, W, y), fill=int(255 * t))
    base = Image.composite(Image.new("RGB", (W, H), (8, 14, 24)), base, fade)
    base.save(D / "cand/cover_base.jpg", quality=95)
    subprocess.run([sys.executable, str(R / "media/20261219-natreturn/cover.py"), str(D / "cand/cover_base.jpg"), str(D / "01.jpg"),
                    *COVER],
                   check=True, cwd=R, env={"KX": "300", "PATH": "/usr/bin:/bin"})

def caps():
    fr = D / "cand/f_kiss.png"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "2.0", "-i", str(SRC), "-frames:v", "1", str(fr)], check=True)
    Image.open(fr).convert("RGB").crop((760, 80, 1900, 760)).save(D / "cand/c_kiss.png")
    spec = [
     {"theme": "light", "cap": str(D / "cand/c_kiss.png"), "box_w": 1000, "box_bg": [8, 14, 24],
      "src": "영상: noclipepe(2026.12.20)", "sub": "볼일 볼 때 튄 변기물이 엉덩이에 닿는 그 순간",
      "title": "휴지 깔기 말곤 답 없던\n'포세이돈의 키스'", "out": str(D / "02.jpg")},
     {"theme": "light", "cap": str(D / "cand/c_tweet.png"), "box_w": 1000, "box_bg": [255, 255, 255],
      "src": "noclipepe 엑스 게시물(2026.12.20)",
      "title": "해외 개발자가 이걸\nAI한테 '풀어 보라'고 시켰다", "sub": "그런데 이 오래된 고민을", "out": str(D / "03.jpg")},
     {"theme": "light", "cap": str(D / "cand/c_readme.png"), "box_w": 1000, "box_bg": [236, 239, 244],
      "src": "개발자가 올린 연구 노트(깃허브, 2026.12.20)", "sub": "다만 원조 변기 개발자의 연구 노트를 보면",
      "title": "'53%'는 120번 중 17번→8번\n실제 변기 실험은 '아직'", "out": str(D / "06.jpg")}]
    json.dump(spec, open(D / "spec_light.json", "w"), ensure_ascii=False, indent=1)
    subprocess.run([sys.executable, str(R / "scripts/video_cap_card.py"), str(D / "spec_light.json")], check=True, cwd=R)

def video(out, src, sub, title, credit, dur):
    BW, BH = 1000, 562
    Image.new("RGB", (BW, BH), (255, 0, 255)).save("/tmp/pk_ph.png")
    s = {"theme": "light", "kind": "single", "cap": "/tmp/pk_ph.png", "fit": "cover", "box_w": BW, "box_h": BH,
         "src": credit, "sub": sub, "title": title}
    im = V.single(s).convert("RGB"); px = im.load(); xs, ys = [], []
    for y in range(0, im.height, 2):
        for x in range(0, im.width, 2):
            r, g, b = px[x, y]
            if r > 200 and g < 60 and b > 200: xs.append(x); ys.append(y)
    x0, y0, x1, y1 = min(xs), min(ys), max(xs) + 2, max(ys) + 2
    bw, bh = x1 - x0, y1 - y0
    im.save(D / "_bg.png"); im.save(D / "cand/v_still_bg.png")
    m = Image.new("L", (bw, bh), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, bw - 1, bh - 1), 18, fill=255); m.save(D / "_m.png")
    fc = f"[1:v]scale={bw}:{bh}:flags=lanczos,format=rgba[v];[2:v]format=gray[m];[v][m]alphamerge[vm];[0:v][vm]overlay={x0}:{y0}:shortest=1,fps=30,format=yuv420p[o]"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-i", str(D / "_bg.png"), "-i", str(src), "-loop", "1", "-i", str(D / "_m.png"),
                    "-filter_complex", fc, "-map", "[o]", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-crf", "19",
                    "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart", "-t", str(dur), str(D / out)], check=True)
    (D / "_bg.png").unlink(); (D / "_m.png").unlink()
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "24", "-i", str(D / out), "-frames:v", "1", str(D / out.replace(".mp4", "_still.jpg"))], check=True)

def react():
    spec = [{"out": str(D / "07.jpg"), "sub": "누리꾼 반응",
             "items": ["노벨 평화상 줘라. 인류가 수백 년 동안\n그 물이랑 싸워 왔다",
                       "드디어 AI가 진짜 문제를 해결하고 있다니\n정말 다행이다",
                       "AI가 사회에 뭔가 기여할 때가 됐다",
                       "포세이돈의 키스?! 방금 읽은 거\n잊으려고 뇌 좀 데우고 올게"],
             "title": "'노벨 평화상' 줘라", "note": "엑스 게시물 댓글(2026.12.20)"}]
    json.dump(spec, open(D / "react.json", "w"), ensure_ascii=False, indent=1)
    subprocess.run([sys.executable, str(R / "scripts/react_light.py"), str(D / "react.json")], check=True, cwd=R)

if __name__ == "__main__":
    w = sys.argv[1] if len(sys.argv) > 1 else "all"
    if w in ("all", "cover"): cover()
    if w in ("all", "caps"): caps()
    if w in ("all", "video"):
        video("04.mp4", SRC, "그러자 AI가 내놓은 결과", "변기 54개로 888번 실험\n'물 튐' 53% 줄였다", "영상: noclipepe(2026.12.20)", 29.7)
        video("05.mp4", D / "video/v1.mp4", "이걸 본 해외 IT 작가는 '소변기'까지 맡겼다", "바지에 튀는 소변도\n4만 번 돌려 '97%' 줄였다", "영상: Trung Phan(2026.12.20)", 29.9)
    if w in ("all", "react"): react()
    print("ok")
