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
VIDS = [("02", "cold/02.mp4", 0, 17.1, (46, 286, 988, 550), 11.5, "싱가포르에서 '경량패딩'만 입고 왔다가\n서울 '체감 영하 20도'에 호되게 당함"),
        ("06", "10692149121.mp4", 0, 12.9, (0, 0, 668, 370), 11.7, "목욕탕까지 같이 간 '타잔'이\n'이강인' 물었더니 처음 듣는대ㄷㄷ"),
        ("09", "j2.mp4", 0, 9.2, (215, 0, 1040, 576), 7.7, "저녁 먹으러 간 곱창집에선 '민니'가\n'줴줴이야'까지 가르침ㅋㅋ")]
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
vest = {**old["03"], "cap": str(C / "vest.png")}; vest.pop("cap_crop", None)
NEW = [("03", "03", "차 안으로 피신했더니 '하츠투하츠'가\n'약과' 먹여줌, 점수는 9점"), (None, "04", "결국 시장 가서 '김장조끼' 장착\n이제 좀 살 것 같음ㅋㅋ"),
       ("04", "05", "그래도 추우니까 '찜질방' 직행\n식케이·김하온이랑 '양머리'까지"), ("07", "07", "몸 풀리니까 바로 '미야오'랑\n길 한복판에서 합동 '댄스'"),
       ("08", "08", "그러다 갑자기 '지젤' 경호원 되더니\n대신 '총' 맞고 쓰러짐ㅋㅋ")]
sp = [{**(old[a] if a else vest), "title": t, "out": str(ID / f"{b}.jpg")} for a, b, t in NEW]
json.dump(sp, open(ID / "spec.json", "w"), ensure_ascii=False, indent=1)
r = json.load(open(ID / "v3/react.json"))
r[0]["items"] = ["하필 1년중 제일 추울때 왔네", "이 날씨에 경량패딩은ㅋㅋㅋ", "강인누구신지ㅋㅋ", "아니 도대체 민니는\n줴줴이야 밈을 어케아는거야 ㅋㅋ", "외국인이 외국인한테 한국 유행어\n알려주는게 개웃기넼ㅋㅋㅋㅋ"]
json.dump(r, open(ID / "react.json", "w"), ensure_ascii=False, indent=1)
