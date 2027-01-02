import json,subprocess
from PIL import Image
D='media/20270102-pincode/'
L=lambda i:Image.open(f'{D}cand/{i}.webp').convert('RGB')
def dark_rows(im):
    g=im.convert('L').point(lambda v:255 if v<190 else 0); return g
def lines(im,x0=0):
    g=dark_rows(im); w,h=g.size; px=g.resize((1,h),Image.BOX).load(); out=[];s=None
    for y in range(h+1):
        on=y<h and px[0,y]>0
        if on and s is None:s=y
        if not on and s is not None:
            if out and s-out[-1][1]<5: out[-1][1]=y
            else: out.append([s,y])
            s=None
    return out
def stack(ims,w,gap=14,pad=34):
    c=Image.new('RGB',(w+2*pad,sum(i.height for i in ims)+gap*(len(ims)-1)+2*pad),'white');y=pad
    for i in ims:c.paste(i,(pad,y));y+=i.height+gap
    return c
def wrapstrip(im,y0,y1,maxw):
    """원본 글자 그림을 낱말 사이에서만 잘라 줄바꿈"""
    s=im.crop((0,y0-3,im.width,y1+3));g=dark_rows(s).crop((0,2,s.width,s.height-2))
    col=g.resize((s.width,1),Image.BOX).load();xs=[x for x in range(s.width) if col[x,0]>0]
    words=[];a=p=xs[0]
    for x in xs[1:]:
        if x-p>6: words.append((a,p+1));a=x
        p=x
    words.append((a,p+1)); rows=[];cur=[words[0][0],words[0][1]]
    for a,b in words[1:]:
        if b-cur[0]>maxw: rows.append(cur);cur=[a,b]
        else: cur[1]=b
    rows.append(cur)
    return [s.crop((a-1,0,b+1,s.height)) for a,b in rows]
W=lambda w,h:Image.new('RGB',(w,h),'white')
# 2 기사 앱, 3 손님 화면: 글쓴이 줄 빼고
a=L(1); a.paste(a.getpixel((70,160)),(60,128,1010,147))  # 원본에서 반쯤 잘린 글자 줄 지움
Z=lambda i,k:i.resize((round(i.width*k),round(i.height*k)),Image.LANCZOS)
stack([Z(a.crop((8,10,600,45)),1.5),W(10,2),a.crop((8,128,1022,560)),Z(a.crop((8,600,300,672)),1.6)],1014,18).save(D+'cand/c2.png')
b=L(2); stack([Z(b.crop((8,18,500,48)),1.6),b.crop((8,150,1060,470))],1052,22).save(D+'cand/c3.png')
# 4 썰: 제목 + 본문
s=L(4); body=s.crop((0,640,700,917)); o4=[s.crop((6,10,300,42)),W(5,6)]
for y0,y1 in lines(body):
    if y1-y0>8: o4+=wrapstrip(body,y0,y1,470)+[W(5,10)]
stack(o4[:-1],490,7,28).save(D+'cand/c4.png')
# 5 고객센터
q=L(5); ls=lines(q); out=[]
def tight(y0,y1):
    r=q.crop((0,y0-3,q.width,y1+3)); b=dark_rows(r).getbbox(); return r.crop((b[0],0,b[2]+1,r.height))
paras=[]
for k,(y0,y1) in enumerate(ls):
    if k and y0-ls[k-1][1]<20: paras[-1].append((y0,y1))
    else: paras.append([(y0,y1)])
for n,pa in enumerate(paras):
    if n: out.append(W(5,16))
    ts=[tight(*r) for r in pa]; im=W(sum(t.width+1 for t in ts)+4,ts[0].height+6); x=2
    for t in ts: im.paste(t,(x,3)); x+=t.width+1  # 원본이 낱말 중간에서 넘긴 줄을 이어 붙임
    out+=wrapstrip(im,6,im.height-6,600)
stack(out,612,6,26).save(D+'cand/c5.png')
# 6 굴욕 후기: 광고 빼고
t=L(7); print(t.size); stack([t.crop((16,12,500,46)),t.crop((12,464,480,612))],480,22).save(D+'cand/c6.png')
ims=[Image.open(D+f'cand/c{i}.png') for i in range(2,7)]
c=Image.new('RGB',(1120,sum(i.height+12 for i in ims)),'red');y=0
for i in ims:c.paste(i,(0,y));y+=i.height+12
c.save('/tmp/fm/chk.png')
