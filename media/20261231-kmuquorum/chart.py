"""6장: 재석 인원 꺾은선(6번 흰 배경). 숫자는 매일신문 보도."""
import sys
sys.path.insert(0,"scripts")
from PIL import Image, ImageDraw
from xpost_cards import F
S=2; W,H=1000,700
im=Image.new("RGB",(W*S,H*S),(255,255,255)); d=ImageDraw.Draw(im)
INK=(24,24,28); GR=(140,142,148); YE=(255,216,77)
# (29일 14시부터 지난 시간, 인원)
P=[(5.97,2032),(6.93,2238),(7.33,1921),(10,654),(17.5,845),(18.5,560),(21,390)]
Q=[(29.5,383),(31,516),(33,824),(34,1021),(36,1329),(37,1520),(38,1802),(39,1942),(39.55,2054)]
X=lambda h:(80+(h-5)/(40.5-5)*850)*S
Y=lambda n:(585-n/2400*440)*S
def t(x,y,s,w,z,c=INK,a="mm"): d.text((x,y),s,font=F(w,z*S),fill=c,anchor=a)
t(50*S,48*S,"계명대 총회 자리를 지킨 인원","ExtraBold",36,INK,"lm")
d.line((60*S,Y(0),950*S,Y(0)),fill=(205,206,210),width=2*S)
x=60*S
while x<950*S: d.line((x,Y(2032),x+14*S,Y(2032)),fill=GR,width=2*S); x+=24*S
t(440*S,Y(2032)-22*S,"정족수 2,032명","SemiBold",24,GR)
def line(p,c):
    q=[(X(h),Y(n)) for h,n in p]; d.line(q,fill=c,width=8*S,joint="curve")
    for a,b in q: d.ellipse((a-8*S,b-8*S,a+8*S,b+8*S),fill=c)
line(P,(176,178,184))
x,y,x2,y2=X(21),Y(390),X(29.5),Y(383)
k=x+14*S
while k<x2-14*S: d.line((k,y,k+8*S,y),fill=(205,206,210),width=4*S); k+=18*S
t((x+x2)/2,y-26*S,"정회","SemiBold",24,GR)
def dot(h,n,r=15): d.ellipse((X(h)-r*S,Y(n)-r*S,X(h)+r*S,Y(n)+r*S),fill=YE,outline=INK,width=4*S)
t(X(6.93)+20*S,Y(2238)-22*S,"2,238명","ExtraBold",32,GR,"lm")
t(X(10)+4*S,Y(654)+34*S,"654명","ExtraBold",30,GR)
hx=X(29.5); k=Y(383)-24*S
while k>Y(2032)+34*S: d.line((hx,k,hx,k-14*S),fill=INK,width=6*S); k-=24*S
d.polygon([(hx-17*S,Y(2032)+32*S),(hx+17*S,Y(2032)+32*S),(hx,Y(2032)+4*S)],fill=INK)
dot(29.5,383)
t(X(29.5)+26*S,Y(383)+22*S,"383명","Black",42,INK,"lm")
t(hx+26*S,(Y(383)+Y(2032))/2,"1,649명","Black",50,INK,"lm"); t(hx+26*S,(Y(383)+Y(2032))/2+46*S,"더 와야 다시 시작","SemiBold",26,GR,"lm")
for h,s in ((7,"29일 밤"),(17.5,"30일 아침"),(29.5,"30일 저녁")): t(X(h),622*S,s,"SemiBold",25,GR)
im.resize((W,H),Image.LANCZOS).save("media/20261231-kmuquorum/cand/chart.png")
