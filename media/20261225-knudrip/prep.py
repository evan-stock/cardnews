"""캡처 정리 + 표지 배경. 저장소 맨 위에서 실행."""
import json
from PIL import Image, ImageDraw, ImageFilter
import numpy as np, cv2
D='media/20261225-knudrip/'; C=D+'cand/'
o=lambda n:Image.open(C+n).convert('RGB')
def stack(parts,out,gap=36,pad=36,bg=(255,255,255)):
    w=max(p.width for p in parts); h=sum(p.height for p in parts)+gap*(len(parts)-1)
    s=Image.new('RGB',(w+2*pad,h+2*pad),bg); y=pad
    for p in parts: s.paste(p,(pad,y)); y+=p.height+gap
    s.save(C+out)
stack([o('reverse.jpg').crop((100,125,860,380)), o('reverse2.jpg').crop((40,155,800,660))],'c2.png')
o('kakao1.jpg').crop((36,462,1040,1346)).save(C+'c3.png')
o('kakao2.jpg').crop((130,330,950,1350)).save(C+'c4.png')
o('agenda.png').crop((0,140,1080,1100)).save(C+'c5.png')
stack([o('supply.png').crop((55,270,875,435)), o('supply.png').crop((110,740,930,1490))],'c6.png',gap=24)
o('bf1.png').crop((50,250,1180,1210)).save(C+'c7.png')
o('daegu2.jpg').crop((70,605,1010,1345)).save(C+'c8.png')
o('manga2.jpg').crop((217,825,863,1346)).save(C+'c9.png')
# 표지 배경: 총학 공고 포스터의 대운동장 그림(글자는 지움) + 카톡 카드
p=o('poster.jpg').crop((158,0,922,1058)); a=np.array(p)
m=np.zeros(a.shape[:2],np.uint8); m[0:590,30:440]=255
sky=a.copy(); right=a[0:590,440:764][:,::-1]           # 오른쪽 하늘을 뒤집어 글자 자리를 채움
right=cv2.resize(right,(440,590)); mk=np.zeros((590,440),np.float32); mk[:, :410]=1
mk=cv2.GaussianBlur(mk,(61,1),0); mk[520:]*=np.linspace(1,0,70)[:,None]
sky[0:590,0:440]=(right*mk[...,None]+a[0:590,0:440]*(1-mk[...,None])).astype(np.uint8)
Image.fromarray(sky).save(C+'sky.png')
k=1080/764; b=Image.fromarray(sky).resize((1080,round(1058*k)),Image.LANCZOS)
cv=Image.new('RGB',(1080,1350),(20,6,8)); off=90; cv.paste(b.crop((0,off,1080,b.height)),(0,0))
card=o('kakao1.jpg').crop((36,475,850,955)); card=card.resize((900,round(card.height*900/card.width)),Image.LANCZOS)
mask=Image.new('L',card.size,0); ImageDraw.Draw(mask).rounded_rectangle((0,0,card.width-1,card.height-1),30,fill=255)
x,y=90,150; sh=Image.new('L',cv.size,0); ImageDraw.Draw(sh).rounded_rectangle((x,y+12,x+900,y+12+card.height),30,fill=170)
cv.paste((0,0,0),(0,0),sh.filter(ImageFilter.GaussianBlur(24))); cv.paste(card,(x,y),mask); cv.save(C+'cover_bg.png')
base=dict(theme='light',kind='single',fit='contain',box_w=1000,cap_max_h=860,sub_pos='below',box_bg=[255,255,255])
T=[('c2','부모님 반대 무릅쓰고 나온 전남대와 정반대',"안 나가면 부모님이랑\n'의절할 각오'"),
('c3','그러자 휴학 중인 경북대생이 올린 카톡',"휴학했다고 했더니\n'\"쓸데가 읎노\"'"),
('c4','부산대는 했다고 자랑하더라며',"휴학생도 된다는데\n'\"니가 알아서 가야지\"'"),
('c5','총회 안건도 남다르다는 말이 나왔다',"전남대생도 놀란\n'규탄' 안건 2개"),
('c6','졸업생들이 보낸다는 지원 물품은 한술 더 떠서',"핫팩만 '1만 개'\n\"경대 니네는 전쟁나감?\""),
('c7','재학생들은 벌써 몸을 풀고 있다',"3일째 집에서\n'쉐도우 복싱' 중인 남친"),
('c8','그 와중에 중앙대생이 내놓은 총회 날 대구 예상',"식당은 공짜\n버스는 '15초'마다"),
('c9','그런데 정작 기대를 한몸에 받은 경북대는',"부담감에 짓눌린\n'\"우리 그정도 아니라고\"'")]
spec=[]
for i,(c,s,t) in enumerate(T,2):
    spec.append(dict(base,cap=C+c+'.png',sub=s,title=t,src='출처: 에브리타임(2026.12.%s)'%('24' if c in('c2','c6') else '25'),out=D+f'{i:02d}.jpg'))
json.dump(spec,open(D+'spec_light.json','w'),ensure_ascii=False,indent=1)
json.dump([{"out":D+"10.jpg","sub":"누리꾼 반응","title":"","note":"온라인 커뮤니티 반응(2026.12.25)","items":[
"전남대 - 나가면 의절당함\n경북대 - 안나가면 의절당함 ㅋㅋㅋ",
"경북대는 부모님께서 너는 안가냐고 물어보시겠네ㅋㅋㅋㅋ",
"여긴 택시기사가 지나가다가 대학생 보이면 억지로 태워서 경북대로 압송할 기세임",
"와 저건 거의 낙동강 방어선이네",
"여긴 본진이다 ,,,,"]}],open(D+'react.json','w'),ensure_ascii=False,indent=1)
