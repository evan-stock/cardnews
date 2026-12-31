import json,subprocess,sys
M='media/20261231-jejuoil/';C=M+'cand/'
S=[('02','sea.png','12월 30일 제주 구좌읍 행원리 앞바다 / 사진: 연합뉴스',"","진도 앞바다서 배끼리 쾅\n기름 '422㎘' 샌 걸로 추정"),
('03','bird.png','사진: 제주일보(2026.12.30)',"","그 기름이 제주까지 흘러와\n가마우지가 '기름 범벅'ㄷㄷ"),
('04','c4.png','스레드 게시물(2026.12.30)',"","근데 댓글창 열어 보니\n'꼬시다'부터 나옴"),
('05','c5.png','스레드 댓글(2026.12.30)',"","잡을 땐 어촌계 바다더니\n치울 땐 '모두의 바다'냐고ㅋㅋ"),
('06','c6.png','해루질: 얕은 바다에서 해산물 잡기 / 사진: 국민일보, 제주도(2021.5)',"","5년 전 '밤 해루질' 막혔을 때\n이미 '앙금' 제대로 쌓임"),
('07','c7.png','사진: 연합뉴스 / 스레드 댓글(2026.12.30)',"","태안 땐 '내 돈' 내고 닦았는데\n지금은 '후회' 중이라고"),
('08','clean.png','사진: 제주일보(2026.12.30)',"","기름 흘린 건 충돌한 '배'인데\n닦느라 고생은 '1,200여 명'이")]
spec=[dict(kind='single',theme='light',fit='contain',box_w=1000,cap_max_h=880,sub_pos='below',box_bg=[255,255,255],cap=C+c,src=s,sub=u,title=t,out=f'{M}{n}.jpg') for n,c,s,u,t in S]
W={'04':760,'06':840,'07':840}
for x in spec:x['box_w']=W.get(x['out'][-6:-4],1000)
json.dump(spec,open(M+'spec_light.json','w'),ensure_ascii=False,indent=1)
json.dump([dict(out=M+'09.jpg',sub='누리꾼 반응',title='',note='스레드 댓글·온라인 커뮤니티 반응(2026.12.31)',items=['와 민심 개박살났네 태안때랑은 천지차이네','해루질, 낚시 금지법을 추진한게 어촌계 아니야?\n알아서 해.','기름 치우러 가는건 어촌계 허락 없이 들어 가도 됨?','유출 복구 다하면 또 입 싹닦고 출입막을거 눈에 뻔한데 멀','바다를 사유화하는거 같아 넘 싫구나'])],open(M+'react.json','w'),ensure_ascii=False,indent=1)
r=lambda *a:subprocess.run([sys.executable,*a],check=True)
r('scripts/cover_lay_one.py',C+'cover_up.png',M+'01.jpg',"“어촌계가 '알아서' 닦아라”","제주 기름 유출 '민심' 근황","“낚시 금지시킬 땐 언제고|이제 와서 도와달라냐”",'640','0')
r('scripts/video_cap_card.py',M+'spec_light.json');r('scripts/react_light.py',M+'react.json');r('scripts/preview_sheet.py',M)
