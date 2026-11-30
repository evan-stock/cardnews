# 기사 전체 캡처(cand/*.jpg, 데스크 2x)에서 필요한 부분만 잘라 흰 여백으로 이어 붙인다.
from PIL import Image
D='media/20261130-shoe/cand/'
def ov(name, s, boxes, out, pad=(40,30), gap=36, same_w=False):
    im=Image.open(D+name+'.jpg').convert('RGB'); k=1/s
    parts=[im.crop(tuple(int(v*k) for v in b)) for b in boxes]
    if same_w:
        mw=max(q.width for q in parts); parts=[q.resize((mw,round(q.height*mw/q.width)),Image.LANCZOS) if q.width<mw else q for q in parts]
    W=max(p.width for p in parts)+2*pad[0]
    H=sum(p.height for p in parts)+gap*(len(parts)-1)+2*pad[1]
    c=Image.new('RGB',(W,H),'white'); y=pad[1]
    for p in parts: c.paste(p,(pad[0],y)); y+=p.height+gap
    c.save(D+out,quality=92); print(out,c.size)
# 경기일보: 제목 + '20년 전해졌다' + '예비 운동화'
ov('kyeonggi',0.208333,[(70,40,385,78),(70,565,380,616)],'c_kyeonggi.jpg')
# 세계일보: 제목 + 발언 문단
ov('segye',0.219298,[(0,140,495,186),(15,632,320,673)],'c_segye.jpg')
# 연합(네이트): 사진 + 사진설명
ov('kyeonggi',0.208333,[(74,195,378,396),(74,402,378,424)],'c_yna.jpg',gap=14)
# 인싸잇: 깨끗한 상태 + 로바 가수분해
ov('mediawatch',0.204918,[(15,565,343,596),(15,609,343,651)],'c_mw_clean.jpg')
# 인싸잇: 서민 코스프레 + 2024 빈곤 코스프레
ov('mediawatch',0.204918,[(15,664,343,708),(15,723,343,781)],'c_mw_show.jpg')
# 매일신문: 2024 구두 사진 + 설명 + 비서실 문단
ov('imaeil',0.210084,[(40,868,325,1093)],'c_imaeil.jpg')
