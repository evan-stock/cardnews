"""2026 리캡 안쪽 장: 사건 사진을 묶어 cand/pN.jpg 로 만들고 spec_light.json(6번 흰 배경) 작성. 저장소 맨 위에서 실행."""
import json,sys,os
LABEL=os.environ.get('LABEL','1')!='0'  # 기본은 사진 위 날짜·사건 글씨 있음(2027-01-01 사용자 확정), LABEL=0 이면 사진만
O=os.environ.get('OUT')
from PIL import Image,ImageDraw,ImageFont
D='media/20270101-recap2026'; C=D+'/cand/'
F=lambda w,s:ImageFont.truetype(f'assets/fonts/Pretendard-{w}.otf',s)
G=10
def tile(f,w,h,label,crop=None,fx=.5,fy=.5,fs=34):
    im=Image.open(C+f).convert('RGB')
    if crop: a,b,c,d=crop; im=im.crop((int(a*im.width),int(b*im.height),int(c*im.width),int(d*im.height)))
    s=max(w/im.width,h/im.height); im=im.resize((round(im.width*s)+1,round(im.height*s)+1),Image.LANCZOS)
    x=int((im.width-w)*fx);y=int((im.height-h)*fy); im=im.crop((x,y,x+w,y+h))
    if not LABEL: return im
    n=label.count('\n')+1; lh=int(fs*1.25); gh=min(h,lh*n+90)
    g=Image.new('L',(1,gh)); [g.putpixel((0,i),int(190*min(1,i/(gh*.6)))) for i in range(gh)]
    im.paste((0,0,0),(0,h-gh),g.resize((w,gh)))
    d=ImageDraw.Draw(im)
    for i,l in enumerate(label.split('\n')): d.text((26,h-20-lh*(n-1-i)),l,font=F('ExtraBold',fs),fill='white',anchor='ld')
    return im
def two(a,b,h=550,hb=550):
    S=Image.new('RGB',(1000,h+hb+G),'white')
    S.paste(tile(w=1000,h=h,**a),(0,0));S.paste(tile(w=1000,h=hb,**b),(0,h+G));return S
def three(a,b,c,h=400,h2=700):
    S=Image.new('RGB',(1000,h+G+h2),'white')  # 큰 사진(가장 이른 달) 위, 나머지 둘 아래
    S.paste(tile(w=1000,h=h2,**c),(0,0));S.paste(tile(w=495,h=h,fs=30,**a),(0,h2+G));S.paste(tile(w=495,h=h,fs=30,**b),(505,h2+G));return S
T=lambda f,label,**k:dict(f=f,label=label,**k)
P={
2:(two(T('maduro.jpg','1월 3일 미국, 베네수엘라 공습',crop=(0,0,1,.86),fy=.25),T('dujj_up.jpg','1월 두쫀쿠 열풍',fy=.6)),
  '사진: 백악관 X, 헤럴드경제',"'두쫀쿠' 찾아다니던 1월\n미국은 '마두로'를 잡아갔다"),
3:(two(T('lee5000.jpg','‘코스피 5000’ 공약, 2월 25일 6000까지 돌파',fy=.1),T('iran.jpg','2월 28일 미국·이란 전쟁 시작',fy=.45),h=600,hb=500),
  '사진: 뉴시스(2025년 대선 유세), 세계일보',"2월엔 코스피 '6000'\n월말엔 '이란 전쟁'까지"),
4:(three(T('neuk.jpg','4월 늑구 탈출,\n9일 만에 포획',crop=(0,0,1,.88),fx=.38),T('geoje.jpg','5월 ‘거제 야호’ 유행',crop=(.42,0,1,.6),fx=.6),T('wang.jpg','3월 ‘왕과 사는 남자’ 천만 돌파',fy=.3)),
  '사진: 쇼박스, 연합뉴스(목격 영상), 유튜브 ‘안녕하세요원이입니다’',"'왕사남' 보고 '늑구' 찾다가\n다 같이 '거제 야호'"),
5:(three(T('kospi.jpg','6월 18일\n코스피 9000 돌파',fx=.45),T('crash.jpg','7월 28~29일\n이틀간 1000p 폭락',crop=(.02,0,.6,.9),fx=.0),T('vote.jpg','6월 3일 지방선거, 투표용지 부족 사태',fy=.35)),
  '사진: 한국경제, 세계일보, 연합뉴스',"투표용지 모자랐던 '지방선거'\n코스피는 '9000' 찍고 폭락"),
6:(three(T('bukang.jpg','9월 18일 부산 북항\n상어 ‘부캉이’ 출몰',crop=(.2,.1,.9,.9),fx=.4,fy=.6),T('duo.jpg','9월 첫 접는 아이폰\n329만 원에 공개',crop=(0,0,.93,.93),fx=.45),T('heat.jpg','8월 2일 양산 42.5도, 역대 최고기온',fy=.75),h=500,h2=600),
  '사진: 헤럴드경제(서울 뚝섬), 연합뉴스, 동아일보',"'42.5도'까지 끓은 여름\n가을엔 '상어'가 나타남"),
7:(three(T('pros.jpg','10월 2일 검찰청 폐지,\n공소청 출범',fx=.4),T('bestie.jpg','베스티 ‘연애의 조건’\n역주행',fy=.3),T('france.jpg','10월 17일 프랑스 고물가 시위',fy=.6)),
  '사진: 국민일보, AFP 연합뉴스, 세계일보',"'검찰청' 사라지고 프랑스는 불탐\n'베스티'는 13년 만에 역주행"),
8:(three(T('cheat.jpg','11월 세무사 수석,\nAI 부정행위 시인',crop=(0,0,1,.9),fx=.47),T('leet.jpg','11월 리트 만점자,\n공개 검증 불참',crop=(0,.06,1,.88),fy=.3),T('jensen.jpg','11월 12일 젠슨 황 사임, 23일 CEO 복귀 발표',crop=(0,0,1,.9),fy=.35),h=610,h2=490),
  '사진: UPI 연합뉴스, 연합뉴스',"불륜 터진 '젠슨 황' 사임\n세무사 수석은 'AI 커닝'"),
9:(two(T('warm.jpg','12월 2일 제주 성산 25.4도, 12월 기록 경신',crop=(0,0,1,.9),fy=.6),T('march.jpg','12월 23일 대학생 총궐기, 대법원장 탄핵 규탄',fy=.75)),
  '사진: 연합뉴스',"12월에 '25도' 찍은 날씨\n대학생들은 '국회'로 걸어갔다"),
}
spec=[]
for n,(im,src,t) in P.items():
    im.save(f'{C}p{n}.jpg',quality=95)
    spec.append(dict(theme='light',kind='single',fit='contain',box_w=1000,cap_max_h=1200,box_bg=[255,255,255],cap=f'{C}p{n}.jpg',src=src,sub='',title='',out=f'{O or D}/{n:02}.jpg'))
json.dump(spec,open((O or D)+'/spec_light.json','w'),ensure_ascii=False,indent=1)
