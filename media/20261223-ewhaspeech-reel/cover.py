"""릴스 커버: 검은 바탕 + 이대 중계 전체 화면 띠(확대 없음, 2026.12.23 사용자 요청) + reel_overlay 제목."""
import subprocess, sys
sys.path.insert(0,'scripts')
from PIL import Image
import reel_overlay as ro
P='media/20261223-ewhaspeech-reel'
subprocess.run(['ffmpeg','-v','error','-y','-ss','130','-i',f'{P}/video/ewhaspeech.mp4','-frames:v','1','-vf','scale=1080:608:flags=lanczos',f'{P}/work/c.png'],check=True)
im=Image.new('RGBA',(1080,1920),(0,0,0,255)); im.paste(Image.open(f'{P}/work/c.png').convert('RGB'),(0,442))
ov=ro.overlay(['국회 169명 저격한','이대생 노빠꾸 발언'])
im.alpha_composite(ov.crop((0,1300,1080,1920)),(0,1300))
im.convert('RGB').save(f'{P}/reel_cover.jpg',quality=93)
