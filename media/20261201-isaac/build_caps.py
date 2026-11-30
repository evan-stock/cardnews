from PIL import Image, ImageFilter
im=Image.open('yt_page.jpg').convert('RGB')
S='/tmp/claude-0/-home-claude/eebb6acf-c780-58aa-9d91-00ab800f3004/scratchpad/isaac/'
def pix(c,box):
    r=c.crop(box); w,h=r.size
    r=r.resize((max(1,w//14),max(1,h//14)),Image.BILINEAR).resize((w,h),Image.NEAREST); c.paste(r,box)
def block(y0,y1,mask=True,x1=1500):
    c=im.crop((0,y0,x1,y1)).copy()
    if mask:
        pix(c,(0,0,125,min(110,y1-y0)))     # avatar
        pix(c,(130,0,470,48))               # 아이디
    return c
import numpy as np
def trim(b):
    a=np.asarray(b.convert('L'))<200; cols=np.where(a.any(0))[0]
    return b.crop((0,0,min(b.width,cols.max()+30),b.height))
def stack(blocks,name,pad=40,gap=36):
    blocks=[trim(b) for b in blocks]
    w=max(b.width for b in blocks)+pad*2; h=sum(b.height for b in blocks)+gap*(len(blocks)-1)+pad*2
    o=Image.new('RGB',(w,h),'white'); y=pad
    for b in blocks: o.paste(b,(pad,y)); y+=b.height+gap
    o.save(name,quality=92); print(name,o.size)
stack([im.crop((0,975,1500,1226))],'c_title.jpg')
stack([block(1620,1800),block(1930,2090)],'c_cm1.jpg')
stack([block(2505,2680,mask=False)],'c_workman.jpg')
stack([block(2205,2385),block(2800,2965),block(3400,3640)],'c_cm2.jpg')
stack([block(6650,6805)],'c_ai.jpg')
stack([block(4940,5140),block(6088,6283)],'c_ad.jpg')
# 2차: 긴 한 줄 댓글은 단어 사이에서 두 줄로 접는다, 제목 캡처는 좋아요 버튼 앞까지
stack([im.crop((0,975,880,1226))],'c_title.jpg')
y0=6650; blk=block(y0,6805); W=blk.width
line=blk.crop((0,46,W,96)); rest=blk.crop((0,96,W,155))
p1=line.crop((0,0,753,50)); p2=line.crop((753,0,W,50))
o=Image.new('RGB',(W,48+50+50+59),'white'); o.paste(blk.crop((0,0,W,46)),(0,0)); o.paste(p1,(0,46)); o.paste(p2,(137,96)); o.paste(rest,(0,146))
stack([o],'c_ai.jpg')
stack([block(6088,6283)],'c_ad.jpg')
