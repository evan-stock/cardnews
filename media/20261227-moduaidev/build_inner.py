"""안쪽 장(6번 흰 배경). 저장소 맨 위에서 실행. 기준 docs/examples/20261226-hwjai."""
import json, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
M="media/20261227-moduaidev/"; C=M+"cand/"
src=Image.open(C+"blind_post.jpg").convert("RGB")
b=(262,78,345,112); w,h=b[2]-b[0],b[3]-b[1]   # 아이디 모자이크
src.paste(src.crop(b).resize((7,3),Image.BOX).resize((w,h),Image.NEAREST),b[:2])
def part(n,y0,y1,lines=(),pad=44):
    im=src.copy(); d=ImageDraw.Draw(im)
    for x0,x1,y in lines: d.line((x0,y,x1,y),fill=(226,32,32),width=4)
    im=im.crop((0,y0,900,y1)); a=np.asarray(im.convert("L"))<235; ys,xs=np.where(a)
    im=im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
    o=Image.new("RGB",(im.width+2*pad,im.height+2*pad),"white"); o.paste(im,(pad,pad)); o.save(C+n+".png")
part("p3",20,565,[(160,655,500)])
part("p4",605,835,[(118,842,774),(47,205,829)])
part("p5",880,1055,[(133,480,940),(257,622,995)])
part("p6",1105,1272,[(395,842,1215),(47,455,1270)])
part("p7",1272,1440,[(375,848,1325),(47,745,1435)])
t=Image.open(C+"tweet_src.png").convert("RGB"); ImageDraw.Draw(t).rectangle((1110,0,1188,60),fill=(0,0,0)); t=t.crop((0,0,1188,268))
o=Image.new("RGB",(1188+20,268+50),(0,0,0)); o.paste(t,(10,25)); o.save(C+"p2.png")
B="블라인드 게시글"
rows=[("02","p2",1000,"이재명 대통령 SNS(12.25)","대통령까지 직접 나서서\n'클로드' 안 부럽다고 응원함"),
 ("03","p3",940,B,"그런데 블라인드에\n'개발 참여자'라는 사람 등판"),
 ("04","p4",960,B,"오픈 '한 달 전'까지\n기획안도 못 정했다고 함"),
 ("05","p5",960,B,"'3주' 전에야 개발 시작\n자체 모델은 품질 미달이었다고"),
 ("06","p6",960,B,"그럼 클로드라도 쓰자니까\n'결재' 올리라며 시간만 끎"),
 ("07","p7",960,B,"결국 '내돈내산' 클로드로\n간신히 오픈했다는 결말ㅋㅋ")]
json.dump([{"theme":"light","kind":"single","fit":"contain","box_w":w,"cap_max_h":860,"box_bg":[0,0,0] if n=="p2" else [255,255,255],
 "cap":C+n+".png","src":s,"sub":"","title":t,"out":M+k+".jpg"} for k,n,w,s,t in rows],open(M+"spec_light.json","w"),ensure_ascii=False,indent=1)
json.dump([{"sub":"누리꾼 반응","items":["수천억짜리 사업에서 결국 일개 개발자 한명이 구독한 개인용 클코 플랜으로 개발된거임?ㅋㅋㅋㅋㅋ",
 "외국 유료모델의 90%수준 내는 ai를\n3주만에 만들라고 시킨거냐","이걸 또 외주를 준거야?","외주도 클로드한테 외주준거란거임?",
 "다 알죠. 실무자들은 죄가 없다는걸\n너무 마음쓰지마세요"],"title":"","note":"온라인 커뮤니티 반응(2026.12.27)","out":M+"08.jpg"}],open(M+"react.json","w"),ensure_ascii=False,indent=1)
subprocess.run([sys.executable,"scripts/video_cap_card.py",M+"spec_light.json"],check=True)
subprocess.run([sys.executable,"scripts/react_light.py",M+"react.json"],check=True)
