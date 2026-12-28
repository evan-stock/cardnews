"""표지: 백악관 공식 사진(트럼프) 누끼 + 그림자, 뒤는 아바나 공습 영상 장면. 저장소 맨 위에서 실행."""
import os,subprocess,sys
import numpy as np, onnxruntime as ort
from PIL import Image,ImageFilter,ImageEnhance
M="media/20261228-cubastrike/";C=M+"cand/";W,H=1080,1350;K=1.36;DX=-70;DY=-225
def up(a,b):
    if not os.path.exists(b): subprocess.run([sys.executable,"scripts/cover_upscale.py","/tmp/m/realesr-general-x4v3.pth",a,b],check=True)
    return Image.open(b).convert("RGB")
raw=Image.open(C+"trump_wh.jpg").convert("RGB").crop((0,0,900,1152));raw.save("/tmp/c_in.png")
sz=(round(900*K),round(1152*K));u=up("/tmp/c_in.png","/tmp/c_up.png").resize(sz,1)
im=Image.blend(raw.resize(sz,1),u,.6)
s=ort.InferenceSession("/tmp/m/isnet-general-use.onnx")
a=np.asarray(raw.resize((1024,1024),1)).astype(np.float32)/255-.5
o=s.run(None,{s.get_inputs()[0].name:a.transpose(2,0,1)[None]})[0].squeeze();o=(o-o.min())/(o.max()-o.min())
o=np.clip((o-.15)/.7,0,1)
m=Image.fromarray((o*255).astype(np.uint8)).resize(sz,1).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.2));m.save("/tmp/c_mask.png")
sky=Image.open(C+"sky.png").convert("RGB").crop((0,40,360,490));sky.save("/tmp/s_in.png")
bg=Image.blend(sky.resize((W,H),1),up("/tmp/s_in.png","/tmp/s_up.png").resize((W,H),1),.7)
bg=ImageEnhance.Contrast(ImageEnhance.Color(bg).enhance(1.35)).enhance(1.5)
fg=Image.new("RGB",(W,H));fg.paste(im,(DX,DY));mk=Image.new("L",(W,H),0);mk.paste(m,(DX,DY))
sh=Image.new("L",(W,H),0);sh.paste(mk.point(lambda v:int(v*.75)),(18,14))
bg.paste((0,0,0),(0,0),sh.filter(ImageFilter.GaussianBlur(22)));bg.paste(fg,(0,0),mk);bg.save(M+"cand/cover_bg.png")
subprocess.run([sys.executable,"scripts/cover_lay_one.py",M+"cand/cover_bg.png",M+"01.jpg","\"'전쟁' 안 한다\"던 트럼프","쿠바까지 '때린' 이유","평화상 안줘?|어 알겠어","600"],check=True,env={**os.environ,"KX":"700"})
