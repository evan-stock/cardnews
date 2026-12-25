"""2탄 표지 배경: 제미나이 AI 사진 + 패딩 경북대 마크 + 아버지 점퍼 인쇄(1탄 jacket_print 방식). 결과 cand/cover_bg2.jpg"""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D='media/20261225-knudrip/cand/'
im=Image.open(D+'cover_ai.jpg').convert('RGB'); assert im.size==(2160,2700)
S=2160/820  # 화면 원본 좌표 → 2160 폭
pt=lambda x,y:(round((x-45)*S),round((y-95)*S))
def ink(im,layer,alpha,box,ref_pct=70,lo=.55,hi=1.15,op=.95):
    """옷 명암을 곱해 얹기"""
    c=im.crop(box); b=np.asarray(c,float); lum=np.asarray(c.convert('L').filter(ImageFilter.GaussianBlur(9)),float)
    sh=np.clip((lum/np.percentile(lum,ref_pct))**.8,lo,hi)[...,None]
    a=np.asarray(alpha.filter(ImageFilter.GaussianBlur(1.3)),float)[...,None]/255*op
    o=b*(1-a)+np.clip(np.asarray(layer,float)*sh+np.random.default_rng(3).normal(0,3,b.shape),0,245)*a
    im.paste(Image.fromarray(np.clip(o,0,255).astype('uint8')),box[:2])
# 패딩 가슴 마크(빨간 원형 패치)
e=Image.open(D+'reverse.jpg').convert('RGB').crop((178,478,920,1222)); w=290
e=e.resize((w,w),Image.LANCZOS); m=Image.new('L',(w*4,w*4),0); ImageDraw.Draw(m).ellipse((8,8,w*4-8,w*4-8),fill=255); m=m.resize((w,w),Image.LANCZOS)
e=e.rotate(3,resample=Image.BICUBIC,fillcolor=(210,30,40)); x,y=pt(520,585); box=(x-w//2,y-w//2,x-w//2+w,y-w//2+w)
ink(im,Image.fromarray((np.asarray(e)*.86).astype('uint8')),m,box,lo=.75,hi=1.08)
# 점퍼 인쇄
f=ImageFont.truetype('assets/fonts/Pretendard-Black.otf',46); W,H=230,110
t=Image.new('L',(W,H),0); ImageDraw.Draw(t).text((W/2,H/2),'국민의힘',font=f,fill=255,anchor='mm'); t=t.rotate(4,resample=Image.BICUBIC)
x,y=pt(284,497); box=(x-W//2,y-H//2,x-W//2+W,y-H//2+H); ink(im,Image.new('RGB',(W,H),(226,220,220)),t,box)
im.save(D+'cover_bg2.jpg',quality=94)
