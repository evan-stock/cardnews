# A안 = 4번 stack(대한아재협회 영상) / B안 = 6번 흰 배경(이유 다섯 가지)
import json,glob,os
from PIL import Image
M='media/20270102-leejiyoung2/'; C=M+'cand/'
def g(k,name):
    if os.path.exists(C+name): return
    i=Image.open(glob.glob('/tmp/claude-tool-results/*/*'+k+'*')[0]).convert('RGB').crop((234,47,1333,665))
    i.resize((i.width*2,i.height*2),Image.LANCZOS).save(C+name)
for k,n in [('cxpfdl','a043'),('9353c3','a067'),('75gib0','a083'),('cn94my','a127'),('ska3ih','a154'),('a85jqe','a161'),('bs258w','a191'),('rmxs54','a219'),('zvki5t','a276'),('5rq3li','a313'),('kzih00','a321'),('lajmza','a343')]: g('-'+k+'-',n+'.png')
Y="영상: 유튜브 '대한아재협회'"; L="영상: 유튜브 '이지영'"
def f(img,sub,x0,h,y0=0):  # 원본 말자막이 안 보이게 위쪽만 1.6:1로 자름
    w=round((h-y0)*1.6); return dict(img=C+img,sub=sub,crop=[x0*2,y0*2,min((x0+w)*2,2198),h*2])
def p(n,a,b,src=Y): return dict(kind="stack",out=M+f'A/{n:02d}.jpg',src=src,logo_dark=True,frames=[a,b])
A=[
p(2,f('a043.png',"“발단은 이투스가 이지영 개인 패스\n'판매를 중단'한 것으로부터 시작”",256,517),f('a067.png',"“개인 패스를 복구하지 않으면\n'강의 공급을 중단'하겠다고 선언”",100,517)),
p(3,f('a083.png',"“문제는 '그 다음부터'입니다”",235,540),f('l_meal.png',"“제가 거의 24일부터 3, 4일을\n'밥을 못 먹었습니다'”",130,505),"영상: 유튜브 '대한아재협회'·'이지영'"),
p(4,f('a127.png',"“이투스 프리패스는\n'연 48만 원'입니다”",190,540),f('a154.png',"“근데 여기서 이지영은\n'월 17,000원'을 강조합니다”",235,540)),
p(5,f('a161.png',"“이거 연으로 환산하면\n'204,000원'이에요”",200,540),f('y_board.png',"“열 과목을 들을 수 있는 게 48만 원이고\n'사탐 한 가지'만 … 204,000원”",150,540)),
p(6,f('a191.png',"수강권을 모둠회에 빗대면\n“나는 저 중에서 '광어 하나만' 먹겠다”",150,540),f('a219.png',"“손님의 선택권을 위해서\n광어 제가 '2만 원'에 드릴게요”",150,540)),
p(7,f('a276.png',"“대한민국의 미래를 생각하면\n'무료로 풀어'”",190,483),f('y_book.png',"교재를 두고도 “학생들을 그렇게\n생각하면 '이걸 왜 비싸게' 받냐고”",180,540)),
p(8,f('y_gap.png',"“당연히 그 시장에서는\n'스타 강사가 갑'이야”",150,540),f('a343.png',"“이거 안 맞춰 주면 … 다른 데로\n'이적' 해버리면 나가리 되거든”",140,517)),
p(9,f('a313.png',"“돈을 더 받는 것뿐인데 이 부분에\n대해선 저 '비판하지 않아요'”",150,517),f('a321.png',"“그걸 왜 마치 자신이 '학생들을 위해서'\n… 이미지 메이킹을 하느냐”",150,540)),
]
json.dump(A,open(M+'A/spec4.json','w'),ensure_ascii=False,indent=1)
json.dump([dict(kind="reactions",out=M+'A/10.jpg',bg=C+'cover_src.png',sub="누리꾼 반응",title="",note="유튜브 '대한아재협회' 영상 댓글(2027.1.2)",items=["와 이 얘기를 드디어 하는구나.\n나만 느낀게 아니었네 ㅋㅋ","이 분 진짜 제대로 간파하네.\n무슨 1만7천원이냐.ㅋㅋㅋㅋ","나는 48만원 vs 1만7천원 인 줄 알았는데ㅋㅋㅋ","난 아직 멀었구나. 저 여자가 을인줄\n올해도 열심히 깨우쳐야겠다","속이 다시원하네 ㅋㅋㅋㅋ"])],open(M+'A/react.json','w'),ensure_ascii=False,indent=1)
# B안 그림: 두 장면을 위아래로 붙인 사진(말자막 포함)은 검은 미리보기의 위쪽을 그대로 씀
import sys; sys.path.insert(0,'scripts')
from video_cap_card import frame_img,shade,subtitle
def two(n,*fr):
    o=Image.new('RGB',(1080,800))
    for k,(im,sub,cr) in enumerate(fr):
        x=shade(frame_img(dict(img=C+im,crop=cr),(1080,400))); subtitle(x,sub,368,size=54); o.paste(x,(0,400*k))
    o.save(C+f'b{n}.png')
two(4,('l_month.png',"“'월 17,000원' 수준으로 제 모든 강의를”",[0,190,2198,1004]),('l_year.png',"“'46만 원짜리' 연간 패스”",[0,190,2198,1004]))
two(7,('l_weak.png',"“한 명의 강사가 '거대 인강 플랫폼'”",[0,190,2198,1004]),('y_gap.png',"“그 시장에서는 '스타 강사가 갑'이야”",[0,240,2198,1054]))
def q(n,cap,src,sub,title,body=None,**k):
    d=dict(theme="light",kind="single",box_w=1000,cap_max_h=k.pop('cap_max_h',740),fit="contain",box_bg=[255,255,255],cap=C+cap,src=src,sub=sub,title=title,out=M+f'B/{n:02d}.jpg',**k)
    if body: d['body']=body
    return d
B=[
q(2,'l_year.png',L,"월 1만7천 원 수강권이 없어지자","'인강 중단' 선언한 이지영\n이투스는 '나흘 만에' 재개"),
q(3,'y_board.png',Y,"그런데 1월 1일","'43만 회' 저격 영상이 떴다\n학생 위한 척은 '위선'이라는 것"),
q(4,'b4.png',L,"이유 1. 가격 비교","자기 건 '월 가격'으로\n회사 건 '연 가격'으로 말했다"),
q(5,'c4.png',"사진: 이투스 홈페이지","이유 2. 1년 치로 맞추면","이지영 한 명에 '21만 원'\n전 과목은 '48만 원'",cap_max_h=820),
q(6,'y_book.png',Y,"이유 3. 교재값 21만 원까지","강의에 교재까지 사면\n한 명에 '42만 원'","(전 과목 수강권도 교재는 따로)"),
q(7,'b7.png',"영상: 유튜브 '이지영'·'대한아재협회'","이유 4. 회사를 옮길 수 있는 1타","약자처럼 말했지만\n실제론 '갑'이라는 지적"),
q(8,'l_meal.png',L,"이유 5. 학생을 위한 희생","'밥도 못 먹었다'는 호소에\n'위선'이라는 말까지"),
]
json.dump(B,open(M+'B/spec_light.json','w'),ensure_ascii=False,indent=1)
json.dump([dict(out=M+'B/09.jpg',sub="누리꾼 반응",title="",note="유튜브 영상 댓글(2027.1.2)",items=["헐.. 여론 완전 뒤집혔네...\n실망이에요 이지영쌤...","와 이 얘기를 드디어 하는구나.\n나만 느낀게 아니었네 ㅋㅋ","17,000원 내고 한과목 보다 40,000원 내고\n전과목 듣는게 좋지","내가 17,000원에 꽂혀서 좋은 강사인 줄 알았네","간단하게 갑이신데\n을 포지션을 취한게 이상한거임"])],open(M+'B/react.json','w'),ensure_ascii=False,indent=1)
