"""20261231-kmumbc 안쪽 장. 저장소 맨 위에서 python media/20261231-kmumbc/build.py"""
import json, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D="media/20261231-kmumbc/"; C=D+"cand/"; R=(226,32,32); INK=(20,20,24); GR=(130,132,138); YE=(255,216,77)
F=lambda w,z: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf",z)
op=lambda n: Image.open(C+n).convert("RGB")
# 2장: 넓은 총회 화면(두 조각 이어 붙임, 방송 로고·정족수판 아래만)
l,r=op("wl.png"),op("wr.png").resize((1036,1166)); w=Image.new("RGB",(2072,1166)); w.paste(l,(0,0)); w.paste(r,(1036,0))
# 커서 지우기: 같은 장면(f1_5)으로 가운데를 덮음 (화면좌표 286~1020 → 2072폭)
f=op("f1_5.png"); s=2072/1306; f=f.resize((round(734*s),round(735*s)),Image.LANCZOS); w.paste(f.crop((0,0,f.width,1166)),(round(286*s),0))
w.crop((330,400,1730,1130)).save(C+"p2.png")
def sub(img,lines,out):   # 장면 위 말자막(ExtraBold, 검은 외곽선)
    im=img.resize((1600,round(img.height*1600/img.width)),Image.LANCZOS).convert("RGBA"); W,H=im.size
    g=Image.new("L",(1,H),0)
    for y in range(int(H*.55),H): g.putpixel((0,y),int(170*(y-H*.55)/(H*.45)))
    im=Image.alpha_composite(im,Image.merge("RGBA",[Image.new("L",(W,H),0)]*3+[g.resize((W,H))])); d=ImageDraw.Draw(im); ft=F("ExtraBold",84)
    for i,t in enumerate(lines):
        y=H-62-(len(lines)-1-i)*112; segs=[(x,k%2) for k,x in enumerate(t.split("'")) if x]; x=(W-sum(d.textlength(a,font=ft) for a,_ in segs))/2
        for a,h in segs: d.text((x,y),a,font=ft,fill=YE if h else (255,255,255),stroke_width=6,stroke_fill=(0,0,0),anchor="ls"); x+=d.textlength(a,font=ft)
    im.convert("RGB").save(C+out)
sub(op("f66.png").crop((170,232,1010,790)),["어쩌다가 입에 '자물쇠'를","차신 겁니까?"],"p4.png")
sub(op("f90.png").crop((250,300,870,790)),["'공영방송 이름표'부터","떼십시오"],"p7.png")
# 3장: 9번 대 0번
g=Image.new("RGB",(1500,1010),(255,255,255)); d=ImageDraw.Draw(g)
d.text((90,70),"뉴스데스크 클로징 앵커 논평",font=F("Black",64),fill=INK)
for y,a,b,v,hi in ((230,"계엄 직후 열흘","2024.12.4~13",9,0),(610,"대법원장 탄핵안 통과 뒤 열흘","2026.12.10~19",0,1)):
    d.text((90,y),a,font=F("ExtraBold",52),fill=INK); d.text((90+d.textlength(a,font=F("ExtraBold",52))+24,y+12),b,font=F("Medium",38),fill=GR)
    for i in range(10):
        x=90+i*103; on=i<v
        d.rounded_rectangle((x,y+100,x+86,y+270),14,fill=(70,72,80) if on else (255,255,255),outline=None if on else (205,205,210),width=4)
    d.text((1410,y+186),f"{v}번",font=F("Black",150),fill=R if hi else INK,anchor="rm")
g.save(C+"p3.png")
# 5·6장: 기사 제목 + 문단(빨간 밑줄)
def art(n,box,ul,out):
    a=op(n); d=ImageDraw.Draw(a)
    for x0,x1,y in ul: d.rectangle((x0,y,x1,y+5),fill=R)
    a.crop(box).save(C+out)
art("art_mt.png",(30,40,1130,770),[(348,1084,546)],"p5.png")
art("art_hr.png",(30,40,1230,440),[(412,866,398)],"p6.png")
L=[("p2","화면: 계명대 교육방송국 KMBS 생중계(2026.12.29)","12월 29일 계명대, 대법원장 탄핵 규탄 학생총회","철학과 25학번이 마이크 잡고\n'MBC'를 콕 집어 불렀다"),
("p3","자료: 아주경제(2026.12.21) 보도","학생이 댄 숫자를 보도로 확인해 보니","그땐 열흘에 '9번'이던 논평\n이번엔 '단 한 번'도 없음"),
("p4","화면: 계명대 교육방송국 KMBS 생중계(2026.12.29)","숫자를 댄 그는 곧바로 MBC에 물었다","“혹시 '외압'이 있었습니까?”\n대놓고 던진 돌직구"),
("p5","미디어오늘(2026.12.5) 기사 화면","그런데 탄핵안 통과 엿새 전만 해도","판사들에겐 왜 '침묵'했냐고\n꾸짖던 MBC 앵커"),
("p6","헤럴드경제(2026.12.21) 기사 화면","그리고 탄핵안 통과 뒤인 12월 19일에는","'MBC 아나운서'까지\n자기 회사에 한마디 했다"),
("p7","화면: 계명대 교육방송국 KMBS 생중계(2026.12.29)","학생은 이 일까지 꺼내며 못을 박았다","“정권이 바뀌면\n'기준' 바뀝니까?”")]
sp=[dict(theme="light",kind="single",fit="contain",box_w=1000,cap_max_h=880,sub_pos="below",box_bg=[255,255,255],cap=C+c+".png",src=s,sub=b,title=t,out=f"{D}{i:02d}.jpg") for i,(c,s,b,t) in enumerate(L,2)]
json.dump(sp,open(D+"spec_light.json","w"),ensure_ascii=False,indent=1)
json.dump([dict(out=D+"08.jpg",sub="누리꾼 반응",title="",note="KNN 유튜브 영상 댓글(2026.12.31)",items=["mbc 입에 자물쇄 채우고 모른척","자물쇠채운사람이많네","계명대 학생..멋지다! 팩폭!","똑똑한 계명대 학생들 목소리 내주셔서 감사합니다","와따마 십년묵은 체증이 내려 간다.속이 시원하다."])],open(D+"react.json","w"),ensure_ascii=False,indent=1)
subprocess.run(["python3","scripts/video_cap_card.py",D+"spec_light.json"],check=True)
subprocess.run(["python3","scripts/react_light.py",D+"react.json"],check=True)
