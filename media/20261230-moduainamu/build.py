"""20261230-moduainamu 안쪽 장 재료·원고. 저장소 맨 위에서 python media/20261230-moduainamu/build.py"""
import json, subprocess
from PIL import Image, ImageDraw
D="media/20261230-moduainamu/"; C=D+"cand/"; R=(226,32,32)
def op(n): return Image.open(C+n).convert("RGB")
# 2장 출시 행사
g=op("grp.jpg"); g.crop((0,280,5000,2810)).resize((2000,1012),Image.LANCZOS).save(C+"p2.png")
# 3장 답변 화면 + 출처 칸 확대
w=op("adot_full.png"); base=w.resize((2000,860),Image.LANCZOS)  # 12.31 11:44 크롬 직접 캡처
z=op("adot_src.png").crop((0,0,652,196)).resize((1500,451),Image.LANCZOS)
im=Image.new("RGB",(2000,860+451+75),(17,17,18)); im.paste(base,(0,0)); d=ImageDraw.Draw(im)
zx,zy=250,895; im.paste(z,(zx,zy)); d.rectangle((zx-5,zy-5,zx+1504,zy+455),outline=R,width=10)
d.rectangle((zx+68*2.3,zy+132*2.3,zx+188*2.3,zy+132*2.3+9),fill=R)
im.save(C+"p3.png")
# 4장 기사 문단(제목 + SKT 답변)
# cand/p4.png 은 완성된 캡처(원본 art.png 는 지움)
# 5장 김장겸 (워터마크 줄 잘라냄)
op("kim1.jpg").crop((0,20,1200,705)).save(C+"p7.png")
# 반크 제공 답변 화면 두 장(빨간 밑줄) + 오류 수 비교 그래프
def cap(n,o,box,x0,x1):  # 전체 화면 + 아래에 핵심 줄 확대(빨간 상자)
    a=op(n); z=a.crop(box); a=a.resize((2000,round(a.height*2000/a.width)),Image.LANCZOS)
    k=1860/z.width; z=z.resize((1860,round(z.height*k)),Image.LANCZOS)
    im=Image.new("RGB",(2060,a.height+z.height+190),(255,255,255)); im.paste(a,(30,40)); y=a.height+90; im.paste(z,(100,y+22))
    d=ImageDraw.Draw(im); d.rectangle((70,y,1990,y+z.height+44),outline=R,width=8)
    d.rectangle((100+(x0-box[0])*k,y+22+z.height-4,100+(x1-box[0])*k,y+22+z.height+6),fill=R); im.save(C+o)
cap("s2.png","p_sea.png",(14,148,545,174),203,440); cap("v3.jpg","p_kim.png",(20,128,669,154),114,238)
from PIL import ImageFont
F=lambda w,z: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf",z)
g=Image.new("RGB",(1500,900),(255,255,255)); d=ImageDraw.Draw(g); INK=(20,20,24); GR=(130,132,138)
d.text((90,70),"답변 90개 중 오류가 있는 답변",font=F("Black",60),fill=INK)
d.text((90,155),"한국 관련 30문항 × 에이닷올·이음큐브·톡톡박사",font=F("SemiBold",42),fill=GR)
for y,lab,v,hi in ((290,"1차",53,0),(560,"2차",61,1)):
    d.text((90,y+105),lab,font=F("ExtraBold",64),fill=INK,anchor="lm")
    d.rounded_rectangle((250,y,250+1150,y+210),20,fill=(238,238,240)); d.rounded_rectangle((250,y,250+1150*v/90,y+210),20,fill=(255,216,77) if hi else (205,205,210))
    d.text((290,y+105),f"{v}개",font=F("Black",120 if hi else 96),fill=INK,anchor="lm")
g.save(C+"p_num.png")
L=[("p2","사진: 뉴스1(2026.12.14 출시 행사)","12월 15일 문을 연 전 국민 무료 AI 서비스","내년 예산만 '2,500억'\n정부가 미는 모두의 AI"),
("p3","에이닷올 답변 화면(2026.12.31 직접 캡처)","모두의 AI 담당 부총리가 누군지 직접 물었더니","출처 맨 위에 뜬 건\n정부 문서 아닌 '나무위키'"),
("p4","조선일보(2026.12.30) 기사 화면","SKT가 국회에 낸 ‘에이닷올’ 답변 기준을 보니","검색 상위에 뜨면\n'나무위키'도 출처로 쓴다"),
("p7","사진: 연합뉴스(2025.10.24 김장겸 의원)","이를 본 김장겸 의원은 “막대한 국민 혈세”로","“'허위 정보 확성기'를\n만든 셈”이라고 직격"),
("p_sea","반크 제공 답변 화면(2026.12.15 에이닷올)","답변 내용도 문제였다. 첫날 동해 표기를 묻자","세금 들인 정부 AI가\n'일본해가 표준'이라고 함"),
("p_kim","반크 제공 답변 화면(2026.12.31 공개, 에이닷올)","2주 뒤 동해 답변은 고쳤는데, 이번엔 김치","김치의 기원을 물으니\n'중국'부터 꺼낸 정부 AI"),
("p_num","자료: 반크(2026.12.31 발표)","많이 틀렸던 30문항만 골라 다시 물었더니","고쳐졌을 줄 알았는데\n오답이 '더 늘었다'")]
sp=[]
for i,(c,src,sub,t) in enumerate(L,2):
    sp.append(dict(theme="light",kind="single",fit="contain",box_w=1000,cap_max_h=880,sub_pos="below",box_bg=[255,255,255],cap=C+c+".png",src=src,sub=sub,title=t,out=f"{D}{i:02d}.jpg"))
sp[1]["body"]="정작 과기정통부 장관 소개 페이지는 네 번째였습니다."
sp[5]["body"]="31일 오전 다시 묻자 한반도에서 시작됐다고 답이 바뀌었습니다."
sp[3]["body"]="SKT는 “서비스 수정 검토에 착수하겠다”고 답했습니다."
json.dump(sp,open(D+"spec_light.json","w"),ensure_ascii=False,indent=1)
json.dump([dict(out=D+"09.jpg",sub="누리꾼 반응",title="",note="온라인 커뮤니티 반응(2026.12.30)",items=["개 쪽팔린다 진짜 ㅋㅋㅋ","모두의 세금 ㄲ ㅓ 억","나무위키 차단한다 뭐한다 하는거 아니었나?","돈을 그렇게 처박아놓고 그 결과물이 맞음?"])],open(D+"react.json","w"),ensure_ascii=False,indent=1)
subprocess.run(["python3","scripts/video_cap_card.py",D+"spec_light.json"],check=True)
subprocess.run(["python3","scripts/react_light.py",D+"react.json"],check=True)
subprocess.run(["python3","scripts/preview_sheet.py",D,"5"],check=True)
