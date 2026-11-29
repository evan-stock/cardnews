"""계산기 앞면 회사 스티커(브랜드명)를 프레임마다 찾아 흐리게. 저장소 루트에서 실행."""
import cv2, numpy as np, subprocess, sys
D='media/20261129-aicalc'; SRC=f'{D}/video/v1.mp4'; OUT=f'{D}/cand/clean.mp4'
cap=cv2.VideoCapture(SRC); fps=cap.get(cv2.CAP_PROP_FPS); W=int(cap.get(3)); H=int(cap.get(4))
TPLS=[]
for t,(y0,y1,x0,x1) in ((5,(392,472,148,342)),(9.5,(8,105,162,382)),(10.7,(50,140,200,380))):
    cap.set(cv2.CAP_PROP_POS_MSEC,t*1000); ok,fx=cap.read(); TPLS.append(cv2.cvtColor(fx[y0:y1,x0:x1],cv2.COLOR_BGR2GRAY))
cap.set(cv2.CAP_PROP_POS_FRAMES,0)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(fps),'-i','-',
  '-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p',OUT],stdin=subprocess.PIPE)
prev=None; log=[]
while True:
    ok,fr=cap.read()
    if not ok: break
    g=cv2.cvtColor(fr,cv2.COLOR_BGR2GRAY); best=(0,None)
    for tpl in TPLS:
      for s in np.arange(0.45,1.7,0.05):
        t=cv2.resize(tpl,None,fx=s,fy=s)
        if t.shape[0]>=H or t.shape[1]>=W: continue
        r=cv2.matchTemplate(g,t,cv2.TM_CCOEFF_NORMED); _,mv,_,ml=cv2.minMaxLoc(r)
        if mv>best[0]: best=(mv,(ml[0],ml[1],t.shape[1],t.shape[0]))
    box=best[1] if best[0]>0.45 else prev
    if box is not None and prev is not None and best[0]>0.45:
        box=tuple(int(0.6*a+0.4*b) for a,b in zip(box,prev))
    log.append(round(best[0],2))
    if box is not None:
        x,y,w,h=box; px,py=int(w*.08),int(h*.12)
        x0,y0,x1,y1=max(0,x-px),max(0,y-py),min(W,x+w+px),min(H,y+h+py)
        roi=fr[y0:y1,x0:x1]
        sm=cv2.resize(roi,(max(1,(x1-x0)//14),max(1,(y1-y0)//14)))
        fr[y0:y1,x0:x1]=cv2.GaussianBlur(cv2.resize(sm,(x1-x0,y1-y0),interpolation=cv2.INTER_LINEAR),(0,0),6)
        prev=box
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait()
print('frames',len(log),'low',sum(1 for v in log if v<0.45), 'min',min(log))
