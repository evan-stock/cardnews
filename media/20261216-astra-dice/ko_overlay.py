"""원본 실험 영상(v1) 속 중국어 글자를 장면별로 같은 바탕색 상자로 덮고 한국어로 다시 쓴 뒤 소리를 뺀 v1_ko.mp4를 만든다.
저장소 루트에서: python media/20261216-astra-dice/ko_overlay.py"""
import json, subprocess, tempfile, os
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
D = Path("media/20261216-astra-dice"); SRC = D / "video/v1.mp4"; OUT = D / "video/v1_ko.mp4"
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
# 이름: (x0,y0,x1,y1, 시작, 끝, 한국어, 굵기, 크기, 글자색, 정렬, 바탕 L/D)
O = [
 (200,372,760,436, 0.0,1.95, "컵 흔드는 영상만 보고, 마지막 숫자 맞혀 봐.", "ExtraBold", 28, (17,17,17), "l", "L"),
 (600,272,960,338, 1.95,3.4, "컵 흔드는 영상만 보고, 마지막 숫자 맞혀 봐.", "Medium", 18, (40,40,40), "c", "L"),
 (262,430,500,478, 1.95,3.4, "영상 분석 중", "Medium", 26, (60,60,60), "l", "L"),
 (520,515,760,572, 3.4,6.1, "컵 덮기 전", "Medium", 34, (30,30,30), "c", "L"),
 (440,576,840,660, 3.4,6.1, "5가 위를 향함", "Black", 54, (17,17,17), "c", "L"),
 (760,150,1240,224, 6.1,10.5, "컵 가장자리 추적", "Black", 44, (17,17,17), "l", "L"),
 (765,236,1150,280, 6.1,10.5, "프레임마다 위아래 움직임 측정", "Medium", 22, (110,110,110), "l", "L"),
 (725,488,1080,532, 12.4,14.65, "마찰·튕김·시작 위치를 바꿔 가며", "Medium", 20, (130,130,130), "l", "L"),
 (725,216,900,262, 10.5,14.65, "3D 시뮬레이션", "Medium", 22, (110,110,110), "l", "L"),
 (725,272,1230,350, 10.5,14.65, "같은 출발점에서", "Medium", 42, (30,30,30), "l", "L"),
 (725,350,1230,455, 10.5,14.65, "1,800번 굴려 봄", "Black", 58, (17,17,17), "l", "L"),
 (480,68,800,114, 14.8,19.8, "부딪히는 소리 듣기", "Medium", 28, (230,230,230), "c", "D"),
 (330,122,950,200, 14.8,19.8, "뚜렷한 충돌음 5번 표시", "Black", 52, (255,255,255), "c", "D"),
 (300,70,980,138, 19.8,23.8, "시뮬레이션 충돌을 실제 소리와 하나씩 맞춤", "Black", 38, (255,255,255), "c", "D"),
 (400,552,880,616, 19.8,21.6, "맞아떨어진 시뮬레이션 1,790개", "Black", 40, (210,215,225), "c", "D"),
 (260,540,1020,640, 21.6,23.8, "가장 잘 맞는 100개로 숫자별 가중 투표", "Black", 36, (240,215,160), "c", "D"),
 (695,50,890,110, 23.8,35.8, "컵 속 궤적 추론", "Black", 30, (255,255,255), "l", "D"),
 (505,72,590,112, 23.8,35.8, "실제", "ExtraBold", 22, (255,255,255), "c", "D"),
 (760,596,1150,654, 23.8,26.0, "받침이 주사위를 밀어 올림", "Black", 34, (215,230,245), "c", "D"),
 (760,596,1150,654, 26.0,28.8, "받침에서 떠서 구르기 시작", "Black", 34, (215,230,245), "c", "D"),
 (760,596,1150,654, 28.8,31.0, "안쪽 벽에 부딪혀 방향 전환", "Black", 34, (240,215,160), "c", "D"),
 (760,596,1150,654, 31.0,35.8, "받침에 떨어져 계속 구름", "Black", 34, (240,215,160), "c", "D"),
 (840,652,1070,694, 23.8,35.8, "가능한 움직임 중 하나", "Medium", 20, (150,150,150), "c", "D"),
 (470,208,780,266, 35.8,38.7, "마지막 숫자는", "Black", 36, (17,17,17), "c", "L"),
 (400,285,870,510, 35.8,38.7, "3", "Black", 190, (17,17,17), "c", "L"),
 (880,190,1070,240, 38.7,44.4, "예측 결과", "Medium", 28, (90,90,90), "c", "L"),
 (825,240,1120,405, 38.7,44.4, "3", "Black", 120, (17,17,17), "c", "L"),
 (890,562,1060,618, 38.7,44.4, "현장 소리", "Medium", 20, (90,90,90), "c", "L"),
 (845,60,1105,140, 44.4,48.0, "예측  3", "Black", 46, (17,17,17), "c", "L"),
 (900,520,1060,560, 44.4,48.0, "윗면 확대", "Medium", 20, (90,90,90), "c", "L"),
 (780,556,1125,655, 44.4,48.0, "3이 위로", "Black", 40, (40,140,110), "l", "L"),
 (72,52,215,97, 38.7,48.0, "연속 촬영", "ExtraBold", 22, (255,255,255), "l", "D"),
]
def grab(t):
    raw = subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-i",str(SRC),"-frames:v","1","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(720,1280,3)
# 프레임마다 상자 바탕을 그 순간 주변 색으로 칠하고(장면 전환 페이드에도 중국어가 비치지 않게),
# 글자는 기준 바탕과 지금 바탕이 다를수록 옅게 그린다.
PAD = 0.2; FPS = 60
items = []
for (x0,y0,x1,y1,a,b,txt,w,sz,col,al,mode) in O:
    fr = grab((a+b)/2); ring = np.concatenate([fr[y0-6:y0-2,x0:x1].reshape(-1,3), fr[y1+2:y1+6,x0:x1].reshape(-1,3)])
    ref = np.median(ring,0)
    m = Image.new("L",(1280,720),0); d = ImageDraw.Draw(m); tx0 = x0+8
    if txt == "3이 위로":
        cy=(y0+y1)//2; d.ellipse([x0+2,cy-17,x0+36,cy+17],fill=255); tx0=x0+48
    f = F(w,sz); bb = d.textbbox((0,0),txt,font=f); tw=bb[2]-bb[0]; th=bb[3]-bb[1]
    tx = tx0-bb[0] if al=="l" else (x0+x1-tw)//2-bb[0]; ty=(y0+y1-th)//2-bb[1]
    d.text((tx,ty),txt,font=f,fill=255)
    tm = np.asarray(m)[y0:y1,x0:x1].astype(np.float32)/255
    ck = None
    if txt == "3이 위로":
        c = Image.new("L",(1280,720),0); dc = ImageDraw.Draw(c); dc.line([(x0+10,cy),(x0+17,cy+8),(x0+29,cy-7)],fill=255,width=4)
        ck = np.asarray(c)[y0:y1,x0:x1].astype(np.float32)/255
    items.append((x0,y0,x1,y1,a,b,np.array(col,np.float32),ref.astype(np.float32),tm,ck))
dec = subprocess.Popen(["ffmpeg","-v","error","-i",str(SRC),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1280x720","-r",str(FPS),"-i","-","-an",
                        "-c:v","libx264","-preset","veryfast","-crf","16","-pix_fmt","yuv420p",str(OUT)],stdin=subprocess.PIPE)
n = 0
while True:
    buf = dec.stdout.read(1280*720*3)
    if len(buf) < 1280*720*3: break
    fr = np.frombuffer(buf,np.uint8).reshape(720,1280,3).copy(); t = n/FPS; n += 1
    for (x0,y0,x1,y1,a,b,col,ref,tm,ck) in items:
        if not (a-PAD <= t <= b+PAD): continue
        ring = np.concatenate([fr[y0-6:y0-2,x0:x1].reshape(-1,3), fr[y1+2:y1+6,x0:x1].reshape(-1,3)]).astype(np.float32)
        cur = np.median(ring,0)
        k = float(np.clip((t-(a-PAD))/(2*PAD),0,1)*np.clip(((b+PAD)-t)/(2*PAD),0,1))
        orig = fr[y0:y1,x0:x1].astype(np.float32)
        box = np.empty_like(orig); box[:] = cur
        al_ = tm[...,None]; box = box*(1-al_) + col*al_
        if ck is not None: box = box*(1-ck[...,None]) + 255*ck[...,None]
        box = orig*(1-k) + box*k
        fr[y0:y1,x0:x1] = box.clip(0,255).astype(np.uint8)
    enc.stdin.write(fr.tobytes())
enc.stdin.close(); enc.wait(); dec.wait()
print(OUT, n)
