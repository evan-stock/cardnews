from PIL import Image,ImageFilter
import sys
s=Image.open('media/20261230-isaacletter/cand/mascot.png').convert('RGB')
S=1.15; x0=600
c=s.crop((x0,0,x0+round(1080/S),935)).resize((1080,round(935*S)),Image.LANCZOS)
c=c.filter(ImageFilter.UnsharpMask(1.6,60,2))
im=Image.new('RGB',(1080,1350),(12,12,14))
m=Image.new('L',(1,c.height),255)
for y in range(c.height-230,c.height): m.putpixel((0,y),int(255*(c.height-y)/230))
im.paste(c,(0,0),m.resize(c.size)); im.save('media/20261230-isaacletter/cand/cover_bg.png')
