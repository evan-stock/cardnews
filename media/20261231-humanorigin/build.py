"""캡처 다듬기 + 두 집단 도식 + spec. 저장소 맨 위에서 실행."""
import json, sys
from PIL import Image, ImageDraw, ImageFont
D="media/20261231-humanorigin/"; C=D+"cand/"
F=lambda w,s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf",s)
def tweet(src,out,y0,y1,name_top=8,ul=()):
    a=Image.open(C+src).convert("RGB")
    ImageDraw.Draw(a).rectangle((1040,0,a.width,75),fill=(0,0,0)); ImageDraw.Draw(a).rectangle((0,0,110,17),fill=(0,0,0))
    h=a.crop((0,name_top,a.width,108)); b=a.crop((0,y0,a.width,y1)); P=36
    c=Image.new("RGB",(a.width+2*P-14,h.height+b.height+2*P+12),(0,0,0)); c.paste(h,(P-14,P)); c.paste(b,(P-14,P+h.height+12))
    d=ImageDraw.Draw(c)
    for x0,x1,y in ul: d.line((x0+P-14,y-y0+P+h.height+12,x1+P-14,y-y0+P+h.height+12),fill=(255,60,60),width=5)
    c.save(C+out)
tweet("x_pinker.png","c2.png",174,612,ul=[(16,556,216)])
tweet("x_scally_racist.png","c6.png",270,412,ul=[(16,612,362)])
tweet("x_scally95.png","c7.png",174,508,ul=[(38,1108,317)])
# 도식: 150만 년 전 갈라짐 → 30만 년 전 합쳐짐
S=2; W,H=1000*S,760*S
g=Image.new("RGB",(W,H),(255,255,255)); d=ImageDraw.Draw(g)
YE=(255,205,40); GR=(120,126,136); INK=(24,24,28)
def curve(pts,col,w):
    (x0,y0),(x1,y1)=pts
    for i in range(401):
        t=i/400; s=t*t*(3-2*t); x=x0+(x1-x0)*s; y=y0+(y1-y0)*t
        d.ellipse(((x-w/2)*S,(y-w/2)*S,(x+w/2)*S,(y+w/2)*S),fill=col)
curve([(500,120),(270,330)],YE,46); curve([(270,330),(500,570)],YE,46)
curve([(500,120),(730,330)],GR,20); curve([(730,330),(500,570)],GR,20)
d.rectangle((477*S,560*S,523*S,672*S),fill=INK)
def dot(x,y,r=30): d.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),fill=INK)
dot(500,120); dot(500,570)
def tx(x,y,t,w,s,col=INK,a="mm"): d.text((x*S,y*S),t,font=F(w,s*S),fill=col,anchor=a)
tx(500,48,"약 150만 년 전, 둘로 갈라짐","Black",40)
tx(200,310,"집단 A","Black",42,a="rm"); tx(200,362,"유전자의 약 80%","SemiBold",27,(80,84,92),"rm")
tx(790,310,"집단 B","Black",42,a="lm"); tx(790,362,"유전자의 약 20%","SemiBold",27,(80,84,92),"lm")
tx(560,585,"약 30만 년 전, 다시 섞임","Black",36,a="lm")
tx(500,712,"지금 살아 있는 모든 사람","Black",42)
g.save(C+"c4.png")
base={"theme":"light","box_w":1000,"cap_max_h":880,"sub_pos":"below","kind":"single","fit":"contain"}
def s(n,cap,src,sub,title,bg=(0,0,0),**k): return {**base,"box_bg":list(bg),"cap":C+cap,"src":src,"sub":sub,"title":title,"out":f"{D}{n:02d}.jpg",**k}
spec=[
 s(2,"c2.png","스티븐 핑커 엑스(2026.12.29) · 한국어 자동 번역 화면","12월 29일, 하버드대 스티븐 핑커 교수가 올린 글","하버드대 교수가 갑자기\n'아프리카 기원설'을 때렸다"),
 s(3,"c3.png",sys.argv[1] if len(sys.argv)>1 else "","우리가 교과서에서 배운 인류의 시작은","아프리카에서 태어나\n'전 세계'로 퍼졌다는 것",(255,255,255)),
 s(4,"c4.png","자료: 케임브리지대·네이처 제네틱스(2025.03)","그런데 2025년 케임브리지대가 DNA를 분석해 보니","조상은 한 집단이 아니라\n'두 집단'이 섞인 결과였음",(255,255,255)),
 s(5,"c5.png","언허드(2026.12) 기사 화면 · 주요 근거 논문은 정식 출판 전","이번에 핑커가 공유한 유전학자 라지브 칸의 글은 더 나갔다","둘 중 하나는 '아프리카 밖'에\n살았을 거라는 주장",cap_max_h=760),
 s(6,"c6.png","에일윈 스캘리 엑스(2026.12.31) · 한국어 자동 번역 화면","그러자 엑스엔 ‘흑인은 다른 종’이라는 글까지 쏟아졌다","케임브리지 논문 쓴 연구자도\n질색한 '인종차별' 글들"),
 s(7,"c7.png","에일윈 스캘리 엑스(2026.12.30) · 한국어 자동 번역 화면","그가 헷갈리는 사람들을 위해 직접 정리한 답은","모든 사람 조상 95% 이상은\n6만 년 전 '아프리카'에 있었다",body="(즉, ‘흑인은 다른 종’이라는 말은 틀렸습니다)"),
]
json.dump(spec,open(D+"spec_light.json","w"),ensure_ascii=False,indent=1)
json.dump([{"out":D+"08.jpg","sub":"누리꾼 반응","title":"","note":"온라인 커뮤니티 반응(2026.12.30)","items":[
 "과학 특징 하나도 안과학적임. 맨날 말이 바뀜",
 "아예다른종인데 교배가 어떻게됨 말장난 ㄴㄴ",
 "이미 똑같은 호모사피엔스 종이라고 결론난건데 갑자기 근들갑 머노?",
 "주장의 근거는 빈약하지만 반박 근거는 차고 넘치는 개소리",
 "아프리카에서 인류 나온거 부정할거면 차라리 조물주가 찰흙빚어서 인간 만들었다고 믿어라"]}],open(D+"react.json","w"),ensure_ascii=False,indent=1)
