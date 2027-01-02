# 안쪽 장(2~9) 새 디자인: 위 큰 사진 + 큰 제목 + 큰 본문. python3 inner.py
import glob,base64,io,sys
from PIL import Image
import subprocess
M='media/20270102-leejiyoung2/'; C=M+'cand/'
R='/tmp/claude-tool-results/*/mcp-claude-in-chrome-blob-'
def grab(k,x0,out):
    import os
    if os.path.exists(C+out): return
    i=Image.open(glob.glob(R+k+'*')[0]).convert('RGB').crop((x0+2,47,x0+1101,665))
    i.resize((i.width*2,i.height*2),Image.LANCZOS).save(C+out)
for a in [('1798864459426-czjf5b',232,'y_board.png'),('1798864459426-dyaesw',232,'y_gap.png'),('1798864459426-47wenn',232,'y_book.png'),
 ('1798864475198-ho3w8m',68,'l_month.png'),('1798864475199-vz2ul0',68,'l_year.png'),('1798864475199-i28c5g',68,'l_weak.png'),
 ('1798864487990-ir6b00',232,'l_meal.png'),('1798864487991-lp7nrn',232,'l_book.png')]: grab(*a)
def b(p): 
    i=Image.open(p); f=io.BytesIO(); i.save(f,'PNG'); return 'data:image/png;base64,'+base64.b64encode(f.getvalue()).decode()
F=glob.glob('fonts/Pretendard*')+glob.glob('**/Pretendard*.[ot]tf',recursive=True)
W={'Medium':500,'SemiBold':600,'Bold':700,'ExtraBold':800,'Black':900}; ff=''
for w,n in W.items():
    p=[x for x in F if x.endswith(('-%s.otf'%w,'-%s.ttf'%w))]
    if p: ff+="@font-face{font-family:P;font-weight:%d;src:url(data:font/otf;base64,%s)}"%(n,base64.b64encode(open(p[0],'rb').read()).decode())
lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); f=io.BytesIO(); lg.save(f,'PNG'); LG='data:image/png;base64,'+base64.b64encode(f.getvalue()).decode()
CSS=ff+'''*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;background:#0b0b0e;font-family:P;color:#fff;position:relative;overflow:hidden;word-break:keep-all;letter-spacing:-.02em}
.ph{position:absolute;left:0;top:0;width:1080px;overflow:hidden}.ph img{position:absolute;width:100%}
.ph:after{content:"";position:absolute;left:0;right:0;bottom:0;height:36px;background:linear-gradient(transparent,#0b0b0e)}
.half:after{height:200px;background:linear-gradient(transparent,rgba(0,0,0,.75))}
.cap{position:absolute;left:0;right:0;bottom:34px;text-align:center;font-weight:800;font-size:52px;z-index:2;text-shadow:0 0 8px #000,0 3px 10px #000;-webkit-text-stroke:7px #000;paint-order:stroke fill}
.src{position:absolute;right:26px;top:22px;font-weight:600;font-size:24px;color:#fff;opacity:.85;text-shadow:0 0 6px #000,0 0 6px #000;z-index:3}
.tx{position:absolute;left:64px;right:64px}.n{display:inline-block;background:#FFD84D;color:#111;font-weight:900;font-size:38px;border-radius:12px;padding:6px 20px;margin-bottom:20px}
h1{font-weight:900;font-size:76px;line-height:1.2;letter-spacing:-.035em}em{font-style:normal;color:#FFD84D}
p{font-weight:600;font-size:43px;line-height:1.42;color:#dcdce2;margin-top:22px}
.q{background:#fff;color:#111;font-weight:800;font-size:42px;line-height:1.35;border-radius:24px;padding:24px 32px;margin-top:26px;display:inline-block}
.lg{position:absolute;left:0;right:0;bottom:38px;text-align:center}.lg img{height:40px}'''
def ph(img,top,h,y=0,cls='',cap='',src=''):
    return f'<div class="ph {cls}" style="top:{top}px;height:{h}px"><img src="{b(C+img)}" style="top:{y}px">'+(f'<div class="src">{src}</div>' if src else '')+(f'<div class="cap">{cap}</div>' if cap else '')+'</div>'
def tx(top,n,h,p='',q=''):
    return f'<div class="tx" style="top:{top}px">'+(f'<div class="n">이유 {n}</div>' if n else '')+f'<h1>{h}</h1>'+(f'<p>{p}</p>' if p else '')+(f'<div class="q">{q}</div>' if q else '')+'</div>'
L="영상: 유튜브 '이지영'"; Y="영상: 유튜브 '대한아재협회'"
def bar(top,name,w,won,c,tc):
    return f'<div style="position:absolute;left:64px;top:{top}px;font-weight:800;font-size:44px">{name}</div><div style="position:absolute;left:64px;top:{top+70}px;width:{w}px;height:150px;background:{c};border-radius:18px;color:{tc};font-weight:900;font-size:84px;line-height:146px;padding-left:30px;white-space:nowrap">{won}</div>'
S={
2:ph('l_year.png',0,606,0,src=L)+tx(645,0,"수강권 다시 안 팔면<br><em>인강 중단</em>한다던 이지영","이투스가 월 1만7천 원 개인 수강권을 끊자<br>나온 선언이었다. 학생들이 “조금이라도 더<br>저렴한 비용으로” 듣게 하겠다는 게 명분이었고<br>이투스는 나흘 만에 판매를 재개했다"),
3:ph('y_board.png',0,606,0,src=Y)+tx(665,0,"그런데 1월 1일<br><em>43만 회</em> 저격 영상이 떴다","돈 버는 건 문제가 아닌데, 학생을 위한<br>희생처럼 포장한 게 위선이라는 내용이다.<br>이 영상 뒤로 이지영 채널에도 비판이 몰렸다"),
4:ph('l_month.png',0,400,-95,'half','“<em>월 17,000원</em> 수준으로 제 모든 강의를”',L)+ph('l_year.png',400,400,-95,'half','“<em>46만 원</em>짜리 연간 패스”')+tx(835,1,"자기 건 <em>월 가격</em>으로<br>회사 건 <em>연 가격</em>으로 말했다",q="나는 48만원 vs 1만7천원 인 줄 알았는데ㅋㅋㅋ"),
5:tx(90,2,"둘 다 1년으로 맞추면<br>한 과목에 <em>21만 원</em>")+bar(420,"이지영 한 명",416,"21만 원","#FFD84D","#111")+bar(690,"국·수·영·탐구 전 과목",952,"48만 원","#3a3a42","#fff")+'<div class="tx" style="top:960px"><p>전 과목 가격의 44%를 내고 한 명만 듣는 셈.<br>“학생 생각한다면서 이렇게 비싸요?”라는<br>댓글이 인기순 위쪽으로 올라왔다</p></div>',
6:ph('y_book.png',0,606,0,src=Y)+tx(650,3,"교재까지 사면 <em>42만 원</em>")+'''<div style="position:absolute;left:64px;right:64px;top:850px;display:flex;align-items:center;justify-content:space-between;font-weight:900;font-size:60px"><div class="bx">강의<b>21만</b></div>+<div class="bx">교재<b>21만</b></div>=<div class="bx y">합계<b>42만</b></div></div><style>.bx{width:262px;height:190px;border-radius:22px;background:#26262d;text-align:center;font-size:40px;font-weight:700;padding-top:24px}.bx b{display:block;font-size:78px;font-weight:900;line-height:1.15}.y{background:#FFD84D;color:#111}</style><div class="tx" style="top:1050px"><p>학생을 위한다면 교재는 왜 비싸게 파냐는 지적.<br>전 과목 수강권도 교재는 따로 사야 한다</p></div>''',
7:ph('l_weak.png',0,400,-95,'half','“한 명의 강사가 거대 인강 플랫폼에”',L)+ph('y_gap.png',400,400,-118,'half','“그 시장에서는 <em>스타 강사가 갑</em>이야”',Y)+tx(835,4,"약자가 아니라 <em>갑</em>이라는 지적","조건을 안 맞춰 주면 다른 회사로 옮길 수 있는<br>1타가 더 세다는 것. 실제로 이투스는<br>하루 만에 사과하고 나흘 만에 물러섰다"),
8:ph('l_meal.png',0,606,0,src=L)+tx(665,5,"밥도 못 먹었다는 호소에<br><em>위선</em>이라는 말까지 나왔다",q="돈은 많이 벌고 싶고<br>착한 사람도 되고 싶고ㅋㅋㅋㅋ 하나만 해라"),
9:'<div class="tx" style="top:90px"><h1><em>뒤집힌</em> 댓글창</h1></div><div class="tx" style="top:225px">'+''.join(f'<div class="q" style="display:block;margin-top:18px;font-size:44px">{t}</div>' for t in ["헐.. 여론 완전 뒤집혔네...<br>실망이에요 이지영쌤...","와 이 얘기를 드디어 하는구나.<br>나만 느낀게 아니었네 ㅋㅋ","17,000원 내고 한과목 보다<br>40,000원 내고 전과목 듣는게 좋지","내가 17,000원에 꽂혀서<br>좋은 강사인 줄 알았네","간단하게 갑이신데<br>을 포지션을 취한게 이상한거임"])+'<p style="font-size:28px;text-align:center;color:#9a9aa2;margin-top:20px">유튜브 \'이지영\'·\'대한아재협회\' 영상 댓글</p></div>',
}
H='/tmp/lj_html/'; import os; os.makedirs(H,exist_ok=True)
for n,h in S.items(): open(H+f'{n:02d}.html','w').write(f'<!doctype html><meta charset=utf8><style>{CSS}</style>{h}<div class="lg"><img src="{LG}"></div>')
open(H+'r.js','w').write("""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const n of %s){await p.goto('file://%s'+n+'.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'%s'+n+'.jpg',type:'jpeg',quality:95});}await b.close()})()"""%([f'{n:02d}' for n in S],H,os.path.abspath(M)+'/'))
subprocess.run(['node',H+'r.js'],check=True)
