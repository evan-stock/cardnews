from PIL import Image, ImageFilter, ImageEnhance
from rembg import remove, new_session
B='media/20261213-kwak/cand/'
im=Image.open(B+'f_wide.jpg').convert('RGB')
cx=1020; w=864; x0=cx-w//2
crop=im.crop((x0,0,x0+w,1080)).resize((1080,1350),Image.LANCZOS)
crop=ImageEnhance.Sharpness(crop).enhance(1.3)
m=remove(crop,session=new_session('isnet-general-use'),only_mask=True)
m=m.filter(ImageFilter.GaussianBlur(1.5))
m.save(B+'mask_wide.png')
bg=ImageEnhance.Brightness(crop).enhance(0.72)
person=crop.copy(); person.putalpha(m)
sa=m.point(lambda v:int(v*0.75))
sh=Image.new('RGBA',(1080,1350),(0,0,0,0)); blk=Image.new('RGBA',(1080,1350),(0,0,0,255)); blk.putalpha(sa)
sh.paste(blk,(18,14),blk); sh=sh.filter(ImageFilter.GaussianBlur(22))
out=bg.convert('RGBA'); out.alpha_composite(sh); out.alpha_composite(person)
out.convert('RGB').save(B+'cover.jpg',quality=95)
