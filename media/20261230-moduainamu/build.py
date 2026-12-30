"""20261230-moduainamu 안쪽 장 재료·원고. 저장소 맨 위에서 python media/20261230-moduainamu/build.py"""
import json, subprocess
from PIL import Image, ImageDraw
D="media/20261230-moduainamu/"; C=D+"cand/"; R=(226,32,32)
def op(n): return Image.open(C+n).convert("RGB")
# 2장 출시 행사
g=op("grp.jpg"); g.crop((0,280,5000,2810)).resize((2000,1012),Image.LANCZOS).save(C+"p2.png")
# 3장 답변 화면 + 출처 칸 확대
w=op("wolyo.png"); base=w.crop((0,0,1562,724)).resize((2000,927),Image.LANCZOS)
z=w.crop((1176,84,1500,164)).resize((1620,400),Image.LANCZOS)
im=Image.new("RGB",(2000,927+400+70),(17,17,18)); im.paste(base,(0,0)); d=ImageDraw.Draw(im)
zx,zy=190,945; im.paste(z,(zx,zy)); d.rectangle((zx-5,zy-5,zx+1624,zy+404),outline=R,width=10)
d.rectangle((zx+24*5,zy+36*5+4,zx+150*5,zy+36*5+14),fill=R)
im.save(C+"p3.png")
# 4장 기사 문단(제목 + SKT 답변)
p=op("art.png"); k=4; d=ImageDraw.Draw(p)
UL=[[236, 1580, 173.609375, 21], [15, 1608.078125, 392.109375, 21], [15, 1636.15625, 17.703125, 21]]; E=[15, 1720.390625, 22.59375, 21]; y0=1461.6875
for x,yy,ww,h in UL: d.rectangle((x*k,(yy+h-y0)*k+2,(x+ww)*k,(yy+h-y0)*k+10),fill=R)
d.rectangle(((E[0]+E[2])*k+4,(E[1]-y0)*k-4,p.width,p.height),fill=(255,255,255))
o=Image.new("RGB",(p.width+20,p.height+70),(255,255,255)); o.paste(p,(10,40)); o.save(C+"p4.png")
# 5장 나무위키 대문: 이름 줄 + 안내문
n=op("namu.png"); t=n.crop((20,22,420,140)); q=n.crop((440,262,1130,458))
bg=n.getpixel((800,150)); W=690; o=Image.new("RGB",(W+60,118+196+70),bg); o.paste(t,(20,20)); o.paste(q,(30,150))
d=ImageDraw.Draw(o); d.rectangle((30+555-440,150+446-262,30+1012-440,150+449-262),fill=R)
o.resize((o.width*3,o.height*3),Image.LANCZOS).save(C+"p5.png")
# 6장 개인정보위 / 7장 김장겸 (워터마크 줄 잘라냄)
op("pipc.jpg").crop((0,0,1200,715)).save(C+"p6.png")
op("kim1.jpg").crop((0,20,1200,705)).save(C+"p7.png")
L=[("p2","사진: 뉴스1(2026.12.14 출시 행사)","12월 15일 문을 연 전 국민 무료 AI 서비스","내년 예산만 '2,500억'\n정부가 미는 모두의 AI"),
("p3","월요신문(2026.12.15) 답변 화면 캡처","출시 첫날, 기자가 “모두의 AI는 뭐야?” 묻자","출처 맨 위에 뜬 건\n정부 문서 아닌 '나무위키'"),
("p4","조선일보(2026.12.30) 기사 화면","SKT가 국회에 낸 ‘에이닷올’ 답변 기준을 보니","정확한 문서보다\n'인기 많은 문서'가 먼저였다"),
("p5","나무위키 대문(2026.12.30)","그런데 정작 나무위키는 대문에서","누구나 고칠 수 있어서\n'검증 안 된 글' 있다고 인정"),
("p6","사진: 연합뉴스(2026.12.23 개인정보위 전체회의)","게다가 2025년 정부가 경찰에 고발한 곳","자료 내라는 요구를\n'9번 모두' 거부한 나무위키"),
("p7","사진: 연합뉴스(2025.10.24 김장겸 의원)","국민의힘 김장겸 의원은 “막대한 국민 혈세”로","“'허위 정보 확성기'를\n만든 셈”이라고 직격")]
sp=[]
for i,(c,src,sub,t) in enumerate(L,2):
    sp.append(dict(theme="light",kind="single",fit="contain",box_w=1000,cap_max_h=880,sub_pos="below",box_bg=[255,255,255],cap=C+c+".png",src=src,sub=sub,title=t,out=f"{D}{i:02d}.jpg"))
sp[-1]["body"]="SKT는 “서비스 수정 검토에 착수하겠다”고 답했습니다."
json.dump(sp,open(D+"spec_light.json","w"),ensure_ascii=False,indent=1)
json.dump([dict(out=D+"08.jpg",sub="누리꾼 반응",title="",note="온라인 커뮤니티 반응(2026.12.30)",items=["개 쪽팔린다 진짜 ㅋㅋㅋ","모두의 세금 ㄲ ㅓ 억","나무위키 차단한다 뭐한다 하는거 아니었나?","돈을 그렇게 처박아놓고 그 결과물이 맞음?"])],open(D+"react.json","w"),ensure_ascii=False,indent=1)
subprocess.run(["python3","scripts/video_cap_card.py",D+"spec_light.json"],check=True)
subprocess.run(["python3","scripts/react_light.py",D+"react.json"],check=True)
S=Image.new("RGB",(4*540,2*675))
for i in range(8): S.paste(Image.open(f"{D}{i+1:02d}.jpg").convert("RGB").resize((540,675)),(i%4*540,i//4*675))
S.save(D+"all.jpg",quality=90)
