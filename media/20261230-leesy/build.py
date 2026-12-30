"""20261230-leesy: 표지(제미나이로 화질 올린 CCTV 장면 + 군인 테이블 카드), 6번 흰 배경 안쪽 장, 영상 장 2개."""
import json, os, subprocess, sys
sys.path.insert(0, "scripts")
from PIL import Image, ImageDraw, ImageFilter
from video_cap_card import single
D = "media/20261230-leesy"; C = D + "/cand"; V = D + "/video/src.mp4"
def grab(t, crop, out):
    x, y, w, h = crop
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",V,"-vf",f"crop={w}:{h}:{x}:{y}","-frames:v","1",out],check=True)
SRC = "대구 냉면집 인스타그램 매장 영상(2026.12.24)"
# 표지
g = Image.open(C + "/gemini_up.png").convert("RGB").resize((1080, 1352), Image.LANCZOS)
UP = 130
bg = Image.new("RGB", (1080, 1350), (8, 8, 10)); fm = Image.new("L", (1, 1352), 255)
for yy in range(1100, 1352): fm.putpixel((0, yy), round(255 * (1351 - yy) / 251))
bg.paste(g, (0, -UP), fm.resize((1080, 1352))); bg.save(C + "/cover_bg.png")
subprocess.run([sys.executable,"scripts/cover_lay_one.py",C+"/cover_bg.png",D+"/01.jpg","아들 입대시킨 '이승엽'","식당서 '후다닥' 나간 이유","남의 아들 같지|않으셨답니다","600"],check=True)
grab(28.6, (0, 540, 1080, 780), C + "/soldiers.png")
card = Image.open(C + "/soldiers.png").convert("RGB").resize((400, 289), Image.LANCZOS)
im = Image.open(D + "/01.jpg").convert("RGB"); cx, cy = 640, 280
sh = Image.new("L", im.size, 0); ImageDraw.Draw(sh).rectangle((cx+6, cy+10, cx+406, cy+299), fill=150)
im.paste((0,0,0), (0,0), sh.filter(ImageFilter.GaussianBlur(16))); im.paste(card, (cx, cy)); im.save(D + "/01.jpg", quality=93)
# 안쪽 사진 장
base = dict(theme="light", kind="single", fit="contain", box_w=1000, cap_max_h=880)
grab(28.6, (0, 420, 1080, 900), C + "/s3.png")
t = Image.open(C + "/ig_text.png").convert("RGB"); t = t.crop((0, 0, t.width, 253)); s = 2
t = t.resize((t.width * s, t.height * s), Image.LANCZOS); d = ImageDraw.Draw(t)
for x0, y0, x1 in ((358*s, 39*s, 537*s), (20*s, 75*s, 158*s)): d.line((x0, y0, x1, y0), fill=(226, 32, 32), width=6)
t.save(C + "/s5.png")
cards = [
 ("03.jpg","s3.png",SRC,"마침 다음 날이 최근 입대한 큰아들 첫 면회","남의 아들 같지 않았던\n'군인 아빠' 이승엽",{}),
 ("05.jpg","s5.png","대구 냉면집 인스타그램(2026.12.29)","그럼 사인이라도 해 주고 가시라 붙잡았지만","사인 부탁이 '민망해서'\n후다닥 나간 국민타자",{"pad":40,"box_bg":(37,40,47)}),
]
for o, c, src, sub, ti, ex in cards:
    single({**base, "cap": f"{C}/{c}", "src": src, "sub": sub, "title": ti, **ex}).save(f"{D}/{o}", quality=93)
# 영상 장(배경음악은 빼고 무음)
def vid(out, t0, dur, crop, sub, ti):
    x, y, w, h = crop; bh = round(h * 1000 / w) // 2 * 2
    key = Image.new("RGB", (1000, bh), (255, 0, 255)); key.save("/tmp/w/key.png")
    c = single({**base, "cap": "/tmp/w/key.png", "src": SRC, "sub": sub, "title": ti})
    px = c.load(); ys = [yy for yy in range(1350) if px[540, yy] == (255, 0, 255)]; top = ys[0] - 2
    m = Image.new("L", (1000, bh), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 999, bh - 1), 18, fill=255); m.save("/tmp/w/m.png"); c.save("/tmp/w/base.png")
    subprocess.run(["ffmpeg","-v","error","-y","-loop","1","-r","30","-i","/tmp/w/base.png","-ss",str(t0),"-t",str(dur),"-i",V,"-loop","1","-i","/tmp/w/m.png","-f","lavfi","-i","anullsrc=r=44100:cl=stereo",
      "-filter_complex",f"[1:v]crop={w}:{h}:{x}:{y},scale=1000:{bh}:flags=lanczos,format=rgba[v];[2:v]format=gray[m];[v][m]alphamerge[a];[0:v][a]overlay=40:{top}:shortest=1,format=yuv420p[o]",
      "-map","[o]","-map","3:a","-t",str(dur),"-c:v","libx264","-crf","17","-preset","medium","-c:a","aac","-b:a","128k","-movflags","+faststart",out],check=True)
vid(D+"/02.mp4", 5.3, 12.9, (0, 480, 1080, 880), "크리스마스이브, 대구의 한 냉면집 계산대", "'이승엽'이 홀에 있던\n군인 3명 밥값도 내겠다 함")
vid(D+"/06.mp4", 34.2, 11, (0, 480, 1080, 840), "이승엽이 떠난 뒤에야 이야기를 전해 들은 군인들", "고맙단 인사를 못 해\n'많이 아쉬워했다'고")
vid(D+"/04.mp4", 18.4, 7.4, (0, 480, 1080, 880), "군인은 원래 30% 할인이라고 사장님이 말려도", "만두·수육·감자전까지 얹어\n'8만 원'쯤 결제함")
