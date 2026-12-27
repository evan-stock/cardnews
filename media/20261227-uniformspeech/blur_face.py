"""미성년 발언자 얼굴 흐리게: 첫 장면 얼굴 무늬를 따라가며 타원으로 흐린다. 저장소 맨 위에서 실행."""
import cv2,numpy as np,subprocess,sys
D="media/20261227-uniformspeech/video/"
T0=(560,100,760,300)  # a.mp4 첫 장면의 얼굴 자리(원본 좌표), 얼굴 가운데 (662,232)
def track(path):
    ok,f0=cv2.VideoCapture(D+"a.mp4").read();x0,y0,x1,y1=T0
    h=lambda f:cv2.resize(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
    t=h(f0)[y0//2:y1//2,x0//2:x1//2]
    c=cv2.VideoCapture(path);xs=[];ys=[]
    while True:
        ok,f=c.read()
        if not ok:break
        r=cv2.matchTemplate(h(f)[20:200,180:480],t,cv2.TM_CCOEFF_NORMED);_,v,_,l=cv2.minMaxLoc(r)
        good=v>.55
        xs.append((l[0]+180)*2+102 if good else np.nan);ys.append((l[1]+20)*2+132 if good else np.nan)
    def sm(a):
        a=np.array(a);i=np.arange(len(a));k=~np.isnan(a);a=np.interp(i,i[k],a[k])
        a=np.array([np.median(a[max(0,j-7):j+8]) for j in i]);w=np.ones(9)/9
        return np.convolve(np.pad(a,4,mode="edge"),w,"valid")
    return sm(xs),sm(ys)
def blur(f,cx,cy):
    h,w=f.shape[:2]
    s=cv2.resize(f,(w//4,h//4),interpolation=cv2.INTER_AREA);s=cv2.resize(cv2.GaussianBlur(s,(0,0),6.5),(w,h))
    m=np.zeros((h,w),np.uint8);cv2.ellipse(m,(int(cx),int(cy)),(84,112),0,0,360,255,-1);m=cv2.GaussianBlur(m,(0,0),9)[...,None].astype(np.uint16)
    return ((f*(255-m)+s*m)//255).astype(np.uint8)
if __name__=="__main__":
    for n in ("a","b"):
        p=f"{D}{n}.mp4";X,Y=track(p);print(n,X.min(),X.max(),Y.min(),Y.max())
        c=cv2.VideoCapture(p)
        e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1280x720","-r","30000/1001","-i","-","-i",p,"-map","0:v","-map","1:a","-c:v","libx264","-crf","15","-preset","veryfast","-pix_fmt","yuv420p","-c:a","copy",f"{D}{n}_blur.mp4"],stdin=subprocess.PIPE)
        for x,y in zip(X,Y):
            ok,f=c.read()
            if not ok:break
            e.stdin.write(blur(f,x,y).tobytes())
        e.stdin.close();e.wait()
