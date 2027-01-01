from PIL import Image
D="media/20270101-winterroot/"
im=Image.open(D+"01.jpg").convert("RGBA"); c=Image.open(D+"cand/card.png"); x,y=map(int,open(D+"cand/card_xy.txt").read().split())
im.alpha_composite(c,(x,y)); im.convert("RGB").save(D+"01.jpg",quality=94)
