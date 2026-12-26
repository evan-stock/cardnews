import json
from PIL import Image, ImageDraw, ImageFont
T="/tmp/claude-tool-results/173d994a-d4a3-599d-aae3-2cb82c83e141/mcp-claude-in-chrome-blob-"; C="media/20261226-wibyeong/cand/"; D="media/20261226-wibyeong/"
o=lambda p: Image.open(T+p).convert("RGB")
a,b=o("1798284179955-w5d25g-afde0dd1.png"),o("1798284179956-nq39tv-303f1453.png")
k=1231/1080; off=round(491.508*k)
im=Image.new("RGB",(1231,off+980)); im.paste(b,(0,off)); im.paste(a.crop((0,0,1231,900)),(0,0))
im.save(C+"ai_full.png")
im.crop(tuple(round(v*k) for v in (4,0,936,1165))).save(C+"cover_v2.png")
o("1798284019491-q7ehwz-96fddeab.jpg").crop((0,0,1432,738)).save(C+"anchor.jpg",quality=95)
o("1798284019492-z325w7-0c0afa3f.jpg").crop((0,40,1432,690)).save(C+"expert.jpg",quality=95)
o("1798284057834-ck9ttn-fc27abda.jpg").crop((0,26,1343,804)).save(C+"eok.jpg",quality=95)
s=Image.new("RGB",(1080,1350))
s.paste(o("1798284019491-uw86wc-277229dd.jpg").crop((40,0,1339,812)).resize((1080,675),Image.LANCZOS),(0,0))
s.paste(o("1798284019491-pr6fq9-a909cf68.jpg").crop((97,0,1396,812)).resize((1080,675),Image.LANCZOS),(0,675))
d=ImageDraw.Draw(s,"RGBA"); f=ImageFont.truetype("assets/fonts/Pretendard-SemiBold.otf",22); t="영상: TV조선 뉴스9(2026.12.25)"
w=d.textlength(t,font=f); d.rectangle((1080-w-34,637,1080,675),fill=(0,0,0,120)); d.text((1080-w-17,643),t,font=f,fill=(255,255,255,235))
s.save(D+"03.jpg",quality=93)
o("1798284229359-cy2dza-bf8012e2.png").crop((0,0,900,965)).save(C+"comments.png")
q=Image.new("RGB",(1100,965),(255,255,255)); q.paste(Image.open(C+"comments.png"),(40,0)); q.save(C+"comments.png")
TV="영상: TV조선 뉴스9(2026.12.25)"
S=[("02","anchor.jpg",TV,"내년부터 육군 학교기관 2곳에서","현역 병사 옆에\n'민간 경비원'도 같이 선다"),
("04","gun.jpg",TV,"그럼 총은? 시범사업 동안에는","총은 '현역만' 든다\n민간 경비원에겐 '안 준다'"),
("05","flag.jpg","영상: TJB / 뉴시스(2026.03.13) 보도","그런데 지난겨울엔 일부 부대 현역들까지","총 대신 '삼단봉' 들었다가\n논란 커지자 '철회'했다"),
("06","expert.jpg",TV,"이번에도 우려가 나온다. 부대 문을 지키는 일은","군사 보안, 작전 태세와\n'직결되는 문제'라는 지적"),
("07","gate.jpg",TV,"그럼 누가 뚫고 들어오면? 육군이 내놓은 보완책은","감시장비 돌리고\n상황 터지면 '군이 출동'"),
("08","eok.jpg","영상: JTBC 뉴스룸 / 경향신문(2026.12.21) 보도","사람이 모자라니 '선택적 모병제'까지 추진 중인데".replace("'",""),"3년 복무하면 1억?\n절반은 '본인 저축'"),
("09","comments.png","TV조선 유튜브 영상 댓글(2026.12.26)","이 소식을 본 누리꾼들은","벌써 '혈압 상승' 중")]
json.dump([{"theme":"light","box_w":1000,"cap_max_h":880,"sub_pos":"below","box_bg":[255,255,255],"kind":"single","fit":"contain","cap":C+c,"src":s_,"sub":u,"title":t_,"out":f"{D}{n}.jpg"} for n,c,s_,u,t_ in S],open(D+"spec_light.json","w"),ensure_ascii=False,indent=1)
