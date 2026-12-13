import sys
from PIL import Image, ImageFilter, ImageEnhance
from rembg import remove, new_session
B='media/20261213-kwak/cand/'
im=Image.open(B+'f031.jpg').convert('RGB')
# face center x~? find by crop around 1200
cx=int(sys.argv[1]) if len(sys.argv)>1 else 1200
w=864; x0=max(0,min(1920-w,cx-w//2))
crop=im.crop((x0,0,x0+w,1080)).resize((1080,1350),Image.LANCZOS)
sess=new_session('u2net_human_seg')
cut=remove(crop,session=sess)
a=cut.split()[3].filter(ImageFilter.GaussianBlur(1.2))
cut.putalpha(a)
bg=ImageEnhance.Brightness(crop.filter(ImageFilter.GaussianBlur(6))).enhance(0.55)
ZM=1.0
pw,ph=int(1080*ZM),int(1350*ZM)
p=cut.resize((pw,ph),Image.LANCZOS)
ox=0; oy=0
sh=Image.new('RGBA',(1080,1350),(0,0,0,0))
sa=p.split()[3].point(lambda v:int(v*0.75))
shadow=Image.new('RGBA',p.size,(0,0,0,255)); shadow.putalpha(sa)
sh.paste(shadow,(ox+18,oy+14),shadow)
sh=sh.filter(ImageFilter.GaussianBlur(22))
out=bg.convert('RGBA'); out.alpha_composite(sh); out.alpha_composite(p,(ox,oy))
out.convert('RGB').save(B+'cover.jpg',quality=94)
