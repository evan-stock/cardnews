from PIL import Image, ImageDraw, ImageFilter
import sys
sys.path.insert(0,'scripts')
from xpost_cards import F
a=Image.open('/mnt/user-data/uploads/9f3918d9-image.webp').convert('RGB')
S=1080/566
A=a.resize((1080,round(602*S)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,80,2))
H=A.height; x0=round(362*S); pw=1080-x0
bust=Image.open('media/20261204-satoshi/cand/bust2.jpg').convert('RGB')
bw,bh=bust.size
ch=int(bh*0.86); cw=int(ch*pw/H)
cx=int(bw*0.44); top=int(bh*-0.0)
crop=bust.crop((cx-cw//2,max(0,int(bh*0.0)),cx-cw//2+cw,ch)).resize((pw,H),Image.LANCZOS)
# shift down: put image lower so bubble area on top is background
canvas=Image.new('RGB',(pw,H),(30,30,30))
canvas.paste(crop,(0,0))
A.paste(canvas,(x0,0))
d=ImageDraw.Draw(A)
d.line((x0,0,x0,H),fill=(15,15,15),width=6)
def bubble(box,lines,size):
    d.ellipse(box,fill='white',outline='black',width=5)
    f=F('Black',size); lh=int(size*1.25)
    cy=(box[1]+box[3])//2 - lh*len(lines)//2
    cx=(box[0]+box[2])//2
    for i,l in enumerate(lines):
        w=d.textlength(l,font=f); d.text((cx-w/2,cy+i*lh),l,font=f,fill='black')
bubble((x0+10,8,1072,250),["내 비트코인?"],40)
bubble((x0-120,850,1075,1140),["원한다면 가져가라","찾아봐라!","110만 개 전부","거기 두고 왔다"],36)
def box(b,lines,size):
    f=F('ExtraBold',size); lh=int(size*1.3)
    y=b[1]+((b[3]-b[1])-lh*len(lines))//2
    for i,l in enumerate(lines):
        w=d.textlength(l,font=f); d.text(((b[0]+b[2])/2-w/2,y+i*lh),l,font=f,fill='black')
box((533,22,650,192),["2026년","겨울"],30)
box((25,760,320,1085),["그 한마디에","세상은","'대해킹 시대'를","맞이했다"],36)
d.ellipse((300,330,470,390),fill="white",outline="black",width=3)
f=F("Black",32);w=d.textlength("와아아!",font=f);d.text((385-w/2,340),"와아아!",font=f,fill=(190,20,30))
A.save('/tmp/op/step2.jpg',quality=92)
A.save('media/20261204-satoshi/cand/op_panel.jpg',quality=95)
C=Image.new('RGB',(1080,1350),(8,8,10))
P=A.resize((round(1080*980/A.height),980),Image.LANCZOS)
C.paste(P,((1080-P.width)//2,12))
C.save('media/20261204-satoshi/cand/cover_op.jpg',quality=95)
