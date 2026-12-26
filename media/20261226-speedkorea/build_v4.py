"""'줴줴이야' 판: 표지 배경, 영상 장 3개(원본 SRC, 저장소에 안 둠), 사진 장·반응 장 spec. 저장소 맨 위에서 실행."""
import sys, json, subprocess
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, "scripts")
import video_cap_card as V
ID = Path("media/20261226-speedkorea"); C = ID / "cand"; SRC = Path("/tmp/dl")
LIVE = "아이쇼스피드 유튜브 라이브(2026.12.26)"
# 표지 배경: 화질 올린 장면과 원본을 섞어 가로 폭에 맞추고 아래만 검정으로 페이드
u = Image.open(SRC / "cu.png").convert("RGB"); o = Image.open(SRC / "cc.png").convert("RGB")
h = round(1080 * o.height / o.width)
s = Image.blend(o.resize((1080, h), Image.LANCZOS), u.resize((1080, h), Image.LANCZOS), .75).point(lambda v: min(255, round(v * 1.1)))
m = Image.new("L", (1, h), 255)
for y in range(620, h): m.putpixel((0, y), max(0, int(255 * (830 - y) / 210)))
bg = Image.new("RGB", (1080, 1350)); bg.paste(s, (0, 0), m.resize((1080, h))); bg.save(C / "cover_bg_v4.png")
# 영상 장: no, 파일, 시작, 길이, 크롭(x, y, w, h), 정지 화면 시각, 제목
VIDS = [("02", "j2.mp4", 0, 9.2, (215, 0, 1040, 576), 7.7, "곱창집에서 만난 '민니'가\n'줴줴이야' 직접 가르침ㅋㅋ"),
        ("03", "10691864061.mp4", 0, 31.3, (0, 0, 1280, 708), 2.4, "6400만 유튜버 한국 라방\n시작부터 '김성원' 트럼펫ㅋㅋ"),
        ("06", "10692149121.mp4", 0, 12.9, (0, 0, 668, 370), 11.7, "목욕탕 같이 간 '타잔'이\n'이강인' 아냐니까 모름ㅋㅋ")]
for no, f, st, du, (x, y, w, hh), still, title in VIDS:
    BW = 1000; BH = round(BW * hh / w / 2) * 2; TOP = 260; out = ID / f"{no}.mp4"
    Image.new("RGB", (BW, BH)).save("/tmp/dl/blank.png")
    card = V.single({"theme": "light", "cap": "/tmp/dl/blank.png", "top": TOP, "src": LIVE, "sub": "", "title": title}).convert("RGBA")
    k = Image.new("L", card.size, 255); ImageDraw.Draw(k).rounded_rectangle((40, TOP, 40 + BW - 1, TOP + BH - 1), 18, fill=0)
    card.putalpha(k); card.save("/tmp/dl/card.png")
    fc = f"[0:v]fps=30,crop={w}:{hh}:{x}:{y},scale={BW}:{BH}:flags=lanczos,setsar=1,setpts=PTS-STARTPTS,pad=1080:1350:40:{TOP}[a];[a][1:v]overlay=0:0,format=yuv420p[v];[0:a]asetpts=PTS-STARTPTS,aresample=48000[s]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(st), "-t", str(du), "-i", str(SRC / f), "-i", "/tmp/dl/card.png", "-filter_complex", fc, "-map", "[v]", "-map", "[s]",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "160k", "-t", str(du), "-use_editlist", "0", "-movflags", "+faststart", str(out)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(still), "-i", str(out), "-frames:v", "1", "-q:v", "2", str(ID / f"{no}_still.jpg")], check=True)
# 사진 장: v3 장면을 그대로 쓰고 번호만 맞춘다
old = {Path(s["out"]).stem: s for s in json.load(open(ID / "v3/spec.json"))}
sp = [{**old[a], "out": str(ID / f"{b}.jpg")} for a, b in (("03", "04"), ("04", "05"), ("07", "07"), ("08", "08"), ("09", "09"))]
json.dump(sp, open(ID / "spec.json", "w"), ensure_ascii=False, indent=1)
r = json.load(open(ID / "v3/react.json"))
r[0]["items"] = ["아니 도대체 민니는\n줴줴이야 밈을 어케아는거야 ㅋㅋ", "외국인이 외국인한테 한국 유행어\n알려주는게 개웃기넼ㅋㅋㅋㅋ", "풀코스로 즐기긴 하네 ㅋㅋㅋㅋㅋ", "강인누구신지ㅋㅋ", "아니 근데 활동량 지리네ㅋㅋ\n하루만에 다 만난거임?"]
json.dump(r, open(ID / "react.json", "w"), ensure_ascii=False, indent=1)
