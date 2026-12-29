from PIL import Image, ImageFilter, ImageDraw
C="media/20261229-skydivestar/cand/"; S="/mnt/project-files/cardnews/20261229-skydivestar/src/"
a=Image.open(S+"p1.webp").convert("RGB")
c=a.crop((1090,135,1280,285)).filter(ImageFilter.GaussianBlur(7)); a.paste(c,(1090,135))
a.crop((150,50,1180,720)).save(C+"set.png")
g=Image.open(S+"p3.webp").convert("RGB").crop((6,24,634,238)); b=Image.open(S+"p4.webp").convert("RGB").crop((8,14,628,330))
w=1000; g=g.resize((w,round(g.height*w/g.width)),Image.LANCZOS); b=b.resize((w,round(b.height*w/b.width)),Image.LANCZOS)
o=Image.new("RGB",(w,g.height+14+b.height),(247,246,242)); o.paste(g,(0,0)); o.paste(b,(0,g.height+14)); o.save(C+"bing.png"); print(o.size)
