import cv2,numpy as np,mediapipe as mp
from mediapipe.tasks.python import vision,BaseOptions
det=vision.FaceDetector.create_from_options(vision.FaceDetectorOptions(base_options=BaseOptions(model_asset_path='/tmp/w/face.tflite'),min_detection_confidence=.5))
cap=cv2.VideoCapture('/tmp/w/s1.mp4');F=[]
while len(F)<165:
    ok,f=cap.read()
    if not ok:break
    F.append(f[:,116:1164])
h,w=F[0].shape[:2];B=[]
for f0 in F:
    b=[];f=cv2.copyMakeBorder(f0,60,60,120,120,cv2.BORDER_REPLICATE);h2,w2=f.shape[:2]
    for sz in(502,300):
        for y in sorted({*range(0,h2-sz+1,sz//2),h2-sz}):
            for x in sorted({*range(0,w2-sz+1,sz//2),w2-sz}):
                t=cv2.cvtColor(cv2.resize(f[y:y+sz,x:x+sz],(384,384)),cv2.COLOR_BGR2RGB)
                for d in det.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=t)).detections:
                    q=d.bounding_box;k=sz/384;b.append((x+q.origin_x*k-120,y+q.origin_y*k-60,q.width*k,q.height*k))
    B.append(b)
wr=cv2.VideoWriter('/tmp/w/s_blur.mp4',cv2.VideoWriter_fourcc(*'mp4v'),30,(w,h))
for i,f in enumerate(F):
    m=np.zeros((h,w),np.uint8)
    for j in range(max(0,i-6),min(len(F),i+7)):
        for x,y,a,b in B[j]: cv2.ellipse(m,(int(x+a/2),int(y+b/2-b*.05)),(int(a*.56),int(b*.66)),0,0,360,255,-1)
    s=cv2.resize(cv2.resize(cv2.GaussianBlur(f,(0,0),10),(w//18,h//18),interpolation=cv2.INTER_AREA),(w,h),interpolation=cv2.INTER_LINEAR)
    a=cv2.GaussianBlur(m,(0,0),4)[...,None]/255
    wr.write((f*(1-a)+s*a).astype('uint8'))
wr.release()
