"""손오공 밈 캐러셀: 6번 흰 배경 single 틀(scripts/video_cap_card.py)에 영상을 끼운다. 원본 영상은 SRC 폴더(저장소에 안 둠).
사용(저장소 루트): python media/20261225-gokusaves/build.py [이름…]"""
import sys, json, subprocess, concurrent.futures as cf
from pathlib import Path
sys.path.insert(0, "scripts")
from PIL import Image, ImageDraw
import video_cap_card as V
ID = Path("media/20261225-gokusaves"); SRC = Path("/tmp/g"); TOP, BW, BH = 290, 1000, 520
S = json.load(open(ID / "spec.json"))
def build(s):
    out = ID / f"{s['no']}.mp4"; c = ID / "cand"
    Image.new("RGB", (BW, BH), (0, 0, 0)).save(c / f"blank{s['no']}.png")
    card = V.single({"theme": "light", "cap": str(c / f"blank{s['no']}.png"), "top": TOP, "src": s["src"], "sub": s["sub"], "title": s["title"]}).convert("RGBA")
    m = Image.new("L", card.size, 255); ImageDraw.Draw(m).rounded_rectangle((40, TOP, 40 + BW - 1, TOP + BH - 1), 18, fill=0)
    card.putalpha(m); card.save(c / f"card{s['no']}.png")
    inp = ["-ss", str(s.get("start", 0)), "-t", str(s["dur"]), "-i", str(SRC / f"{s['v']}.mp4"), "-i", str(c / f"card{s['no']}.png")]
    t, b = s["crop"]; ar = BW / BH; fx = s.get("fx", .5)
    f = f"[0:v]fps=30,crop=w='trunc(ih*{(b-t)*ar:.4f}/2)*2':h='trunc(ih*{b-t:.4f}/2)*2':x='(iw-ow)*{fx}':y='ih*{t}',scale={BW}:{BH}:flags=lanczos,setsar=1,pad=1080:1350:40:{TOP}[a];"
    cur = "a"
    for i, (t0, t1, txt) in enumerate(s.get("subs", [])):
        im = Image.new("RGBA", (BW, BH), (0, 0, 0, 0)); d = ImageDraw.Draw(im); fo = V.F("ExtraBold", 46)
        V.draw_rich_center(d, BW / 2, BH - 40 - fo.getbbox("가")[3], txt, fo, stroke=4)
        p = c / f"s{s['no']}_{i}.png"; im.save(p); inp += ["-i", str(p)]
        f += f"[{cur}][{i+2}:v]overlay=40:{TOP}:enable='between(t,{t0},{t1})'[b{i}];"; cur = f"b{i}"
    f += f"[{cur}][1:v]overlay=0:0,format=yuv420p[v]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", f, "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-threads", "2", "-c:a", "aac", "-b:a", "160k", "-t", str(s["dur"]), "-movflags", "+faststart", str(out)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(s["still"]), "-i", str(out), "-frames:v", "1", "-q:v", "2", str(ID / f"{s['no']}_still.jpg")], check=True)
    return out
todo = [s for s in S if len(sys.argv) < 2 or s["no"] in sys.argv[1:]]
with cf.ThreadPoolExecutor(2) as ex:
    for o in ex.map(build, todo): print(o, o.stat().st_size // 1024, "KB")
