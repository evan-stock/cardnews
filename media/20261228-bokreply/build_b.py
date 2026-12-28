"""8·9장 B안: 블라인드 글 뒷부분을 원문 그대로 옮긴 글 상자. 저장소 맨 위에서 실행. → 08b.jpg, 09b.jpg"""
import json,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
M="media/20261228-bokreply/";C=M+"cand/";RED=(226,32,32)
F=ImageFont.truetype("assets/fonts/Pretendard-Medium.otf",41);S="한국은행 직원 블라인드 글 일부(2026.12.28)"
def card(paras,out):   # [밑줄] 표시한 부분에 빨간 밑줄
    LH=66;GAP=40;h=2*44+sum(len(p)*LH for p in paras)+GAP*(len(paras)-1)
    im=Image.new("RGB",(1000,h),"white");d=ImageDraw.Draw(im);y=44;on=False
    for p in paras:
        for l in p:
            x=52
            for ch in l.replace("[","\0[\0").replace("]","\0]\0").split("\0"):
                if ch in "[]" and ch: on=ch=="[";continue
                w=d.textlength(ch,font=F)
                if on and ch.strip(): d.line((x,y+57,x+w,y+57),fill=RED,width=5)
                d.text((x,y+48),ch,font=F,fill=(30,30,34),anchor="ls");x+=w
            assert x<=960,(l,x);y+=LH
        y+=GAP
    im.save(C+out)
card([["[부산에서 서울까지 헬기를 타고 이송되셨던]","[대통령님의 눈에는 그나마 세종이 나아 보이실지]","[모르겠습니다만,] 저희는 생각이 다릅니다."],
      ["정부가 지금과 같은 방식으로 한국은행 본점을","이전하겠다고 한다면, 저희는 그 목적지가","[서울 강남 한복판이라 하더라도 단호히 반대할]","[것입니다.]"]],"p8b.png")
card([["대통령께서 X에 글을 남기시느라 [미처 확인하지]","[못하신 듯하여,] 같은 라디오 인터뷰에서","위원장이 한 발언을 하나 더 소개해 드립니다."],
      ["“물론 어느 특정 지역이 금융중심지가 돼서","중앙은행이 거기서 일하는 것이 [국민들께 이로우면]","[정부가 가라고 하지 않더라도 저희가 국민들을]","[위해서 갑니다.]”"]],"p9b.png")
rows=[("08b","p8b","'그나마 세종이 가장 낫다'는 말에는","'헬기' 이송까지 꺼내며\n강남이라도 반대라는 직원"),("09b","p9b","그리고 글 맨 끝에 붙인 한마디","대통령이 '못 보신 듯'하다며\n위원장 발언까지 첨부함")]
json.dump([{"theme":"light","kind":"single","fit":"contain","box_w":1000,"cap_max_h":900,"box_bg":[255,255,255],"cap":C+c+".png","src":S,"sub":b,"title":t,"out":M+k+".jpg"} for k,c,b,t in rows],open("/tmp/spec_b.json","w"),ensure_ascii=False)
subprocess.run([sys.executable,"scripts/video_cap_card.py","/tmp/spec_b.json"],check=True)
# 비교: 위 A(지금 안), 아래 B
w,h=720,900;o=Image.new("RGB",(110+2*(w+20),2*(h+20)+20),(120,122,128));d=ImageDraw.Draw(o);f=ImageFont.truetype("assets/fonts/Pretendard-Black.otf",72)
for r,(n,fs) in enumerate((("A",("08","09")),("B",("08b","09b")))):
    y=20+r*(h+20);d.text((55,y+h/2),n,font=f,fill="white",anchor="mm")
    for i,k in enumerate(fs): o.paste(Image.open(M+k+".jpg").convert("RGB").resize((w,h),1),(110+i*(w+20),y))
o.save(M+"compare_8_9.jpg",quality=92)
