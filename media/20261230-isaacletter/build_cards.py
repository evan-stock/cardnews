import json,subprocess
from PIL import Image,ImageDraw,ImageFilter,ImageChops
M='media/20261230-isaacletter'
def g(k,t,o):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',f'{M}-{k}/video/y1.mp4','-frames:v','1',f'{M}/cand/{o}.png'],check=True)
for a in [('e',0.6,'L1'),('e',13.5,'L2'),('e',25.85,'L3'),('f',6.9,'L4'),('d',6.0,'s5'),('g',25.0,'s8')]: g(*a)
# 캐릭터 계단 현상 다듬기
s=Image.open(f'{M}/cand/c_17.2.png').convert('RGB')
b=s.convert('L')
cream=Image.new('L',s.size,0);w=s.copy()
ImageDraw.floodfill(w,(960,470),(255,0,255),thresh=70)
r,gg,bl=w.split()
cream=ImageChops.multiply(ImageChops.multiply(r.point(lambda v:255*(v==255)),gg.point(lambda v:255*(v==0))),bl.point(lambda v:255*(v==255)))
out=cream.filter(ImageFilter.MaxFilter(21))
f=out.copy();ImageDraw.floodfill(f,(0,0),128);full=f.point(lambda v:0 if v==128 else 255)
box=full.getbbox();print('mascot',box)
sm=s.filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.GaussianBlur(1.6))
if box and box[2]-box[0]<700:
    s=Image.composite(sm,s,full.filter(ImageFilter.GaussianBlur(1)))
s.save(f'{M}/cand/mascot.png')
src="영상: 유튜브 '이순채'(12.30)"
def one(n,img,crop,sub,title):
    im=Image.open(f'{M}/cand/{img}.png').convert('RGB').crop(crop);im.save(f'{M}/cand/v{n}.png')
    return dict(kind='single',out=f'{M}/{n}.jpg',cap=f'{M}/cand/w{n}.png',fit='cover',box_w=1000,box_h=625,src=src,title=title,title_size=62,_s=sub,_v=f'{M}/cand/v{n}.png')
sp=[
 one('02','c_5.0',(210,0,1706,935),'그리고 나 본사에서 연락 왔어요',"2,800만 뷰 터진 이삭 알바생\n갑자기 '본사'에서 연락 옴"),
 one('03','c_9.5',(424,0,1920,935),'내가 뭐 잘못해서ㅜ\n연락 온 줄 알았는데',"뭐 잘못한 줄 알고\n일단 '쫄았는데'.."),
 one('04','mascot',(256,60,1656,935),'이삭에서 나 광고 줬어요!!!!!!',"혼내긴커녕 본사가\n'광고'를 맡긴 거였음ㅋㅋ"),
 one('05','s5',(300,0,1796,935),'이삭토스트에서 여러분들께\n편지를 보내왔어요',"그런데 신메뉴 홍보 대신\n꺼낸 건 '편지' 한 통"),
 dict(kind='stack',out=f'{M}/06.jpg',src=src,frames=[dict(img=f'{M}/cand/L1.png',crop=[96,0,1824,1080],shade=0),dict(img=f'{M}/cand/L2.png',crop=[96,0,1824,1080],shade=0)]),
 dict(kind='stack',out=f'{M}/07.jpg',src=src,frames=[dict(img=f'{M}/cand/L3.png',crop=[240,0,1680,900],shade=0),dict(img=f'{M}/cand/L4.png',crop=[96,0,1824,1080],shade=0)]),
 one('08','s8',(424,0,1888,915),"제가 존경하는 브랜드의 일원으로\n함께할 수 있어 진심으로 영광입니다","편지 대신 읽어준 이순채도\n진심으로 '영광'이라고 답함"),
]
import sys;sys.path.insert(0,'scripts')
from video_cap_card import shade,subtitle
from PIL import ImageOps
for s in sp:
    if '_s' in s:
        im=ImageOps.fit(Image.open(s.pop('_v')).convert('RGB'),(1000,625),Image.LANCZOS)
        im=shade(im,alpha=130);subtitle(im,s.pop('_s'),im.height-40,size=48);im.save(s['cap'])
json.dump(sp,open(f'{M}/spec.json','w'),ensure_ascii=False,indent=1)
json.dump([dict(kind='reactions',out=f'{M}/09.jpg',sub='누리꾼 반응',items=[
"유료 광고로 편지를 보내는 본사...\n진짜 미친 센스랑 미친 스윗함이다...",
"와 걍 공홈에 공지로 올려도 됐는데 이걸 뽀나쓰 찔러주면서 광고로 편지를 걸어버리네 갓이삭",
"와 편지를 유료프로모션으로... 감 미쳤다.\n브랜드마케팅 전문가들 고개숙여야할듯...",
"화물운송직에 일하는 사람입니다 (…) 저희도 감동을 받았습니다. 너무 감사합니다.",
"이삭은 진짜 모든 프차의 교본으로 삼아야할 기업인듯"],title='',note="유튜브 '이순채' 영상 댓글(2026.12.30)",bg=f'{M}/cand/v03.png')],open(f'{M}/react.json','w'),ensure_ascii=False,indent=1)
