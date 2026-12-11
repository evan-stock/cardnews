"""빨간 밑줄(226,32,32, 두께 5, 글자 아래 6px) 캡처 만들기 — 규칙 2026.12.06"""
from PIL import Image, ImageDraw
RED=(226,32,32)
def ul(im, lines):
    d=ImageDraw.Draw(im)
    for x0,x1,ybot in lines:
        y=ybot+6; d.rectangle((x0,y,x1,y+4),fill=RED)
    return im
C='media/20261211-aisearch/cand/'
h=Image.open(C+'byline_head.png').convert('RGB')
# 제목 + 첫 문단만(기자줄·날짜·구글 버튼 잘라냄)
t=h.crop((0,10,1359,92)); p=h.crop((0,325,1359,530))
p=ul(p,[(330,1170,370-325),(0,1325,417-325),(0,140,467-325),(140,790,517-325)])
out=Image.new('RGB',(1359,t.height+30+p.height),(248,246,242)); out.paste(t,(0,0)); out.paste(p,(0,t.height+30))
out.save(C+'cap_byline_head.jpg',quality=95)
f=Image.open(C+'byline_flat.png').convert('RGB').crop((0,0,1316,700))
f=ul(f,[(1165,1300,79),(0,775,128),(848,1182,230),(210,1295,630)])
f.save(C+'cap_byline_flat.jpg',quality=95)
