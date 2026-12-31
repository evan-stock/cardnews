from PIL import Image, ImageFilter, ImageDraw, ImageEnhance
from rembg import remove, new_session
import os
C="media/20261231-humanorigin/cand/"; W,H=1080,1350
s=new_session("isnet-general-use")
for n in ("pinker","skull"):
    if not os.path.exists(C+n+"_cut.png"): remove(Image.open(C+n+".jpg").convert("RGB"),session=s,post_process_mask=False).save(C+n+"_cut.png")
def fit(im,cx=0.475):
    k=H/im.height; im=im.resize((round(im.width*k),H),Image.LANCZOS); x=int(im.width*cx-W/2-20); return im.crop((x,0,x+W,H))
bg=fit(Image.open(C+"pinker.jpg").convert("RGB")); p=fit(Image.open(C+"pinker_cut.png"))
bg=ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(3))).enhance(.62).convert("RGBA")
sk=Image.open(C+"skull_cut.png"); sk=sk.crop(sk.getbbox()); w=620; sk=sk.resize((w,round(sk.height*w/sk.width)),Image.LANCZOS)
r,g,b,a=sk.split(); sk=ImageEnhance.Brightness(Image.merge("RGB",(r,g,b))).enhance(.8).convert("RGBA"); sk.putalpha(a)
bg.alpha_composite(sk,(W-w+95,40))
al=p.getchannel("A").filter(ImageFilter.GaussianBlur(1)); p.putalpha(al)
sh=Image.new("RGBA",(W,H),(0,0,0,0)); m=Image.new("L",(W,H),0); m.paste(al.point(lambda v:int(v*.75)),(18,14)); sh.putalpha(m.filter(ImageFilter.GaussianBlur(22)))
bg.alpha_composite(sh)
o=fit(Image.open(C+"pinker.jpg").convert("RGB")).convert("RGBA")  # 누끼에서 빠진 오른쪽 소매는 원본으로 채운다
mk=Image.new("L",(W,H),0); ImageDraw.Draw(mk).rectangle((790,790,W,H),fill=255); bg.paste(o,(0,0),mk.filter(ImageFilter.GaussianBlur(25)))
bg.alpha_composite(p); bg.convert("RGB").save(C+"cover_bg.png")
