"""단체샷 표지 배경: 두 조각을 이어 붙이고 원본 화소로 줄인 뒤 Real-ESRGAN 결과와 반반 섞는다. 인자: 모델.pth"""
import subprocess, sys
from PIL import Image
C="media/20261231-secondrally/cand/"
l,r=[Image.open(C+n).convert("RGB").resize((840,1434)) for n in ("gl.png","gr.png")]
g=Image.new("RGB",(1680,1434)); g.paste(l,(0,0)); g.paste(r,(840,0))
g=g.crop((0,190,1420,1434)); n=g.resize((round(g.width*.755),round(g.height*.755)),Image.LANCZOS); n.save("/tmp/esr/in.png")
subprocess.run(["python3","scripts/cover_upscale.py",sys.argv[1],"/tmp/esr/in.png","/tmp/esr/out.png"],check=True)
h=round(g.height*1080/g.width); a=g.resize((1080,h),Image.LANCZOS); b=Image.open("/tmp/esr/out.png").convert("RGB").resize((1080,h),Image.LANCZOS)
m=Image.blend(a,b,.5); im=Image.new("RGB",(1080,1350)); f=Image.new("L",(1,h),255)
for y in range(h-170,h): f.putpixel((0,y),int(255*(h-y)/170))
im.paste(m,(0,0),f.resize((1080,h))); im.save(C+"cover_group.png")
s=Image.new("RGB",(1080,900)); s.paste(a.crop((0,60,1080,510)),(0,0)); s.paste(m.crop((0,60,1080,510)),(0,450)); s.save("/tmp/esr/cmp.png")
