"""장면 자르기(방송사 로고·제보 띠·원본 자막 제거)와 spec 만들기"""
import json,glob,sys
from PIL import Image,ImageDraw,ImageFilter
D='media/20261231-yaksa/'; T=glob.glob('/tmp/claude-tool-results/*/')[0] if glob.glob('/tmp/claude-tool-results/*/') else ''
S={'indoor':('ah9do0',(300,0,1296,818)),'selfie':('0gj8hh',(297,30,1213,770)),'chat':('yfogip',(262,228,1130,655)),
'door':('ns2dht',(300,0,1296,818)),'family':('918ae7',(300,0,1296,580)),'police':('apg5lg',(100,150,1300,655)),'id':('1cg44b',(300,0,1296,655))}
for n,(k,c) in S.items():
    f=glob.glob(T+f'*{k}*')
    if not f: continue
    im=Image.open(f[0]).convert('RGB')
    if n=='chat':  # 이름 흐림이 줄이면 읽혀서 흰색으로 완전히 지움
        d=ImageDraw.Draw(im)
        for b in [(262,228,558,306),(262,306,468,404),(262,404,540,472),(262,472,546,655),(893,404,1130,471)]: d.rectangle(b,fill=(255,255,255))
        im=im.crop((440,228,1130,655)).save(D+'cand/chat.png'); continue
    if n in('selfie','id'):  # 줄이면 얼굴이 짐작돼 한 번 더 흐림
        b=im.filter(ImageFilter.GaussianBlur(38)); m=Image.new('L',im.size,0); d=ImageDraw.Draw(m)
        for e in ([(290,30,680,590),(650,60,1020,560)] if n=='selfie' else [(520,40,940,560)]): d.ellipse(e,fill=255)
        im=Image.composite(b,im,m.filter(ImageFilter.GaussianBlur(25)))
    im.crop(c).save(D+f'cand/{n}.png')
J='JTBC 뉴스룸(2026.12.28)'
P=[('indoor',J,'지난 5월 약사 모임에서 처음 만난 서른 살 동갑',"내년 4월 결혼을 약속한\n'약사 커플'이었다"),
('selfie',J,'11월부터 신혼집에서 함께 산 지 3주쯤',"그런데 같이 살면서\n'갈등'이 불거졌다"),
('chat',J+' 공개 대화','사건 사흘 전, 아버지에게 힘들다고 털어놓은 뒤',"남성은 결국 약혼녀에게\n'파혼'을 통보했다"),
('door',J,'그러자 “마지막으로 저녁 먹자”며 부른 약혼녀',"음료에는 몰래 탄\n'수면제'가 들어 있었다"),
('family',J+' 피해자 유가족 인터뷰','12월 5일 새벽, 유족이 검찰에서 들었다는 범행',"100차례 넘게 찔렸는데\n'손'에는 막은 흔적이 없었다"),
('police',J+' 자료화면','도주하다 음주 사고, 돕던 사람 차 훔쳐 또 사고',"옷에 피가 묻은 채\n'파출소'에서 털어놓은 범행"),
('id',J,'살인 혐의로 구속돼 공소청에 넘겨졌지만',"유족이 요구한 '신상공개',\n아직 결정되지 않았다")]
json.dump([dict(theme='light',kind='single',fit='contain',box_w=1000,cap_max_h=880,sub_pos='below',box_bg=[255,255,255],cap=D+f'cand/{c}.png',src=s,sub=b,title=t,out=D+f'{i:02d}.jpg') for i,(c,s,b,t) in enumerate(P,2)],open(D+'spec_light.json','w'),ensure_ascii=False,indent=1)
json.dump([dict(out=D+'09.jpg',sub='누리꾼 반응',title='',note='JTBC 뉴스룸 유튜브 영상 댓글(2026.12.31 확인)',items=[
'가해자 공개하는게 맞다고 봅니다\n100번을 찌르는게 사람입니까?..','저런게 약사를 한다니 진짜 소름이다','신상공개해라. 얼굴 공개해라','손에 방어흔도 없이 100회 넘게 찔렀는데 왜 신상공개를 안하는 겁니까?','아직도 안했나요 유족분들 너무 억울하겠어요'])],open(D+'react.json','w'),ensure_ascii=False,indent=1)
