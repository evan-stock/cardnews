from PIL import Image, ImageDraw
C="media/20261226-wangdan/cand/"
RED=(226,32,32)
im=Image.open(C+"x2.png").convert("RGB")
# 머리(이름) + 마지막 두 문단만
top=im.crop((0,0,1148,100)); bot=im.crop((0,845,1148,1056))
o=Image.new("RGB",(1148,100+20+bot.height),(0,0,0)); o.paste(top,(0,0)); o.paste(bot,(0,120))
d=ImageDraw.Draw(o); d.line((30,120+1037-845,868,120+1037-845),fill=RED,width=5); o.save(C+"x2_cut.png")
im=Image.open(C+"fb1.png").convert("RGB")
top=im.crop((0,0,1280,175)); bot=im.crop((0,560,1280,765))
o=Image.new("RGB",(1280,175+bot.height+15),(255,255,255)); o.paste(top,(0,0)); o.paste(bot,(0,175)); o.save(C+"fb1_cut.png")
