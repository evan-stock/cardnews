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

# --- 2차: 삭발식·우려 설명 장 ---
from PIL import ImageFont
F=lambda w,s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf",s)
INK,GR,YE,RED,LINE=(20,20,24),(105,108,116),(255,216,77),(226,32,32),(222,222,226)
# 성명 핵심만: 제목 + 5년짜리 정부 문단 + 마지막 문단
a=Image.open(C+"s1.png").crop((0,0,1470,410)); b=Image.open(C+"s2.png").crop((0,930,1470,1194)); c=Image.open(C+"s3.png").resize((1470,735)).crop((0,0,1470,330))
im=Image.new("RGB",(1470,410+264+330+60),(255,255,255)); y=0
d=ImageDraw.Draw(im)
for p in (a,b,c):
    im.paste(p,(0,y)); y+=p.height
    if p is not c:
        for i in (-1,0,1): d.ellipse((735+i*34-6,y+9,735+i*34+6,y+21),fill=(170,170,176))
        y+=30
im.save(C+"state.png")
# 계획안 찢는 위원장, 삭발식
Image.open(C+"tear.jpg").convert("RGB").crop((203,0,1100,632)).resize((1794,1264),Image.LANCZOS).save(C+"tear_c.png")
Image.open(C+"shave.jpg").convert("RGB").crop((183,82,1033,553)).resize((1700,942),Image.LANCZOS).save(C+"shave_c.png")
# 독립성 설명
im=Image.new("RGB",(1500,1230),(255,255,255)); d=ImageDraw.Draw(im)
rows=[("한국은행이 하는 일","기준금리를 정하고, 돈을 찍는다",None),
("그래서 필요한 것","정부가 돈 풀자고 해도 거절할 힘","그래야 물가를 지킨다. 이게 중앙은행 독립성"),
("그런데 정부가 본점까지 옮기면","금리도 정부 뜻대로? 의심 살 수 있다","한은을 믿는 건 정부와 떨어져 있기 때문")]
y=40; hs=[250,330,330]
for i,((k,t,s),h) in enumerate(zip(rows,hs)):
    hot=i==2
    d.rounded_rectangle((50,y,1450,y+h),30,fill=(255,247,214) if hot else (247,247,248),outline=RED if hot else LINE,width=6 if hot else 3)
    d.text((100,y+42),k,font=F("SemiBold",44),fill=RED if hot else GR)
    d.text((100,y+108),t,font=F("Black",68),fill=INK)
    if s: d.text((100,y+224),s,font=F("Medium",44),fill=(70,72,80))
    y+=h
    if i<2: d.polygon([(720,y+26),(780,y+26),(750,y+66)],fill=INK); y+=90
im.save(C+"g_indep.png")
# 우려 3가지 + 총재 사진
im=Image.new("RGB",(1500,1240),(255,255,255)); d=ImageDraw.Draw(im)
s=Image.open(C+"shin.png").convert("RGB").crop((300,0,1520,490)).resize((1500,602),Image.LANCZOS); im.paste(s,(0,0))
rows=[("대외 신뢰","국가 신인도에 부정적 영향","신현송 총재"),("위기 대응","환율·금리 대응 효율이 떨어진다","전직 금융통화위원들"),("비용","1조 원 안팎, 건물만 최소 8년","한국은행 추산")]
y=612
for i,(k,t,w) in enumerate(rows):
    if i: d.line((60,y,1440,y),fill=LINE,width=3)
    tw=d.textlength(k,font=F("Black",44)); d.rounded_rectangle((60,y+54,60+260,y+134),40,fill=INK); d.text((190,y+94),k,font=F("Black",44),fill=YE,anchor="mm")
    d.text((365,y+38),t,font=F("Black",64),fill=INK); d.text((365,y+126),w,font=F("Medium",40),fill=GR); y+=205
im.save(C+"g_worry.png")
