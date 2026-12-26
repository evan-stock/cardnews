"""스피드 한국 추위 캐러셀(6번 흰 배경, 2장만 영상). 저장소 맨 위에서 실행: python3 media/20261226-speedcold/build.py"""
import json, subprocess, sys
sys.path.insert(0, "scripts")
from PIL import Image, ImageDraw, ImageFilter
from video_cap_card import single, subtitle
I = "media/20261226-speedcold/"; C = I + "cand/"; SRC = "IShowSpeed 유튜브"
T = {3: ("vest", 1000, "결국 시장 가서\n'김장조끼' 풀장착ㅋㅋ"),
     4: ("lie", 1000, "핫도그 한입 물더니\n길바닥에 그대로 '벌러덩'"),
     5: ("bite", 1000, "그 와중에 일행은\n핫도그부터 '뺏어 먹음'"),
     6: ("cola", 1000, "김장조끼 입고 클럽 입장\n근데 이제 '콜라텍'인.."),
     7: ("jjim", 1000, "다음 코스는 '한증막'\n수건까지 야무지게 두름"),
     8: ("bath", 760, "마무리는 '목욕탕'\n이 정도면 한국인 아님?ㅋㅋ")}
def spec(cap, w, t): return {"theme": "light", "kind": "single", "fit": "contain", "box_w": w, "cap_max_h": 860, "box_bg": [255, 255, 255], "cap": cap, "src": SRC, "sub": "", "title": t}
sp = [dict(spec(C + n + ".png", w, t), out=f"{I}{k:02d}.jpg") for k, (n, w, t) in T.items()]
json.dump(sp, open(I + "spec_light.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/video_cap_card.py", I + "spec_light.json"], check=True)
subprocess.run([sys.executable, "scripts/react_light.py", I + "react.json"], check=True)
subprocess.run([sys.executable, "scripts/cover_lay_one.py", C + "cover_bg.png", I + "01.jpg", "'경량패딩' 스피드", "한국 추위에 '참교육'", "“나 곧 초사이언 된다”", "655"], check=True)
# 2장 영상: 틀에 자홍색 상자를 넣어 자리를 찾고 그 위에 영상
VW, VH = 1000, 562; crop = "854:480"
Image.new("RGB", (VW, VH), (255, 0, 255)).save("/tmp/w/m.png")
fr = single(spec("/tmp/w/m.png", VW, "며칠 전까지 싱가포르 있다가\n서울 체감 '영하 20도' 맛보는 중"))
m = fr.convert("RGB").split(); mask = Image.eval(m[1], lambda v: 255 if v < 60 else 0); mask2 = Image.eval(m[0], lambda v: 255 if v > 200 else 0)
from PIL import ImageChops
x, y = ImageChops.multiply(mask, mask2).getbbox()[:2]; x -= x % 2; x, y = 40, y - 2
rm = Image.new("L", (VW, VH), 0); ImageDraw.Draw(rm).rounded_rectangle((0, 0, VW - 1, VH - 1), 18, fill=255); rm.save("/tmp/w/mask.png")
fr.save(C + "frame2.png")
cs = Image.new("RGB", (VW, VH), (0, 255, 0)); s = Image.new("RGBA", (VW, VH), (0, 0, 0, 0))
from xpost_cards import F
f = F("ExtraBold", 50); ImageDraw.Draw(s).text((VW / 2, VH - 46), "“나 곧 초사이언 된다”", font=f, fill=(255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0), anchor="ms"); s.save("/tmp/w/sub.png")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-r", "30", "-i", C + "frame2.png", "-i", I + "video/v1.mp4", "-loop", "1", "-r", "30", "-i", "/tmp/w/mask.png", "-loop", "1", "-r", "30", "-i", "/tmp/w/sub.png",
  "-filter_complex", f"[1:v]fps=30,crop={crop}:(iw-854)/2:0,scale={VW}:{VH}:flags=lanczos,unsharp=5:5:0.4[v];[v][3:v]overlay=enable='gte(t,13.1)'[v1];[v1]format=rgba[v2];[2:v]format=gray[mk];[v2][mk]alphamerge[v3];[0:v][v3]overlay={x}:{y}:shortest=1,format=yuv420p[o]",
  "-map", "[o]", "-map", "1:a", "-t", "17.2", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-c:a", "aac", "-ar", "48000", "-b:a", "160k", "-use_editlist", "0", "-movflags", "+faststart", I + "02.mp4"], check=True)
