from PIL import Image, ImageFilter, ImageDraw
C="media/20261229-skydivestar/cand/"; S="/mnt/project-files/cardnews/20261229-skydivestar/src/"
a=Image.open(S+"p1.webp").convert("RGB")
c=a.crop((1090,135,1280,285)).filter(ImageFilter.GaussianBlur(7)); a.paste(c,(1090,135))
a.crop((150,50,1180,720)).save(C+"set.png")
