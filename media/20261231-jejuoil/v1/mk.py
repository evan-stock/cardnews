import json,subprocess,sys
M='media/20261231-jejuoil/';C=M+'cand/'
S=[('02','sea.png','12월 30일 제주 구좌읍 행원리 앞바다 / 사진: 연합뉴스','12월 25일 새벽, 진도 앞바다에서 배 두 척이 충돌했다',"벙커C유 '422㎘'가\n바다로 샌 것으로 추정"),
('03','bird.png','사진: 제주일보(2026.12.30)','나흘 뒤, 그 기름이 제주까지 밀려왔다',"갯바위에 앉은 가마우지도\n'기름'을 뒤집어썼다"),
('04','c4.png','스레드 게시물(2026.12.30)','그런데 이 소식에 달린 댓글은 뜻밖이었다',"걱정보다 먼저 나온 말이\n'꼬시다'였다는 것"),
('05','c5.png','스레드 댓글(2026.12.30)','심지어 이 댓글에는 하트가 3천 개 찍혔다',"낚시도 해루질도 막았으니\n청소도 '어촌계 몫'이라는 말"),
('06','c6.png','사진: 국민일보 / 제주도 제공(2021.5)','얕은 바다에서 해산물을 잡는 해루질, 그 갈등이 쌓여 있었다',"5년 전 '밤 해루질' 막히자\n“'어촌계만' 국민이냐” 폭발"),
('07','c7.png','사진: 연합뉴스 / 스레드 댓글(2026.12.30)','그래서 2007년 태안까지 다시 소환됐다',"내 돈 내고 기름 닦던 사람이\n이제 와 '후회된다'고 함"),
('08','clean.png','사진: 제주일보(2026.12.30)','하지만 기름을 흘린 건 어촌계가 아니라 충돌한 배다',"30일에도 '1,200여 명'이\n해안에 나와 기름을 닦았다")]
spec=[dict(kind='single',theme='light',fit='contain',box_w=1000,cap_max_h=880,sub_pos='below',box_bg=[255,255,255],cap=C+c,src=s,sub=u,title=t,out=f'{M}{n}.jpg') for n,c,s,u,t in S]
W={'04':720,'06':800,'07':800}
for x in spec:x['box_w']=W.get(x['out'][-6:-4],1000)
json.dump(spec,open(M+'spec_light.json','w'),ensure_ascii=False,indent=1)
json.dump([dict(out=M+'09.jpg',sub='누리꾼 반응',title='',note='스레드 댓글·온라인 커뮤니티 반응(2026.12.31)',items=['와 민심 개박살났네 태안때랑은 천지차이네','해루질, 낚시 금지법을 추진한게 어촌계 아니야?\n알아서 해.','기름 치우러 가는건 어촌계 허락 없이 들어 가도 됨?','유출 복구 다하면 또 입 싹닦고 출입막을거 눈에 뻔한데 멀','바다를 사유화하는거 같아 넘 싫구나'])],open(M+'react.json','w'),ensure_ascii=False,indent=1)
r=lambda *a:subprocess.run([sys.executable,*a],check=True)
r('scripts/cover_lay_one.py',C+'cover_up.png',M+'01.jpg',"“어촌계가 '알아서' 닦아라”","제주 기름 유출 '민심' 근황","“낚시 금지시킬 땐 언제고|이제 와서 도와달라냐”",'640','0')
r('scripts/video_cap_card.py',M+'spec_light.json');r('scripts/react_light.py',M+'react.json');r('scripts/preview_sheet.py',M)
