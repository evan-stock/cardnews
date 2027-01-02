"""네 컷 만화 장. 저장소 맨 위에서: python media/20270102-nhiseasy/build.py
그림(cand/g*.png)은 제미나이로 만든 네 컷, 이름표·말풍선·제목은 여기서 얹는다."""
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
B='media/20270102-nhiseasy/'; W,H=1080,1350
F=lambda w,s: ImageFont.truetype(f'assets/fonts/Pretendard-{w}.otf',s)
INK=(20,20,22); RED=(214,40,40); BGC=(10,10,12); WH=(255,255,255); YE=(255,216,77)
N='건보공단'
# 이름표 다시 그리기: (x,y,각도,글자)
PL={0:[(597,607,-10,N),(1025,542,0,'정부'),(1381,626,-3,N),(420,1391,0,N),(1253,1446,0,N)],
 1:[(306,569,7,N),(477,1320,7,N),(1209,1319,0,N)],
 2:[(330,559,6,N),(1200,492,-20,N),(1353,1350,-2,N)],
 3:[(264,554,0,'정부'),(1103,607,0,'정부'),(1311,627,-3,N),(358,1372,3,N),(1028,1345,2,'감사원'),(1345,1401,-3,N)],
 4:[(442,561,5,N),(1275,606,0,'감사원'),(358,1373,3,N)],
 5:[(347,1338,5,N)]}
STAR=(1385,1390,44)
# 장: 제목 두 줄, 컷마다 (말풍선 글, 종류, 꼬리 x비율). kind b=말풍선 c=해설칸
S=[("매달 낸 '건보료'가","어쩌다 이렇게 됐냐면",[
   ("매달 월급에서\n떼 가는 '건보료'","b",.3),("직원 월급은\n'이 선'까지만 올려!","b",.25),("월급 더 올리고\n싶은데...","b",.45),("좋은 방법이\n있지!","b",.45)]),
 ("건보공단이 쓴 방법은","'직급 뻥튀기'",[
   ("5급, 6급 직원을","b",.35),("월급 높은 '4급'으로\n적어서 내자","b",.35),("그러면 월급 한도가\n쑥 올라감!","b",.5),("월급 올랐다!","b",.5)]),
 ("그렇게 '8년'을 했더니","월급이 '5,192억' 더 나감",[
   ("2016년부터\n매년 조금씩","c",0),("8년 동안\n'5,192억 원'","c",0),("이 중 4,292억이 우리가 낸\n'건강·장기요양보험' 돈?!","b",.3),("우리 돈으로\n월급을 올렸다고?","b",.25)]),
 ("결국 '2024년'에 걸리자","정부와 공단이 한 '말'",[
   ("한도 넘긴 거\n'딱' 걸렸어!","b",.25),("'밖에 안 알려지게'\n노조 관리하세요","b",.35),("노조 '입막음'\n해놨습니다","b",.35),("단순 '엑셀 실수'였어요","b",.68)]),
 ("들키고도 그해 12월","'성과급 510억' 지급",[
   ("직원 1만 6,232명에게\n'성과급 510억'","c",0),("다시 계산하니까\n'72억'을 더 줬네?","b",.6),("더 쓴 월급은 '12년'에\n나눠서 깎을게요","b",.35),("그럼 2035년까지 최대\n'7,717억' 더 나간다고?","b",.5)]),
 ("그래서 누가","'책임'졌냐면",[
   ("징계받은 직원\n'8명'","c",0),("징계받은 임원\n'0명'","c",0),("감사 결과 나오기 '하루 전'\n상여금은 또 올림","c",0),("내 건보료\n'돌려내!'","b",.5)])]
def segs(t):
    return [(s,i%2==1) for i,s in enumerate(t.split("'")) if s]
def tl(d,t,f): return sum(d.textlength(s,font=f) for s,_ in segs(t))
def put(d,cx,y,t,f,col,hi):
    x=cx-tl(d,t,f)/2
    for s,h in segs(t): d.text((x,y),s,font=f,fill=hi if h else col,anchor='ls'); x+=d.textlength(s,font=f)
def plate(im,x,y,a,t):
    k=3; f=F('Black',34*k); w=int(f.getlength(t))+22*k; h=50*k
    p=Image.new('RGBA',(w+6*k,h+6*k),(0,0,0,0)); d=ImageDraw.Draw(p)
    d.rounded_rectangle((3*k,3*k,w+3*k,h+3*k),6*k,fill=(255,255,255,255),outline=INK,width=3*k)
    d.text((w/2+3*k,h/2+3*k),t,font=f,fill=INK,anchor='mm')
    p=p.rotate(a,expand=True,resample=Image.BICUBIC); p=p.resize((p.width//k,p.height//k),Image.LANCZOS)
    im.paste(p,(int(x-p.width/2),int(y-p.height/2)),p)
def unstar(im):
    a=np.array(im); cx,cy,r=STAR; m=np.zeros(a.shape[:2],np.uint8)
    for y in range(-r,r+1):
        for x in range(-r,r+1):
            if (abs(x)/r)**.62+(abs(y)/r)**.62<=1.0: m[cy+y,cx+x]=255
    return Image.fromarray(cv2.inpaint(a,m,5,cv2.INPAINT_TELEA))
def bubble(im,box,t,kind,tx):
    """box=컷 영역(x0,y0,x1,y1)"""
    x0,y0,x1,y1=box; pw=x1-x0; k=3; lines=t.split('\n'); d0=ImageDraw.Draw(im)
    fs=42
    while max(tl(d0,l,F('ExtraBold',fs)) for l in lines)>pw-64: fs-=1
    f=F('ExtraBold',fs); lh=round(fs*1.24); tw=max(tl(d0,l,f) for l in lines)
    bw=min(pw-28,tw+52); bh=lh*len(lines)+38; cx=(x0+x1)/2; top=y0+16
    L=Image.new('RGBA',(pw*k,(y1-y0)*k),(0,0,0,0)); d=ImageDraw.Draw(L)
    a=((pw-bw)/2*k,16*k,(pw+bw)/2*k,(16+bh)*k); by=a[3]
    if kind=='b':
        d.rounded_rectangle(a,34*k,fill=(255,255,255,255),outline=INK,width=4*k)
        X=a[0]+(a[2]-a[0])*tx; tip=(X+(6 if tx<.5 else -6)*k,by+26*k)
        d.polygon([(X-15*k,by-5*k),(X+15*k,by-5*k),tip],fill=(255,255,255,255))
        d.line([(X-15*k,by-3*k),tip,(X+15*k,by-3*k)],fill=INK,width=4*k,joint='curve')
    else:
        d.rectangle(a,fill=(255,216,77,255),outline=INK,width=4*k)
    L=L.resize((pw,y1-y0),Image.LANCZOS); im.paste(L,(x0,y0),L); d=ImageDraw.Draw(im)
    y=top+19+fs*.93
    for l in lines: put(d,cx,y,l,f,INK,RED); y+=lh
logo=Image.open('brand/logo_typo_A.png').convert('RGBA'); bb=logo.getbbox(); logo=logo.crop(bb)
G=1020; GX=(W-G)//2; GY=226; sc=G/1568
for k,(t1,t2,cells) in enumerate(S):
    g=Image.open(f'{B}cand/g{k}.png').convert('RGB')
    g=unstar(g)
    for p in PL[k]: plate(g,*p)
    im=Image.new('RGB',(W,H),BGC); g=g.resize((G,G),Image.LANCZOS)
    for i in range(4):
        x0=round((28 if i%2==0 else 796)*sc); y0=round((28 if i<2 else 797)*sc); w=round(744*sc); h=round(742*sc)
        m=Image.new('L',(w*3,h*3),0); ImageDraw.Draw(m).rounded_rectangle((9,9,w*3-9,h*3-9),42,fill=255); m=m.resize((w,h),Image.LANCZOS)
        im.paste(g.crop((x0,y0,x0+w,y0+h)),(GX+x0,GY+y0),m)
    d=ImageDraw.Draw(im)
    s=76
    while max(tl(d,t1,F('Black',s)),tl(d,t2,F('Black',s)))>W-90: s-=1
    put(d,W/2,104,t1,F('Black',s),WH,YE); put(d,W/2,196,t2,F('Black',s),WH,YE)
    for i,(t,kd,tx) in enumerate(cells):
        x0=30 if i%2==0 else 798; y0=30 if i<2 else 799
        bubble(im,(round(GX+x0*sc)+3,round(GY+y0*sc)+3,round(GX+(x0+740)*sc)-2,round(GY+(y0+738)*sc)-2),t,kd,tx)
    d=ImageDraw.Draw(im)
    d.text((W-50,1276),'감사원 감사 결과를 만화로 재구성',font=F('SemiBold',24),fill=(130,130,130),anchor='rs')
    lh=34; lg=logo.resize((round(logo.width*lh/logo.height),lh),Image.LANCZOS)
    im.paste(lg,((W-lg.width)//2,1296),lg)
    im.save(f'{B}{k+2:02d}.jpg',quality=94)
