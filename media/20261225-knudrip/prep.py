"""캡처 정리 + 표지 배경 + 원고(spec). 저장소 맨 위에서 실행."""
import json
from PIL import Image, ImageDraw, ImageFilter
D='media/20261225-knudrip/'; C=D+'cand/'
o=lambda n:Image.open(C+n).convert('RGB')
def stack(parts,out,gap=36,pad=36,bg=(255,255,255)):
    w=max(p.width for p in parts); h=sum(p.height for p in parts)+gap*(len(parts)-1)
    s=Image.new('RGB',(w+2*pad,h+2*pad),bg); y=pad
    for p in parts: s.paste(p,(pad,y)); y+=p.height+gap
    s.save(C+out)
def fit(n,bg,r=0.855):
    m=o(n); w=max(m.width,round(m.height/r)); s=Image.new('RGB',(w,m.height),bg or m.getpixel((3,m.height//2))); s.paste(m,((w-m.width)//2,0)); s.save(C+n)
stack([o('reverse.jpg').crop((100,125,860,380)), o('reverse2.jpg').crop((40,155,650,370))],'c2.png')
stack([o('ynu.jpg').crop((70,10,1085,525))],'c3.png')
o('kakao1.jpg').crop((40,466,1036,1346)).save(C+'c4.png')
a,b=o('dgu1.jpg'),o('dgu2.jpg')                     # 두 화면은 286px 어긋남(350px*0.8167)
s=Image.new('RGB',(1010,985)); s.paste(a.crop((83,26,1093,626)),(0,0)); s.paste(b.crop((83,340,1093,725)),(0,600)); s.save(C+'c5.png')
a,b=o('taxi1.jpg'),o('taxi2.jpg')
stack([a.crop((70,30,1100,362)), b.crop((70,130,1100,640))],'c6.png',gap=10)
stack([o('supply.png').crop((55,270,875,435)), o('supply.png').crop((110,740,930,1490))],'c7.png',gap=24)
o('bf1.png').crop((50,250,1180,1210)).save(C+'c8.png')
o('manga2.jpg').crop((217,825,863,1346)).save(C+'c9.png')
c=o('c5.png').crop((6,18,1004,985)); c.save(C+'c5.png')
for n in ('c4.png','c5.png'): fit(n,None)
fit('c7.png',(255,255,255))
# 표지: 경북대 표지석 사진 + 카톡 카드
p=o('stone_up.jpg'); k=1.8/2; q=p.resize((round(p.width*k),round(p.height*k)),Image.LANCZOS)
cv=Image.new('RGB',(1080,1350),(0,0,0)); cx=round(561*1.8); off=130
cv.paste(q.crop((cx-540,off,cx+540,q.height)),(0,0))
fade=Image.new('L',(1080,1350),0)
for y in range(900,1350): ImageDraw.Draw(fade).line((0,y,1080,y),fill=min(255,int((y-900)/180*255)))
cv.paste((0,0,0),(0,0),fade)
kk=o('kakao1.jpg'); bl=kk.getpixel((60,700)); card=Image.new('RGB',(806,390),bl); card.paste(kk.crop((44,480,850,642)),(0,22)); card.paste(kk.crop((44,780,850,945)),(0,204)); card=card.resize((860,round(card.height*860/card.width)),Image.LANCZOS)
x,y=110,100; m=Image.new('L',card.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,card.width-1,card.height-1),30,fill=255)
sh=Image.new('L',cv.size,0); ImageDraw.Draw(sh).rounded_rectangle((x,y+12,x+card.width,y+12+card.height),30,fill=150)
cv.paste((0,0,0),(0,0),sh.filter(ImageFilter.GaussianBlur(24))); cv.paste(card,(x,y),m); cv.save(C+'cover_bg.jpg',quality=95)
base=dict(theme='light',kind='single',fit='contain',box_w=1000,cap_max_h=860,sub_pos='below',box_bg=[255,255,255])
S=[('c2','부모님 반대 무릅쓰고 나온 전남대와 정반대',"안 나가면 부모님이랑\n'의절할 각오'",24),
('c3','실제로 부모님이 총회 안 가냐고 묻길래',"장난으로 안 간다 했다가\n'욕먹은' 영남대생",25),
('c4','휴학 중인 경북대생에게 온 카톡',"휴학했다고 했더니\n'\"쓸데가 읎노\"'",25),
('c5','심지어 서울에서 학교 다니는 아들한테도',"동국대 다닌다고 했더니\n'\"둘다가라\"'",25),
('c6','부모님만 그런 게 아니다. 택시를 타도',"총회 안 가면\n'강제 하차'라는 드립까지",25),
('c7','졸업생들이 보낸다며 올라온 지원 물품 목록',"핫팩만 '1만 개'\n\"경대 니네는 전쟁나감?\"",24),
('c8','그러니 재학생들은 벌써 몸 푸는 중',"3일째 집에서\n'쉐도우 복싱'하는 남친",25),
('c9','그런데 정작 기대를 한몸에 받은 경북대는',"부담감에 짓눌려\n'\"우리 그정도 아니라고\"'",25)]
json.dump([dict(base,cap=C+c+'.png',sub=s,title=t,src=f'출처: 에브리타임(2026.12.{d})',out=D+f'{i:02d}.jpg') for i,(c,s,t,d) in enumerate(S,2)],open(D+'spec_light.json','w'),ensure_ascii=False,indent=1)
json.dump([{"out":D+"10.jpg","sub":"누리꾼 반응","title":"","note":"온라인 커뮤니티 반응(2026.12.25)","items":[
"전남대 - 나가면 의절당함\n경북대 - 안나가면 의절당함 ㅋㅋㅋ",
"경북대는 부모님께서 너는 안가냐고 물어보시겠네ㅋㅋㅋㅋ",
"니 엄마 지금 경대 북문인데 올 여\n코빼기도 안보이면 니진짜 아라서 해라이",
"박사과정인데 부모님이 너도 가냐 왜 안가냐 물어보시더라",
"나랑 사귈래 나랑 경북대 갈래"]}],open(D+'react.json','w'),ensure_ascii=False,indent=1)
