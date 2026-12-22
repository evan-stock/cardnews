"""20261222-heokh 안쪽 장. 2장 영상(4번 single 틀 + 말자막, 원본 소리), 3장 자필 편지(4번 single), 4장 반응.
말자막은 원본 영상에 박힌 채널 자막을 그대로 키운 것(작은 검은 띠 자막만 지우고 다시 얹음)."""
import json, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R / "scripts"))
import video_cap_card as V
D = Path(__file__).resolve().parent; TMP = D / "_t"; TMP.mkdir(exist_ok=True)
T0, T1, BW, BH = 14.7, 61.55, 1000, 562
# 시작, 끝, 말, 지울 원본 자막 띠(x,y,w,h)
SUBS = [(14.7, 17.75, "근데 경환님은\n'제가 필요할 때'가 올 거예요", (440, 868, 990, 92)),
        (23.45, 26.5, "그리고 제가 오늘 여기 와서", (640, 868, 640, 92)),
        (26.5, 30.7, "자꾸 이렇게 '새신랑… 신혼…'\n이런 게 느껴지거든요?", (390, 868, 1130, 92)),
        (30.7, 33.43, "'경환님한테도' 느껴지는데\n여기 또 누구 계세요?", (430, 864, 1060, 96)),
        (48.7, 49.8, "…해야죠?", None),
        (49.8, 51.3, "'그러니까 누가 있어?'", (640, 868, 600, 92))]
def single(**s):
    return V.single({"kind": "single", "box_w": BW, "title_size": 60, **s})
def video():
    ph = TMP / "ph.png"; Image.new("RGB", (BW, BH), (255, 0, 255)).save(ph)
    bg = single(cap=str(ph), fit="cover", box_h=BH, src="영상: 유튜브 '언발란스 식당'(11.05)",
                sub="허경환 결혼 발표 46일 전, 무속인 설화와의 식사 자리", title="만나는 사람 있냐고 묻자\n'\"따로 한번 찾아뵙겠습니다\"'")
    import numpy as np
    a = np.asarray(bg).astype(int); ys, xs = np.where((a[..., 0] > 200) & (a[..., 1] < 60) & (a[..., 2] > 200))
    x0, y0, x1, y1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1; w, h = (x1 - x0) // 2 * 2, (y1 - y0) // 2 * 2
    ImageDraw.Draw(bg).rectangle((x0 - 2, y0 - 2, x1 + 1, y1 + 1), fill=bg.getpixel((4, 4)))  # 자리 표시색이 모서리에 비치지 않게
    bg.save(TMP / "bg.png")
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=255); m.save(TMP / "m.png")
    ins = ["-loop", "1", "-i", str(TMP / "bg.png"), "-ss", str(T0), "-t", str(T1 - T0), "-i", str(D / "video/src.mp4"), "-loop", "1", "-i", str(TMP / "m.png")]
    dl = "".join(f"delogo=x={b[0]}:y={b[1]}:w={b[2]}:h={b[3]}:enable='between(t,{s-T0-.01:.2f},{e-T0:.2f})'," for s, e, _, b in SUBS if b)
    fc = [f"[1:v]{dl}scale={w}:{h}:flags=lanczos,format=rgba[v]", "[2:v]format=gray[m]", "[v][m]alphamerge[vm]", f"[0:v][vm]overlay={x0}:{y0}:shortest=1[b]"]
    last = "b"
    for i, (s, e, t, _) in enumerate(SUBS):
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        g = Image.new("L", (1, h)); [g.putpixel((0, y), 0 if y < h * .5 else int(170 * ((y / h - .5) * 2) ** 1.2)) for y in range(h)]
        im.paste(Image.new("RGBA", (w, h), (0, 0, 0, 255)), (0, 0), Image.composite(g.resize((w, h)), Image.new("L", (w, h), 0), m))
        V.subtitle(im, t, h - 30, size=48); im.save(TMP / f"s{i}.png")
        ins += ["-loop", "1", "-i", str(TMP / f"s{i}.png")]
        fc.append(f"[{last}][{3+i}:v]overlay={x0}:{y0}:enable='between(t,{s-T0-.01:.2f},{e-T0:.2f})'[o{i}]"); last = f"o{i}"
    fc.append(f"[{last}]fps=30,format=yuv420p[o]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", *ins, "-filter_complex", ";".join(fc), "-map", "[o]", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "19", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart", "-t", f"{T1-T0-.05:.2f}", str(D / "02.mp4")], check=True)
def letter():
    im = Image.open(D / "cand/letter.jpg").convert("RGB"); d = ImageDraw.Draw(im)
    for a, b, c, e in ((180, 470, 800, 473), (650, 636, 1300, 641)): d.line((a, b, c, e), fill=(226, 32, 32), width=8)
    im.crop((120, 50, 1325, 655)).save(TMP / "l.png")
    single(cap=str(TMP / "l.png"), pad=14, box_bg=[255, 255, 255], src="허경환 인스타그램(12.21)",
           sub="그로부터 46일 뒤, 허경환이 직접 올린 자필 편지", title="진짜로 '결혼 발표'에\n'새 생명' 소식까지 나왔다").save(D / "03.jpg", quality=92)
def react():
    s = [{"kind": "reactions", "out": str(D / "04.jpg"), "bg": str(D / "cand/cover_bg.jpg"), "sub": "누리꾼 반응",
          "items": ["저번에 시청했던 거 기억나서\n성지순례 왔습니다", "ㅋㅋㅋㅋㅋ 해야죠 할 때\n뭔가 뜨끔한 거 같음",
                    "이 정도면 허경환이 티를\n엄청 낸 게 아닐까요 ㅋㅋㅋ", "이 분 손님 엄청 몰리겠네요 ㄷㄷㄷ"],
          "title": "영상 댓글창은 이미 '성지순례' 중", "note": "유튜브 '언발란스 식당' 영상 댓글, 엑스 게시물 댓글(2026.12.21)"}]
    json.dump(s, open(D / "react.json", "w"), ensure_ascii=False, indent=1)
    subprocess.run([sys.executable, str(R / "scripts/graphic_cards.py"), str(D / "react.json")], check=True)
if __name__ == "__main__":
    for n in sys.argv[1:] or ["video", "letter", "react"]: globals()[n]()
