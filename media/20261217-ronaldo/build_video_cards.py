"""영상 장(6번 흰 양식): video_cap_card single로 카드를 그리고, 캡처 상자 안 지정 영역에 실제 영상을 얹어 1080x1350 mp4로 만든다.
사용: 저장소 루트에서 python media/20261217-ronaldo/build_video_cards.py media/20261217-ronaldo/video_spec.json"""
import json, os, subprocess, sys, tempfile
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R / "scripts"))
from PIL import Image
import numpy as np
import video_cap_card as V

for s in json.load(open(sys.argv[1], encoding="utf-8")):
    tmp = Path(tempfile.mkdtemp())
    card = V.single(s); card.save(tmp / "card.png")
    cap = Image.open(s["cap"]).convert("RGB")
    g = dict(s); gp = tmp / "green.png"; Image.new("RGB", cap.size, (0, 255, 0)).save(gp); g["cap"] = str(gp)
    gi = np.asarray(V.single(g).convert("RGB")).astype(int)
    m = (gi[:, :, 1] > 200) & (gi[:, :, 0] < 60) & (gi[:, :, 2] < 60)
    ys, xs = np.where(m); bx, by, bw = xs.min(), ys.min(), xs.max() - xs.min() + 1
    sc = bw / cap.width
    x, y, w, h = s["rect"]
    X, Y, Wd, Hd = round(bx + x * sc), round(by + y * sc), round(w * sc) // 2 * 2, round(h * sc) // 2 * 2
    Image.fromarray((m[Y:Y + Hd, X:X + Wd] * 255).astype("uint8")).save(tmp / "mask.png")
    vf = (s.get("vcrop", "") + "," if s.get("vcrop") else "") + f"scale={Wd}:{Hd}:flags=lanczos,format=rgba"
    a = ["-ss", str(s.get("ss", 0))] + (["-t", str(s["t"])] if s.get("t") else []) + ["-i", s["vsrc"]]
    fc = f"[1:v]{vf}[v];[2:v]format=gray[m];[v][m]alphamerge[va];[0:v][va]overlay={X}:{Y}:shortest=1,format=yuv420p[o]" + (";[1:a]loudnorm=I=-16:TP=-1.5,aresample=48000[a]" if s.get("audio") else "")
    dur = s.get("t") or float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",s["vsrc"]]).decode()) - float(s.get("ss",0))
    cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", str(dur), "-i", str(tmp / "card.png"), *a, "-loop", "1", "-t", str(dur), "-i", str(tmp / "mask.png"),
           "-filter_complex", fc, "-map", "[o]", "-t", f"{dur:.3f}", "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
           *(["-map", "[a]", "-c:a", "aac", "-b:a", "160k", "-ar", "48000"] if s.get("audio") else ["-an"]), "-movflags", "+faststart", s["out"]]
    subprocess.run(cmd, check=True)
    card.convert("RGB").save(s["out"].replace(".mp4", "_poster.jpg"), quality=92)
    print(s["out"], (X, Y, Wd, Hd))
