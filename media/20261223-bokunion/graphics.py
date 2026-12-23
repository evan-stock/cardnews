"""20261223-bokunion 재료: 표지 배경, 성명문 캡처(빨간 밑줄), 사진 크롭. 저장소 루트에서 실행."""
from PIL import Image, ImageDraw
C="media/20261223-bokunion/cand/"
# 표지 배경: 22일 한은 로비 집회(연합). 폭에 맞춰 위부터 채우고 아래는 검정으로 페이드
a=Image.open(C+"rally.png").convert("RGB").crop((205,14,1125,896))
h=round(a.height*1080/a.width); a=a.resize((1080,h),Image.LANCZOS)
bg=Image.new("RGB",(1080,1350)); m=Image.new("L",(1,h),255)
for y in range(h-200,h): m.putpixel((0,y),int(255*(h-y)/200))
bg.paste(a,(0,0),m.resize((1080,h))); bg.save(C+"cover_bg.png")
# 성명문
p1=Image.open(C+"x_HaL8xAAaEAAM-t1.png").convert("RGB"); p2=Image.open(C+"x_HaL8xvTb0AEZyj_.png").convert("RGB")
def cut(p,box,out,lines=()):
    s=3; q=p.crop(box).resize(((box[2]-box[0])*s,(box[3]-box[1])*s),Image.LANCZOS); d=ImageDraw.Draw(q)
    for x0,x1,y in lines: d.line(((x0-box[0])*s,(y-box[1])*s,(x1-box[0])*s,(y-box[1])*s),fill=(226,32,32),width=7)
    q.save(C+out)
cut(p1,(75,85,565,375),"s1.png",[(216,543,216),(394,550,345),(88,140,370)]); cut(p1,(75,400,565,798),"s2.png",[(390,550,551),(88,163,576),(116,521,784)]); cut(p2,(60,220,560,470),"s3.png",[(360,460,320)])
Image.open(C+"gov.png").convert("RGB").crop((30,0,1381,690)).save(C+"gov_c.png")
Image.open(C+"shin.png").convert("RGB").crop((420,0,1535,735)).save(C+"shin_c.png")
Image.open(C+"pres.jpg").convert("RGB").crop((432,48,1018,352)).resize((1758,912),Image.LANCZOS).save(C+"pres_c.png")
