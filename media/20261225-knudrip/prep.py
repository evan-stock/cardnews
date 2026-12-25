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
m=o('mokpo.png').crop((12,0,870,735)); s=Image.new('RGB',(884,760),(255,255,255)); s.paste(m,(13,25)); s.save(C+'c7b.png')
m=o('bf2.png').crop((62,136,1012,536)); g=m.getpixel((900,200)); m.paste(g,(470,335,545,390))   # 같은 글 뒷부분, 끝의 욕 초성은 가림
s=Image.new('RGB',(950,450),g); s.paste(m,(0,20)); s.save(C+'c8b.png')
o('manga2.jpg').crop((217,825,863,1346)).save(C+'c9.png')
c=o('c5.png').crop((6,18,1004,985)); c.save(C+'c5.png')
for n in ('c4.png','c5.png'): fit(n,None)
fit('c7.png',(255,255,255))
base=dict(theme='light',kind='single',fit='contain',box_w=1000,cap_max_h=860,sub_pos='below',box_bg=[255,255,255])
S=[('c2','전남대는 부모님이 말려서 난리였는데',"경북대는 안 나가면\n'의절'당함ㅋㅋ",24),
('c3','총회 안 가냐길래 장난으로 안 간다 했다가',"바로 '욕' 박히고\n왕복 차까지 생김ㅋㅋ",25),
('c4','휴학생도 예외 없음',"휴학했다니까\n'쓸데가 읎노' 시전",25),
('c5','심지어 동국대 다니는 아들한테도',"학교가 다른데요?\n'둘다가라'ㅋㅋㅋ",25),
('c6','부모님만 이러는 게 아님',"동성로 가달랬다가\n택시에서 '강제 하차'",25),
('c7','졸업생 선배들은 지원 물품으로 참전',"핫팩만 '1만 개'\n경대 전쟁 나감??",24),
('c7b','쿠팡에서 박스 나르던 목포대생도',"경북대 가는 박스에\n'응원 담아' 보냄ㅋㅋ",25),
('c8','경북대생 남친 둔 여친의 하소연',"3일째 방구석에서\n'쉐도우 복싱' 중ㄷㄷ",25),
('c8b','급기야 군가까지 부르기 시작',"'멸공의 횃불' 무한 반복\n여친도 가사 다 외움ㅋㅋ",25),
('c9','근데 정작 기대 다 받은 경북대생들은',"부담돼 죽겠음\n'\"우리 그정도 아니라고\"'",25)]
json.dump([dict(base,cap=C+c+'.png',sub=s,title=t,src=f'출처: 에브리타임(2026.12.{d})',out=D+f'{i:02d}.jpg') for i,(c,s,t,d) in enumerate(S,2)],open(D+'spec_light.json','w'),ensure_ascii=False,indent=1)
json.dump([{"out":D+"12.jpg","sub":"누리꾼 반응","title":"","note":"온라인 커뮤니티 반응(2026.12.25)","items":[
"전남대 - 나가면 의절당함\n경북대 - 안나가면 의절당함 ㅋㅋㅋ",
"경북대는 부모님께서 너는 안가냐고 물어보시겠네ㅋㅋㅋㅋ",
"니 엄마 지금 경대 북문인데 올 여\n코빼기도 안보이면 니진짜 아라서 해라이",
"박사과정인데 부모님이 너도 가냐 왜 안가냐 물어보시더라",
"나랑 사귈래 나랑 경북대 갈래"]}],open(D+'react.json','w'),ensure_ascii=False,indent=1)
