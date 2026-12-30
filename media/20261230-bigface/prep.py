"""장면 준비: 원본 프레임에서 전화번호·주소·상호·로고를 가리고 잘라 cand/에 저장"""
import subprocess,sys,json
from PIL import Image,ImageFilter,ImageDraw
D='media/20261230-bigface'
def fr(k,t):
    p=f'/tmp/bf/fr2/{k}_{t}.png'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',f'{D}-{k}/video/y1.mp4','-frames:v','1',p],check=True)
    return Image.open(p).convert('RGB')
def blur(im,poly,r=22):
    m=Image.new('L',im.size,0);ImageDraw.Draw(m).polygon([tuple(p) for p in poly],fill=255)
    im.paste(im.filter(ImageFilter.GaussianBlur(r)),(0,0),m.filter(ImageFilter.GaussianBlur(4)))
    return im
def rect(a,b,c,d): return [(a,b),(c,b),(c,d),(a,d)]
for s in json.load(open(f'{D}/scenes.json')):
    im=fr(s['k'],s['t'])
    for b in s.get('blur',[]): blur(im,b if isinstance(b[0],list) else rect(*b))
    im.crop(s['crop']).save(f"{D}/cand/{s['out']}.png")
