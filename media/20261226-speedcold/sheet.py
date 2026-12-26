from PIL import Image
I="media/20261226-speedcold/";s=Image.new("RGB",(5*440,2*550),(60,60,60))
for i in range(9):
    im=Image.open(I+("cand/p2.jpg" if i==1 else f"{i+1:02d}.jpg")).resize((430,538));s.paste(im,(i%5*440+5,i//5*550+6))
s.save(I+"all.jpg",quality=90)
