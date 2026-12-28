"""표지 배경: 2024.11.1 최고위 MBC 중계 장면(화질 개선본+원본 섞기) + 누끼 + 그림자. cand 폴더에서 실행."""
import numpy as np, onnxruntime as ort
from PIL import Image, ImageFilter
raw=Image.open("face_raw.png").convert("RGB"); W,H=1080,1350
crop=(80,0,80+round(raw.height*.8),raw.height)
if crop[2]>raw.width: crop=(raw.width-round(raw.height*.8),0,raw.width,raw.height)
u=Image.open("face_up.png").convert("RGB"); k=u.width/raw.width
A=u.crop(tuple(round(v*k) for v in crop)).resize((W,H),Image.LANCZOS); B=raw.crop(crop).resize((W,H),Image.LANCZOS)
im=Image.blend(B,A,.65)
s=ort.InferenceSession("/tmp/m/isnet-general-use.onnx")
a=(np.asarray(im.resize((1024,1024),1)).astype(np.float32)/255-.5)
o=s.run(None,{s.get_inputs()[0].name:a.transpose(2,0,1)[None]})[0].squeeze(); o=(o-o.min())/(o.max()-o.min())
m=Image.fromarray((o*255).astype(np.uint8)).resize((W,H),1).filter(ImageFilter.GaussianBlur(1)); m.save("mask.png")
bg=im.filter(ImageFilter.GaussianBlur(3)).point(lambda v:int(v*.72))
sh=Image.new("L",(W,H),0); sh.paste(m.point(lambda v:int(v*.75)),(18,14))
bg.paste((0,0,0),(0,0),sh.filter(ImageFilter.GaussianBlur(22))); bg.paste(im,(0,0),m); bg.save("cover_bg.png")
