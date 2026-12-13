import cv2, numpy as np
from PIL import Image, ImageFilter, ImageEnhance
from rembg import remove, new_session
B='media/20261213-kwak/cand/'
im=cv2.imread(B+'cover_gemini.png')
h,w=im.shape[:2]
# remove gemini sparkle bottom-right
mk=np.zeros((h,w),np.uint8); cv2.rectangle(mk,(int(w*0.905),int(h*0.905)),(int(w*0.965),int(h*0.965)),255,-1)
im=cv2.inpaint(im,mk,8,cv2.INPAINT_TELEA)
im=cv2.resize(im,(1080,1350),interpolation=cv2.INTER_AREA)
img=Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGB))
cut=remove(img,session=new_session('isnet-general-use'))
m=cut.split()[3].filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.2))
mb=np.array(m.point(lambda v:255 if v>20 else 0)); mb=cv2.dilate(mb,np.ones((25,25),np.uint8))
small=cv2.resize(im,(540,675)); ms=cv2.resize(mb,(540,675))
bg=cv2.inpaint(small,ms,12,cv2.INPAINT_TELEA); bg=cv2.resize(bg,(1080,1350))
bgi=Image.fromarray(cv2.cvtColor(bg,cv2.COLOR_BGR2RGB)).filter(ImageFilter.GaussianBlur(8))
bgi=ImageEnhance.Brightness(bgi).enhance(0.5)
person=img.copy(); person.putalpha(m)
blk=Image.new('RGBA',(1080,1350),(0,0,0,255)); blk.putalpha(m.point(lambda v:int(v*0.8)))
sh=Image.new('RGBA',(1080,1350),(0,0,0,0)); sh.paste(blk,(18,14),blk); sh=sh.filter(ImageFilter.GaussianBlur(22))
out=bgi.convert('RGBA'); out.alpha_composite(sh); out.alpha_composite(person)
out.convert('RGB').save(B+'cover.jpg',quality=95)
