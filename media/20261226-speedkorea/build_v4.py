"""'줴줴이야' 판: 표지 배경, 영상 장 3개(원본 SRC, 저장소에 안 둠), 사진 장·반응 장 spec. 저장소 맨 위에서 실행."""
import sys, json, subprocess
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, "scripts")
import video_cap_card as V
ID = Path("media/20261226-speedkorea"); C = ID / "cand"; SRC = Path("/tmp/dl")
LIVE = "아이쇼스피드 유튜브 라이브(2026.12.26)"
# 표지는 build_cover_v6.py
# 영상 장: no, 파일, 시작, 길이, 크롭(x, y, w, h), 정지 화면 시각, 제목
VIDS = [("09", "j2.mp4", 0, 9.2, (215, 0, 1040, 576), 7.7, "'민니'한테 '줴줴이야'까지 배움\n이렇게 '한국 패치' 완료ㅋㅋ"),
        ("02", "10691864061.mp4", 0, 31.3, (0, 0, 1280, 708), 2.4, "'곤룡포' 입고 '김성원' 만남\n스피드 '한국 패치' 시작됨"),
        ("05", "10692149121.mp4", 0, 12.9, (0, 0, 668, 370), 11.7, "땀 뺐으니 '타잔'이랑 목욕탕\n근데 '이강인'을 모름ㄷㄷ")]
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
NEW = {"03": "'하츠투하츠'가 약과 먹이니\n바로 '9점', 입맛부터 적응함", "04": "먹었으면 이제 지질 차례\n'식케이·김하온'이랑 양머리",
       "06": "그래도 '춤'은 바로 통함\n'미야오'랑 길 한복판 댄스", "07": "흥 오른 김에 '드라마'까지\n'지젤' 지키다 총 맞음ㅋㅋ", "08": "다시 살아나서 만난 '이영지'\n이번엔 '누나' 호칭을 배움"}
sp = [{**old[a], "title": NEW[b], "out": str(ID / f"{b}.jpg")} for a, b in (("03", "03"), ("04", "04"), ("07", "06"), ("08", "07"), ("09", "08"))]
json.dump(sp, open(ID / "spec.json", "w"), ensure_ascii=False, indent=1)
r = json.load(open(ID / "v3/react.json"))
r[0]["items"] = ["아니 도대체 민니는\n줴줴이야 밈을 어케아는거야 ㅋㅋ", "외국인이 외국인한테 한국 유행어\n알려주는게 개웃기넼ㅋㅋㅋㅋ", "풀코스로 즐기긴 하네 ㅋㅋㅋㅋㅋ", "강인누구신지ㅋㅋ", "아니 근데 활동량 지리네ㅋㅋ\n하루만에 다 만난거임?"]
json.dump(r, open(ID / "react.json", "w"), ensure_ascii=False, indent=1)
