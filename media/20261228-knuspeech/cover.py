"""표지: 매일신문 생중계 장면(화질 올림) + 인물 강조 + lay one + 인용 상자. 저장소 맨 위에서 실행."""
import os,subprocess,sys
import numpy as np,onnxruntime as ort
from PIL import Image,ImageFilter
M="media/20261228-knuspeech/";W,H=1080,1350;V=M+"video/room.mp4";T=float(os.environ.get("T","7.5"))
X,CW=int(os.environ.get("X","405")),585          # 원본 1280x590에서 로고·자막 띠 없는 자리
subprocess.run(["ffmpeg","-v","error","-y","-ss",str(T),"-i",V,"-frames:v","1","-vf",f"crop={CW}:584:{X}:6","/tmp/k_in.png"],check=True)
subprocess.run([sys.executable,"scripts/cover_upscale.py","/tmp/m/realesr-general-x4v3.pth","/tmp/k_in.png","/tmp/k_up.png"],check=True)
ph=round(584*W/CW);sz=(W,ph)
im=Image.blend(Image.open("/tmp/k_in.png").convert("RGB").resize(sz,1),Image.open("/tmp/k_up.png").convert("RGB").resize(sz,1),.75)
s=ort.InferenceSession("/tmp/m/isnet-general-use.onnx")
a=np.asarray(im.resize((1024,1024),1)).astype(np.float32)/255-.5
o=s.run(None,{s.get_inputs()[0].name:a.transpose(2,0,1)[None]})[0].squeeze();o=(o-o.min())/(o.max()-o.min())
m=Image.fromarray((o*255).astype(np.uint8)).resize(sz,1).filter(ImageFilter.GaussianBlur(1));m.save("/tmp/k_mask.png")
bg=im.point(lambda v:int(v*.72));sh=Image.new("L",sz,0);sh.paste(m.point(lambda v:int(v*.7)),(16,12))
bg.paste((0,0,0),(0,0),sh.filter(ImageFilter.GaussianBlur(22)));bg.paste(im,(0,0),m)
f=Image.new("L",(1,ph),255)
for y in range(850,ph): f.putpixel((0,y),max(0,int(255*(1010-y)/160)))   # 발언대 아래 영문은 어둡게 지움
cv=Image.new("RGB",(W,H),(8,3,5));cv.paste(bg,(0,0),f.resize(sz));cv.save("/tmp/k_bg.png")
subprocess.run([sys.executable,"scripts/cover_lay_one.py","/tmp/k_bg.png",M+"01.jpg","'룸싸롱' 꺼낸 경북대생","'5·18 전날' 벌어진 일","“술판을 벌였던|역겨운 기성 정치권이”","610"],check=True)
