"""릴스 커버: 검은 바탕 + 가로 띠(왼쪽 국회 표결, 오른쪽 이대생 발언) + reel_overlay 제목. 커버라 아래 그라데이션은 뺀다."""
import subprocess, sys
sys.path.insert(0,'scripts')
from PIL import Image, ImageDraw
import reel_overlay as ro
P='media/20261223-ewhaspeech-reel'
def fr(src,ss,crop,out,extra=''):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-i',src,'-frames:v','1','-vf',f'crop={crop},scale=540:720:flags=lanczos{extra}',out],check=True); return Image.open(out).convert('RGB')
im=Image.new('RGB',(1080,1920))
im.paste(fr(f'{P}/video/kbsvote.mp4',23.0,'720:960:310:100',f'{P}/work/c1.png'),(0,330))
im.paste(fr(f'{P}/video/ewhaspeech.mp4',130,'150:200:850:340',f'{P}/work/c2.png',',unsharp=5:5:0.8'),(540,330))
ImageDraw.Draw(im).rectangle((537,330,542,1049),fill=(0,0,0))
ov=ro.overlay(['국회 169명 저격한','이대생 노빠꾸 발언'])
im=im.convert('RGBA')
im.alpha_composite(ov.crop((0,1300,1080,1920)),(0,1300))  # 제목·로고 부분만(배경이 검정이라 그라데이션은 안 보인다)
im.convert('RGB').save(f'{P}/reel_cover.jpg',quality=93)
