import json
from PIL import Image,ImageOps,ImageDraw
I='20261226-speedkorea';C=f'media/{I}/cand/'
o=lambda n:Image.open(C+n+'.png').convert('RGB')
# 표지 배경: 두 조각을 이어 가로 폭에 맞추고 아래만 검정으로 페이드
a,b=o('g_top'),o('g_bot'); s=Image.new('RGB',(1568,a.height+b.height)); s.paste(a,(0,0)); s.paste(b,(0,a.height))
s=s.crop((330,90,1568,s.height)); h=round(s.height*1080/s.width); s=s.resize((1080,h),Image.LANCZOS)
bg=Image.new('RGB',(1080,1350)); m=Image.new('L',(1,h),255)
for y in range(h-250,h): m.putpixel((0,y),int(255*(h-y)/250))
bg.paste(s,(0,0),m.resize((1080,h))); bg.save(C+'cover_bg.png'); print('cover h',h)
# 이강인/손흥민 한 장
t=Image.new('RGB',(1000,868),(247,246,242))
t.paste(ImageOps.fit(o('kangin').crop((250,250,1250,818)),(1000,430),Image.LANCZOS,centering=(.5,.35)),(0,0))
t.paste(ImageOps.fit(o('son2').crop((0,0,1300,818)),(1000,430),Image.LANCZOS,centering=(.5,.35)),(0,438)); t.save(C+'soccer.png')
src='아이쇼스피드 유튜브 라이브(2026.12.26)'
L=[('kim',(90,0,1368,818),"6400만 유튜버 한국 라방\n시작은 '김성원' 개인기ㅋㅋ"),
('h2h',(80,0,1358,818),"차에 탔더니 '하츠투하츠'가\n약과 먹이고 '9점' 받아냄"),
('kc',(178,0,1456,818),"찜질방 갔더니 이번엔\n'식케이·김하온'이랑 양머리"),
('bath',(0,0,1278,818),"올데프 '타잔'이랑 목욕탕\n냉탕은 끝까지 '거부'ㅋㅋ"),
('soccer',None,"'이강인'은 처음 듣는데\n'손흥민'은 바로 찰칵ㅋㅋ"),
('meovv',(120,0,1398,818),"길 한복판에서 '미야오'랑\n갑자기 합동 댄스"),
('giselle2',(100,0,1378,818),"에스파 '지젤' 경호원 역할\n대신 총 맞고 쓰러짐ㄷㄷ"),
('lee',(120,0,1398,818),"이상형 묻던 '이영지'\n'누나'라고 부르라 함ㅋㅋ")]
sp=[]
for i,(n,c,ti) in enumerate(L):
    d=dict(theme='light',kind='single',fit='contain',box_w=1000,cap_max_h=880,cap=C+n+'.png',src=src,sub='',title=ti,out=f'media/{I}/{i+2:02d}.jpg')
    if c:d['cap_crop']=c
    sp.append(d)
json.dump(sp,open(f'media/{I}/spec.json','w'),ensure_ascii=False,indent=1)
json.dump([dict(sub='누리꾼 반응',items=["두유노코리아발사대","풀코스로 즐기긴 하네 ㅋㅋㅋㅋㅋ","아이돌만 올데프 하투하 미야오 에스파\n오지게 만나고 갔네 ㅋㅋㅋㅋ","강인누구신지ㅋㅋ","아니 근데 활동량 지리네ㅋㅋ\n하루만에 다 만난거임?"],title='',note='온라인 커뮤니티 반응(2026.12.26)',out=f'media/{I}/10.jpg')],open(f'media/{I}/react.json','w'),ensure_ascii=False,indent=1)
