"""연도별 초과 집행액 막대(감사원 감사보고서 표 8). 저장소 맨 위에서 실행."""
from PIL import Image, ImageDraw, ImageFont
V=[117,172,292,475,703,934,1179,1320]; W,H=1720,1240
F=lambda w,s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf",s)
im=Image.new("RGB",(W,H),(22,23,26)); d=ImageDraw.Draw(im)
d.text((W/2,64),"건보공단 인건비 초과 집행액",font=F("SemiBold",60),fill=(235,236,240),anchor="mt")
d.text((W/2,148),"단위: 억 원",font=F("Medium",40),fill=(150,156,164),anchor="mt")
x0,bw,gap,base=90,150,48,1090
for i,v in enumerate(V):
    x=x0+i*(bw+gap); h=round(v/1320*730); last=i==len(V)-1
    d.rounded_rectangle((x,base-h,x+bw,base),12,fill=(255,216,77) if last else (112,117,126),corners=(True,True,False,False))
    d.text((x+bw/2,base-h-16),f"{v:,}",font=F("Black",60 if last else 48),fill=(255,216,77) if last else (235,236,240),anchor="mb")
    d.text((x+bw/2,base+28),str(2016+i),font=F("SemiBold",42),fill=(190,194,200),anchor="mt")
d.line((60,base,W-60,base),fill=(80,84,92),width=3)
im.save("media/20261230-nhis/cand/p_chart.png")
