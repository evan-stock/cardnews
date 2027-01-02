"""캐나다 현금 사재기: 안쪽 장(6번 흰 배경 뉴스 틀). 저장소 맨 위에서 python3 media/20270102-cacash/build.py 2345678"""
import subprocess, sys
sys.path.insert(0, "scripts")
import numpy as np
from PIL import Image, ImageDraw, ImageOps
import video_cap_card as v
D = "media/20270102-cacash/"; C = D + "cand/"; BK = (0, 0, 0); INK = (17, 17, 17); GR = (110, 112, 118)
def card(cap, src, sub, title, out, **k):
    v.single({"theme": "light", "box_w": 1000, "cap_max_h": 860, "box_bg": [255, 255, 255], "cap": cap, "src": src, "sub": sub, "title": title, **k}).save(D + out, quality=93)
def tweet(f, cuts, end, icon, lines, out):
    """엑스 번역 화면에서 앱 글자 줄(cuts)과 오른쪽 위 단추를 지우고 이어 붙이기"""
    im = Image.open(C + f).convert("RGB"); ImageDraw.Draw(im).rectangle(icon, fill=BK); [ImageDraw.Draw(im).line(l, fill=(226, 32, 32), width=5) for l in lines]; parts = []; y = 0
    for a, b in cuts + [(end, None)]: parts.append(im.crop((4, y, im.width - 4, a))); y = b
    o = Image.new("RGB", (im.width + 40, sum(p.height for p in parts) + 50), BK); y = 14
    for p in parts: o.paste(p, (24, y)); y += p.height
    o.save(C + out)
if "2" in sys.argv[1]:
    im = Image.open(C + "carney.jpg").convert("RGB").crop((60, 20, 1310, 885)).resize((1000, 692), Image.LANCZOS)
    im = v.shade(im, alpha=170); v.subtitle(im, "“'많지 않은 금액'이면 됩니다”", 650, size=50); im.save(C + "s2.png")
    card(C + "s2.png", "사진: 로이터 / 마크 카니 캐나다 총리(12.17)", "AI 해킹에 은행이 멈출 수 있다며", "캐나다 정부가 챙기라고 한 건\n'72시간' 버틸 현금과 생필품", "02.jpg")
if "3" in sys.argv[1]:
    tweet("cdic.png", [(112, 158), (296, 360)], 888, (930, 10, 1030, 70), [(240, 200, 1008, 200), (30, 242, 646, 242)], "s3.png")
    card(C + "s3.png", "캐나다 예금보험공사 공식 계정(한국어 자동 번역 화면)", "그런데 이틀 뒤, 예금보험공사가 올린 글", "'해킹'으로 잃은 예금은\n보장 안 된다고 못 박음", "03.jpg")
if "5" in sys.argv[1]:
    g = Image.new("RGB", (1000, 800), (255, 255, 255)); g.paste(ImageOps.fit(Image.open(C + "bills.png").convert("RGB"), (1000, 300), Image.LANCZOS, centering=(.5, .55)), (0, 0)); d = ImageDraw.Draw(g)
    for y, bg, a, b, c, e in ((330, (255, 216, 77), "12월 23일까지 일주일", "+33억", "캐나다달러(약 3조 원)", "1980년 통계 시작 이후 최대"), (545, (240, 239, 235), "12월 1일~23일", "+47억", "캐나다달러(약 4조 3천억 원)", "12월 기준 1999년 이후 최대")):
        d.rounded_rectangle((40, y, 960, y + 190), 20, fill=bg); d.text((76, y + 24), a, font=v.F("SemiBold", 32), fill=INK); d.text((74, y + 72), b, font=v.F("Black", 92), fill=INK)
        d.text((390, y + 74), c, font=v.F("ExtraBold", 38), fill=INK); d.text((390, y + 130), e, font=v.F("SemiBold", 32), fill=INK)
    d.text((500, 768), "시중 지폐 유통액 증가분(은행이 보유한 현금 포함)", font=v.F("Medium", 26), fill=GR, anchor="mm"); g.save(C + "s5.png")
    card(C + "s5.png", "자료: 캐나다 중앙은행(월스트리트저널·블룸버그 보도) / 화면: 글로벌뉴스", "시중에 풀린 지폐를 집계해 보니", "일주일 증가폭이\n1980년 이후 '역대 최대'", "05.jpg")
if "6" in sys.argv[1]:
    tweet("va.png", [(128, 176)], 640, (1010, 10, 1140, 80), [(125, 263, 485, 263)], "s6.png")
    card(C + "s6.png", "버지니아 주지사 공식 계정(한국어 자동 번역 화면)", "같은 시기, 미국에서는", "해킹 때문에 '5개 주'가\n비상사태까지 선포", "06.jpg")
if "7" in sys.argv[1]:
    im = Image.open(C + "sbs.jpg").convert("RGB"); g = Image.new("RGB", (1000, 860))
    g.paste(ImageOps.fit(im.crop((0, 105, 545, 388)), (1000, 520), Image.LANCZOS, centering=(.5, .5)), (0, 0)); g.paste(ImageOps.fit(im.crop((840, 45, 1280, 322)), (1000, 340), Image.LANCZOS, centering=(.5, .6)), (0, 520)); g.save(C + "s7.png")
    card(C + "s7.png", "사진: SBS(2026.11) / 네이버쇼핑 2026년 하반기 거래액, 상반기 대비(이데일리)", "한국도 남 얘기가 아닌 게", "'생존키트' 거래액이\n반년 새 '470%' 뛰었다", "07.jpg")
if "4" in sys.argv[1]:
    V, T, BW, BH = D + "video/talk.mp4", 20.9, 1000, 640; CROP = "crop=1530:979:120:100"; t0 = .25
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "14.5", "-i", V, "-vf", f"{CROP},scale={BW}:{BH}", "-frames:v", "1", "/tmp/m.png"], check=True)
    title, src, sub = "'20달러' 지폐 찾으러 갔더니\n은행에 140달러뿐이었다", "글로벌뉴스(2026.12.22)", "그러자 현금이 동난 지점까지 나왔다"
    card("/tmp/m.png", src, sub, title, "04.jpg"); Image.open(D + "04.jpg").save("/tmp/base.png")
    Y = round(675 - (58 + BH + 38 + 42 + round(64 * 73 / 54) + round(64 * 52 / 54)) / 2); X = 40
    k = Image.new("L", (BW, BH), 255); ImageDraw.Draw(k).rounded_rectangle((0, 0, BW - 1, BH - 1), 18, fill=0)
    c = Image.new("RGBA", (BW, BH)); c.paste((247, 246, 242), (0, 0), k); c.save("/tmp/cr.png")
    subs = [(.3, 3.4, "20달러짜리로\n이만큼 달라고 했더니"), (3.4, 6.5, "20달러짜리는 다 해서\n'140달러'뿐이래요"), (6.5, 10.2, "원하던 돈의 '일부만'\n찾을 수 있었던 손님"),
            (10.2, 12.7, "“은행이 어떻게\n'돈이 떨어지냐'”고 농담했더니"), (12.7, 17, "사람들이 너무 많이 와서\n'현금을 찾아갔다'는 거예요"), (17, 19.1, "그래서 돈이 모자랐고"), (19.1, 20.9, "'더 주문'해야 했대요")]
    cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-r", "30", "-i", "/tmp/base.png", "-ss", str(t0), "-t", str(T - t0), "-i", V, "-i", "/tmp/cr.png"]; T -= t0
    fc = f"[1:v]{CROP},scale={BW}:{BH}:flags=lanczos,setsar=1,fps=30[c];[1:a]afade=t=out:st={T-.2}:d=0.2[a];[c][2:v]overlay=0:0[d];[0:v][d]overlay={X}:{Y}:shortest=1[b0]"
    for i, (a, b, t) in enumerate(subs):
        o = []
        for bg in ((0, 0, 0), (255, 255, 255)):
            im = Image.new("RGB", (BW, BH), bg); v.subtitle(im, t, BH - 36, size=50); o.append(np.asarray(im).astype("int32"))
        al = (255 - (o[1] - o[0]).max(2)).clip(0, 255); rgb = (o[0] * 255 / np.maximum(al, 1)[..., None]).clip(0, 255)
        Image.fromarray(np.dstack([rgb, al]).astype("uint8"), "RGBA").save(f"/tmp/s4_{i}.png"); cmd += ["-i", f"/tmp/s4_{i}.png"]
        fc += f";[b{i}][{i + 3}:v]overlay={X}:{Y}:enable='gte(t,{a - t0:.2f})*lt(t,{b - t0:.2f})'[b{i + 1}]"
    subprocess.run(cmd + ["-filter_complex", fc, "-map", f"[b{len(subs)}]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-t", str(T), "-movflags", "+faststart", D + "04.mp4"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "11", "-i", D + "04.mp4", "-frames:v", "1", "-q:v", "2", D + "04.jpg"], check=True)
