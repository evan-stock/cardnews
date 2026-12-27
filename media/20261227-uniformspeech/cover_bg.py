"""표지 배경: 영상 장면을 Real-ESRGAN으로 키워 가로 폭에 맞춰 맨 위부터 채우고 아래 250px는 검정으로 페이드. 저장소 맨 위에서 실행."""
import subprocess,sys
from PIL import Image,ImageFilter
D="media/20261227-uniformspeech/";PTH=sys.argv[1]
subprocess.run(["ffmpeg","-v","error","-y","-ss",(sys.argv[2] if len(sys.argv)>2 else "18.7"),"-i",D+"video/b.mp4","-frames:v","1","/tmp/cv.png"],check=True)
s=Image.open("/tmp/cv.png").convert("RGB").crop((230,8,1010,712));s.save("/tmp/cvc.png")
subprocess.run([sys.executable,"scripts/cover_upscale.py",PTH,"/tmp/cvc.png","/tmp/cvh.png"],check=True)
h=round(1080*704/780);a=s.resize((1080,h),Image.LANCZOS);b=Image.open("/tmp/cvh.png").convert("RGB").resize((1080,h),Image.LANCZOS)
im=Image.blend(a,b,.85)
c=Image.new("RGB",(1080,1350),(8,9,14));m=Image.new("L",(1,h),255)
for y in range(h-250,h):
    t=(y-h+250)/250;m.putpixel((0,y),round(255*(1-t*t*(3-2*t))))
c.paste(im,(0,0),m.resize((1080,h)));c.save(D+"cand/cover_bg.png")
