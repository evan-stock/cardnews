from PIL import Image, ImageDraw, ImageFilter
import sys
sys.path.insert(0,'scripts')
from xpost_cards import F
X=float(sys.argv[1]) if len(sys.argv)>1 else 470; Y=float(sys.argv[2]) if len(sys.argv)>2 else 80; WD=float(sys.argv[3]) if len(sys.argv)>3 else 250
a=Image.open('/mnt/user-data/uploads/9f3918d9-image.webp').convert('RGB')
S=1080/566
A=a.resize((1080,round(602*S)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,80,2))
cut=Image.open('media/20261204-satoshi/cand/bust1_cut.png')
head=cut.crop((300,30,880,760))
_a=head.split()[3]; _g=Image.linear_gradient('L').resize(head.size)
_f=_g.point(lambda v: 255 if v<200 else max(0,int(255-(v-200)*255/55)))
from PIL import ImageChops as _C
head.putalpha(_C.multiply(_a,_f))
w=round(WD*S); h=round(head.height*w/head.width)
head=head.resize((w,h),Image.LANCZOS)
# clip to right panel
x0=round(362*S)
layer=Image.new('RGBA',A.size,(0,0,0,0)); layer.paste(head,(round(X*S-w/2),round(Y*S)),head)
m=Image.new('L',A.size,0); ImageDraw.Draw(m).rectangle((x0,0,1080,A.height),fill=255)
from PIL import ImageChops
alpha=ImageChops.multiply(layer.split()[3],m); layer.putalpha(alpha)
A=Image.alpha_composite(A.convert('RGBA'),layer).convert('RGB')
d=ImageDraw.Draw(A)
def bubble(box,lines,size):
    d.ellipse(box,fill='white',outline='black',width=5)
    f=F('Black',size); lh=int(size*1.25)
    cy=(box[1]+box[3])//2 - lh*len(lines)//2; cx=(box[0]+box[2])//2
    for i,l in enumerate(lines):
        tw=d.textlength(l,font=f); d.text((cx-tw/2,cy+i*lh),l,font=f,fill='black')
bubble((x0+5,0,1078,298),["내 비트코인?"],40)
bubble((x0-10,770,1078,1146),["원한다면 가져가라","찾아봐라!","110만 개 전부","거기 두고 왔다"],36)
def box(b,lines,size):
    f=F('ExtraBold',size); lh=int(size*1.3)
    y=b[1]+((b[3]-b[1])-lh*len(lines))//2
    for i,l in enumerate(lines):
        tw=d.textlength(l,font=f); d.text(((b[0]+b[2])/2-tw/2,y+i*lh),l,font=f,fill='black')
box((533,22,650,192),["2026년","겨울"],30)
box((25,760,320,1085),["그 한마디에","세상은","'대해킹 시대'를","맞이했다"],36)
d.ellipse((300,330,470,390),fill="white",outline="black",width=3)
f=F("Black",32);tw=d.textlength("와아아!",font=f);d.text((385-tw/2,340),"와아아!",font=f,fill=(190,20,30))
A.save('/tmp/op/s3.jpg',quality=92)
A.save('media/20261204-satoshi/cand/op_panel.jpg',quality=95)
C=Image.new('RGB',(1080,1350),(8,8,10))
P=A.resize((round(1080*980/A.height),980),Image.LANCZOS)
C.paste(P,((1080-P.width)//2,12))
C.save('media/20261204-satoshi/cand/cover_op.jpg',quality=95)
