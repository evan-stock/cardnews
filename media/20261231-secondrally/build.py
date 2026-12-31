"""20261231-secondrally 전체 장. 저장소 맨 위에서 python3 media/20261231-secondrally/build.py"""
import json, os, subprocess, sys; os.environ["KX"]="40"
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,"scripts")
D="media/20261231-secondrally/"; C=D+"cand/"; YE=(255,216,77)
F=lambda w,z: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf",z)
def sub(n,box,lines,out):
    im=Image.open(C+n).convert("RGB").crop(box); im=im.resize((1600,round(im.height*1600/im.width)),Image.LANCZOS)
    if lines:
        im=im.convert("RGBA"); W,H=im.size; g=Image.new("L",(1,H),0)
        for y in range(int(H*.55),H): g.putpixel((0,y),int(170*(y-H*.55)/(H*.45)))
        im=Image.alpha_composite(im,Image.merge("RGBA",[Image.new("L",(W,H),0)]*3+[g.resize((W,H))])); d=ImageDraw.Draw(im); ft=F("ExtraBold",84)
        for i,t in enumerate(lines):
            y=H-62-(len(lines)-1-i)*112; sg=[(x,k%2) for k,x in enumerate(t.split("'")) if x]; x=(W-sum(d.textlength(a,font=ft) for a,_ in sg))/2
            for a,h in sg: d.text((x,y),a,font=ft,fill=YE if h else (255,255,255),stroke_width=6,stroke_fill=(0,0,0),anchor="ls"); x+=d.textlength(a,font=ft)
    im.convert("RGB").save(C+out)
sub("plan.png",(40,0,1290,820),["1월 8일 '2차 총궐기'로","여의도를 다시 찾을 것입니다"],"p2.png")
sub("crowd.png",(0,0,987,650),None,"p3.png")
sub("kim.png",(226,0,1456,819),["'가점'을 많이 드려야 되겠다"],"p4.png")
sub("ask.png",(60,0,1290,819),["공천 가점을 주는 것이","'국민 주권'입니까?"],"p5.png")
sub("demand.png",(60,0,1290,819),None,"p6.png")
sub("mulmit.png",(60,0,1290,819),["저희는 절대 '물밑'에서","만날 생각 없고"],"p7.png")
J="영상: JTBC News 유튜브(2026.12.31)"
L=[("p2",J,"","'1월 5일'까지 그대로면\n'8일 오후 5시' 다시 여의도",""),
("p3","영상: 유튜브 을지문TV(2026.12.23) / 8,500명은 주최 측 추산","","이미 '8,500명'이 행진했고\n'80여 개' 대학이 규탄 가결",""),
("p4","영상: 민주당티비 유튜브(2026.12.29)","","탄핵 앞장선 의원 '가점' 꺼낸 김민석\n31일엔 '탄핵 가점' 아니라고 해명",""),
("p5",J,"","징계·가점 꺼내고 대화하자니\n성대 총학생회장 '언어도단'",""),
("p6",J,"","요구는 탄핵소추 '즉각 철회'\n대통령·의장 '입장 표명'",""),
("p7",J,"","민주당 만나도 '몰래'는 없다\n학생들 '다 보는 데서'만","")]
sp=[dict(theme="light",kind="single",fit="contain",box_w=1000,cap_max_h=880,box_bg=[255,255,255],cap=C+c+".png",src=s,sub=b,title=t,body=bd,out=f"{D}{i:02d}.jpg") for i,(c,s,b,t,bd) in enumerate(L,2)]
json.dump(sp,open(D+"spec_light.json","w"),ensure_ascii=False,indent=1)
json.dump([dict(out=D+"08.jpg",sub="누리꾼 반응",title="",note="온라인 커뮤니티 반응(2026.12.31)",items=["시간지난다고 수그러들지 않을듯ㄷㄷㄷ","이번에 확실히 강하게나가야함","2030이 뒤집을 수 있는 마지막 기회 일수도 있음","학생들은 발벗고 나서는구나 진짜 고생많다","겨울이라 진짜 힘들텐데 힘내라"])],open(D+"react.json","w"),ensure_ascii=False,indent=1)
r=lambda *a: subprocess.run(["python3",*a],check=True)
r("scripts/cover_lay_one.py",C+"cover_group.png",D+"01.jpg","시간 끌면 '식을 줄' 알았나","총학들 '2차 총궐기' 경고","“오만하게|생각하지 마십시오”","800")
if "spec" in sys.argv: sys.exit()
r("scripts/video_cap_card.py",D+"spec_light.json"); r(D+"video.py"); r("scripts/react_light.py",D+"react.json"); r("scripts/preview_sheet.py",D)
