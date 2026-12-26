"""3장(인사)·5장(소문의 낙원) 영상 장. 6번 흰 배경 single + 말자막. 배경·자막 함수는 20261224-hostspeech/build_cards.py 것을 쓴다. 저장소 맨 위에서 실행."""
import importlib.util, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw
R = Path(__file__).resolve().parents[2]; D = Path(__file__).resolve().parent
sys.path.insert(0, str(R / "scripts"))
sp = importlib.util.spec_from_file_location("bc", R / "media/20261224-hostspeech/build_cards.py"); bc = importlib.util.module_from_spec(sp); sp.loader.exec_module(bc)
BW = 1000


def build(out, src, cuts, crop, credit, sub, title, subs, still):
    cw, ch = crop[2] - crop[0], crop[3] - crop[1]
    bg, (x0, y0, x1, y1) = bc.slide_bg(credit, sub, title, round(BW * ch / cw / 2) * 2)
    bw, bh = (x1 - x0) // 2 * 2, (y1 - y0) // 2 * 2
    bg.save(f"/tmp/ak_bg{out[:2]}.png")
    m = Image.new("L", (bw, bh), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, bw - 1, bh - 1), 18, fill=255); m.save(f"/tmp/ak_m{out[:2]}.png")
    ins = ["-loop", "1", "-i", f"/tmp/ak_bg{out[:2]}.png", "-loop", "1", "-i", f"/tmp/ak_m{out[:2]}.png"]
    for a, b in cuts: ins += ["-ss", str(a), "-t", str(b - a), "-i", str(D / "video" / src)]
    n = len(cuts); dur = sum(b - a for a, b in cuts)
    fc = [f"[{i+2}:v]fps=30,setsar=1,setpts=PTS-STARTPTS[v{i}];[{i+2}:a]afade=t=in:d=0.08,afade=t=out:st={b-a-.15:.2f}:d=0.15,asetpts=PTS-STARTPTS[a{i}]" for i, (a, b) in enumerate(cuts)]
    fc += ["".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[vc][ac]",
           f"[vc]crop={cw}:{ch}:{crop[0]}:{crop[1]},scale={bw}:{bh}:flags=lanczos,format=rgba[v]", "[1:v]format=gray[m]",
           "[v][m]alphamerge[vm]", f"[0:v][vm]overlay={x0}:{y0}:shortest=1[b0]"]
    last = "b0"
    for i, (a, b, t) in enumerate(subs):
        p = f"/tmp/ak_s{out[:2]}{i}.png"; bc.sub_png((x0, y0, x0 + bw, y0 + bh), "이찬혁", t, p); ins += ["-loop", "1", "-i", p]
        fc.append(f"[{last}][{n+2+i}:v]overlay=0:0:enable='between(t,{a},{b})'[s{i}]"); last = f"s{i}"
    fc += [f"[{last}]fps=30,format=yuv420p[o]", f"[ac]afade=t=out:st={dur-.8:.2f}:d=0.8[ao]"]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(fc), "-map", "[o]", "-map", "[ao]",
                    "-c:v", "libx264", "-preset", "veryfast", "-profile:v", "high", "-crf", "20", "-c:a", "aac", "-ar", "48000", "-b:a", "160k",
                    "-movflags", "+faststart", "-t", f"{dur-.05:.2f}", str(D / out)], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(still), "-i", str(D / out), "-frames:v", "1", "-q:v", "3", str(D / out.replace(".mp4", "_still.jpg"))], check=True)


W = sys.argv[1:] or ["3", "5"]
if "3" in W:  # 원본 4.0~12.7초 + 20.3~32.1초(가운데 객석 화면은 환아 얼굴이 보여 뺌)
    build("03.mp4", "greet.mp4", [(4.0, 12.7), (20.3, 32.1)], (0, 0, 1170, 712), "영상: 현장 관객 촬영", "그런데 공연 직후, 무대 의상 그대로", "'전남대어린이병원'에\n나타났다",
          [(0.1, 7.9, "저희는 방금 막 광주 콘서트를 끝내고 온 악뮤와 공연팀입니다"), (8.8, 11.6, "크리스마스에 공연장으로 오신 분들도 많지만"),
           (11.6, 15.5, "병원에서 크리스마스를 보내고 계신 분들도 있을 것 같아서"), (15.5, 20.3, "크리스마스의 즐거움을 나누고자 왔고요")], 17.5)
if "5" in W:
    build("05.mp4", "sing.mp4", [(0, 27.5)], (0, 0, 1080, 850), "영상: 현장 관객 촬영", "공연장에 못 오는 아이들 앞에서", "'소문의 낙원'을\n한 번 더 불렀다", [], 1.0)
