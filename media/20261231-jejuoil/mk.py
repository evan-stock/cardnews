import json,subprocess,sys,glob,os
[os.remove(f) for f in glob.glob('media/20261231-jejuoil/[01]*.jpg')]
M='media/20261231-jejuoil/';C=M+'cand/'
S=[('02','clean.png','사진: 제주일보(2026.12.30)',"","배 사고로 제주에 기름 덮쳤는데\n'댓글창' 분위기가 이상함"),
('03','c4.png','스레드 게시물(2026.12.30)',"","도와주자는 말보다\n'꼬시다'가 먼저 나옴"),
('04','block.png','서귀포항 / 영상: MBC 뉴스투데이(2016.10.4)',"","사실 10년 전에도 해녀들이\n다이버 '출입구'를 막았음"),
('05','haenyeo.png','제주 해녀 인터뷰 / 영상: MBC 뉴스투데이(2016.10.4)',"","“들어가면 돼요?\n'해녀들 바다'인데 그게.”"),
('06','c6.png','해루질: 얕은 바다에서 해산물 잡기 / 사진: 국민일보, 제주도(2021.5)',"","2021년엔 '밤 해루질'도 막혀\n“어촌계만 국민이냐” 폭발"),
('07','petition.png','오이도 해루질 체험 자료사진 / 더팩트(2026.12.9)',"","내년엔 '해루질' 더 막는다니\n반대 청원만 '4만 9천 명'"),
('08','c5.png','스레드 댓글(2026.12.30)',"","그렇게 못 들어오게 해 놓고\n치울 땐 왜 '다 같이' 하냐"),
('09','c7.png','사진: 연합뉴스 / 스레드 댓글(2026.12.30)',"","태안 땐 '내 돈' 내고 닦았는데\n지금은 '후회' 중이라고")]
spec=[dict(kind='single',theme='light',fit='contain',box_w=1000,cap_max_h=880,sub_pos='below',box_bg=[255,255,255],cap=C+c,src=s,sub=u,title=t,out=f'{M}{n}.jpg') for n,c,s,u,t in S]
W={'03':760,'04':780,'06':840,'09':840}
for x in spec:x['box_w']=W.get(x['out'][-6:-4],1000)
json.dump(spec,open(M+'spec_light.json','w'),ensure_ascii=False,indent=1)
json.dump([dict(out=M+'10.jpg',sub='누리꾼 반응',title='',note='스레드 댓글·온라인 커뮤니티 반응(2026.12.31)',items=['와 민심 개박살났네 태안때랑은 천지차이네','해루질, 낚시 금지법을 추진한게 어촌계 아니야?\n알아서 해.','기름 치우러 가는건 어촌계 허락 없이 들어 가도 됨?','유출 복구 다하면 또 입 싹닦고 출입막을거 눈에 뻔한데 멀','바다를 사유화하는거 같아 넘 싫구나'])],open(M+'react.json','w'),ensure_ascii=False,indent=1)
r=lambda *a:subprocess.run([sys.executable,*a],check=True)
r('scripts/cover_lay_one.py',C+'cover_up.png',M+'01.jpg',"“어촌계가 '알아서' 닦아라”","제주 기름 유출 '민심' 근황","“낚시 금지시킬 땐 언제고|이제 와서 도와달라냐”",'640','0')
r('scripts/video_cap_card.py',M+'spec_light.json');r('scripts/react_light.py',M+'react.json');r('scripts/preview_sheet.py',M)
