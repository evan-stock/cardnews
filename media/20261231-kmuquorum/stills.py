"""2장 가결 화면, 4장 의장석 두 장면(위 원본은 펨코에 올라온 매일신문 생중계 화면), 6장 그래프."""
import json, subprocess
from PIL import Image
C="media/20261231-kmuquorum/cand/"
subprocess.run(["ffmpeg","-v","error","-y","-ss","30","-i","/home/user/src/kmuquorum-h_y1.mp4","-frames:v","1",C+"vote.png"],check=True)
Image.open(C+"vote.png").crop((88,104,1200,720)).save(C+"vote_c.png")
a=Image.open("/tmp/k/p_c06c.img").convert("RGB").crop((205,45,1085,706)); b=Image.open("/tmp/k/p_f6bc.img").convert("RGB").crop((60,60,879,1230))
h=700; a=a.resize((round(a.width*h/a.height),h),Image.LANCZOS); b=b.resize((round(b.width*h/b.height),h),Image.LANCZOS)
aw=1000-b.width-8; x=(a.width-aw)//2; o=Image.new("RGB",(1000,h),(255,255,255)); o.paste(a.crop((x,0,x+aw,h)),(0,0)); o.paste(b,(aw+8,0)); o.save(C+"desk.png")
S=[dict(cap=C+"vote_c.png",src="화면: 계명대 교육방송국 KMBS 생중계(2026.12.29)",sub="12월 29일 밤, 계명대 학생총회",title="조희대 탄핵소추 규탄안은\n'99.5%' 찬성으로 통과",out="02"),
 dict(cap=C+"desk.png",src="화면: 매일신문 생중계 / 온라인 커뮤니티(2026.12.29)",sub="기다렸어야 한다는 항의가 쏟아지던 그 시각, 총학은",title="AI한테 '폐회 무효' 되냐고\n물어보는 장면까지 잡힘",out="04"),
 dict(cap=C+"chart.png",src="자료: 매일신문 보도(2026.12.29~31)",sub="첫 밤을 새우고 정회, 다음 날 저녁 다시 열었는데",title="모인 학생은 고작 '383명'\n처음부터 다시 모아야 할 판",out="06")]
for s in S: s.update(theme="light",kind="single",fit="contain",box_w=1000,cap_max_h=880,sub_pos="below",box_bg=[255,255,255],out=f"media/20261231-kmuquorum/{s['out']}.jpg")
json.dump(S,open("media/20261231-kmuquorum/spec_light.json","w"),ensure_ascii=False,indent=1)
