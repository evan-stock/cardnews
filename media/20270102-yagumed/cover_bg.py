"""표지 배경: 제미나이 화질 개선본에서 인물을 키워 자르고 누끼 + 그림자로 강조"""
from PIL import Image, ImageFilter, ImageEnhance
from rembg import remove, new_session
C="media/20270102-yagumed/cand/"
g=Image.open(C+"gem.png").convert("RGB")
# 인물을 키운 4:5 구간
w=1120; x,y=190,60
im=g.crop((x,y,x+w,y+w*5//4)).resize((1080,1350),Image.LANCZOS)
m=remove(im,session=new_session("isnet-general-use"),only_mask=True).convert("L")
m=m.point(lambda v:0 if v<40 else v).filter(ImageFilter.GaussianBlur(1))
m.save(C+"mask.png")
bg=ImageEnhance.Brightness(im).enhance(.72).filter(ImageFilter.GaussianBlur(2.2))
sh=Image.new("L",im.size); sh.paste(m.point(lambda v:int(v*.75)),(18,14)); sh=sh.filter(ImageFilter.GaussianBlur(22))
bg.paste((0,0,0),(0,0),sh); bg.paste(im,(0,0),m); bg.save(C+"cover_bg.png")
