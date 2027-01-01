# 저장소 맨 위에서: python3 media/20270101-semuacc/build.py
import json,subprocess,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
D="media/20270101-semuacc/";C=D+"cand/"
F=lambda w,s:ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf",s)
# 표지 배경: 누끼 + 그림자
import os
if not os.path.exists(C+"cover_bg.png"):
  from rembg import remove,new_session
  im=Image.open(C+"c46.png").convert("RGB").crop((760,0,2910,2688)).resize((1080,1350),Image.LANCZOS)
  m=remove(im,session=new_session("u2net_human_seg"),only_mask=True).filter(ImageFilter.GaussianBlur(1.2))
  bg=ImageEnhance.Brightness(im).enhance(.80)
  sh=Image.new("L",im.size,0);sh.paste(m.point(lambda v:int(v*.75)),(18,14));sh=sh.filter(ImageFilter.GaussianBlur(22))
  bg=Image.composite(Image.new("RGB",im.size),bg,sh)
  m.save(C+"mask.png");Image.composite(im,bg,m).save(C+"cover_bg.png")
env=dict(os.environ,KX=os.environ.get("KX","560"))
subprocess.run([sys.executable,"scripts/cover_lay_one.py",C+"cover_bg.png",D+"01a.jpg","세무사 '수석'의 비결","AI 계정 '20여개' 돌려막기","\"이 짓 할바에 그 시간에|공부를 했으면..\"","800"],check=True,env=env)
# 3장 그림: 계정 20칸
S=2;g=Image.new("RGB",(1000*S,640*S),"white");d=ImageDraw.Draw(g)
def ct(x,y,t,f,c): d.text((x*S,y*S),t,font=f,fill=c,anchor="mm")
for i in range(20):
  r,c=divmod(i,5);x=40+c*188;y=40+r*142;b=(x*S,y*S,(x+168)*S,(y+120)*S)
  st=0 if i<7 else 1 if i==7 else 2
  d.rounded_rectangle(b,16*S,fill=[(232,232,234),(255,216,77),(255,255,255)][st],outline=[(232,232,234),(24,24,28),(205,206,210)][st],width=[2,4,2][st]*S)
  ct(x+84,y+42,f"계정 {i+1}",F("Black",32*S),[(160,162,168),(24,24,28),(60,62,68)][st])
  ct(x+84,y+84,["한도 도달","이어서 사용","대기"][st],F("SemiBold",24*S),[(200,60,60),(24,24,28),(150,152,158)][st])
g.save(C+"g3.png")
A=dict(theme="light",kind="single",fit="contain",box_w=1000,cap_max_h=720,sub_pos="below",box_bg=[255,255,255])
L=[dict(A,cap=C+"c47.png",src="사진: 한겨레(2026.11.17 경찰 출석)",sub="“공범은 없다”던 세무냥이, 경찰이 파악해 보니",title="빌려 쓴 AI 계정 주인은\n'여친과 가족'이었다",out=D+"02.jpg"),
 dict(A,cap=C+"g3.png",src="이해를 돕기 위한 그림 / 중앙일보(2027.01.01) 보도 참고",sub="풀어야 할 객관식만 160문항, AI가 멈추면 끝",title="계정 하나가 막혀도\n다음 계정으로 '이어서'",out=D+"03.jpg"),
 dict(A,cap=C+"c24.png",cap_crop=[0,90,1200,885],src="사진: 연합뉴스(2026.12.03 법원 출석)",sub="경찰은 이걸 11월 구속영장 신청서에도 적었지만",title="법원은 도주 우려 없다며\n구속영장 '기각'",out=D+"04.jpg"),
 dict(A,cap=C+"c33.png",src="사진: SBS(2026.12.03 법원 출석)",sub="그로부터 26일 뒤 여친 집을 압수수색한 경찰",title="커닝인 걸 '알고도'\n계정을 빌려줬다고 판단",out=D+"05.jpg")]
json.dump(L,open(D+"spec.json","w"),ensure_ascii=False,indent=1)
subprocess.run([sys.executable,"scripts/video_cap_card.py",D+"spec.json"],check=True)
json.dump([dict(out=D+"06.jpg",sub="누리꾼 반응",title="",note="네이버 뉴스 댓글(2027.01.01)",items=["이 짓 할바에 그 시간에 공부를 했으면 자기 실력으로 합격했겠다.","여럿 인생 힘들게 만드네","열심히 공부해서 합격할 생각은 안 하고 어떻게든 붙고 보자는 못된 심리.","부정행위도 아무나 하는것이 아니군. 매우 어려운 과정이네.","정정당당하게 의자에 엉덩이 붙이고 공부한 사람만 바보가 되는 아이러니한 세상..."])],open(D+"react.json","w"),ensure_ascii=False,indent=1)
subprocess.run([sys.executable,"scripts/react_light.py",D+"react.json"],check=True)
subprocess.run([sys.executable,"scripts/preview_sheet.py",D],check=True)
