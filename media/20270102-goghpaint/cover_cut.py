import numpy as np,cv2,sys
from PIL import Image,ImageFilter
import onnxruntime as ort,os
def matte(im):
    s=ort.InferenceSession(os.path.expanduser('~/.u2net/isnet-general-use.onnx'),providers=['CPUExecutionProvider'])
    a=np.asarray(im.resize((1024,1024),3)).astype(np.float32)/255-.5
    o=s.run(None,{s.get_inputs()[0].name:a.transpose(2,0,1)[None]})[0][0,0];o=(o-o.min())/(o.max()-o.min())
    return Image.fromarray((o*255).astype('uint8')).resize(im.size,3)
man=Image.open(sys.argv[1]).convert('RGB');bg=Image.open(sys.argv[2]).convert('RGB')
m0=matte(man)
a=np.asarray(man).astype(int);k=man.width/720
yy,xx=np.mgrid[:man.height,:man.width]
red=((a[...,0]>150)&(a[...,1]<60)&(a[...,2]<90)&(yy<700*k)&((xx<304*k)|(xx>472*k))).astype('uint8')
red=cv2.dilate(red,np.ones((int(5*k),)*2,np.uint8))
q=np.asarray(m0).copy();q[red>0]=0
q[(yy>535*k)&(yy<640*k)&(xx<297*k)]=0
n,lab,st,_=cv2.connectedComponentsWithStats((q>90).astype('uint8'));b=1+st[1:,4].argmax();q[(lab!=b)&(q>90)]=0
m0=Image.fromarray(q)
m=m0.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1)).point(lambda v:max(0,min(255,int((v-60)*1.5))))
S,OX,OY=float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);r=S*720/man.width;sz=(round(man.width*r),round(man.height*r))
man=man.resize(sz,3);m=m.resize(sz,3)
L=Image.new('L',bg.size,0);L.paste(m,(OX,OY));P=Image.new('RGB',bg.size);P.paste(man,(OX,OY))
sh=Image.new('L',bg.size,0);sh.paste(L,(18,14));sh=sh.filter(ImageFilter.GaussianBlur(22)).point(lambda v:int(v*.75))
bg.paste((0,0,0),(0,0),sh);bg.paste(P,(0,0),L);bg.save(sys.argv[6])
