"""4장 영상 장. python media/20261231-kmumbc/video4.py  (자막 시간은 y1.mp4 기준 초)"""
import json,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
D="media/20261231-kmumbc/"; C=D+"cand/"; SRC=D+"video/y1.mp4"
S=json.load(open(D+"subs.json")); A,B=S["start"],S["end"]; CROP=(520,235,880,550); BW,BH,X,Y=1000,625,40,245
subprocess.run(["ffmpeg","-v","error","-y","-ss",str(A),"-i",SRC,"-frames:v","1","-vf",f"crop={CROP[2]}:{CROP[3]}:{CROP[0]}:{CROP[1]},scale={BW}:{BH}",C+"v4_first.png"],check=True)
sp=[dict(theme="light",kind="single",fit="contain",box_w=BW,cap_max_h=880,sub_pos="below",top=Y,cap=C+"v4_first.png",src="영상: 계명대 교육방송국 KMBS 생중계(2026.12.29)",sub=S["sub"],title=S["title"],out=D+"04.jpg")]
json.dump(sp,open(C+"v4_spec.json","w"),ensure_ascii=False); subprocess.run(["python3","scripts/video_cap_card.py",C+"v4_spec.json"],check=True)
card=Image.open(D+"04.jpg").convert("RGBA"); m=Image.new("L",(1080*4,1350*4),255); ImageDraw.Draw(m).rounded_rectangle(((X+2)*4,(Y+2)*4,(X+BW-2)*4,(Y+BH-2)*4),17*4,fill=0); card.putalpha(m.resize((1080,1350),Image.LANCZOS)); card.save(C+"v4_card.png")
ft=ImageFont.truetype("assets/fonts/Pretendard-ExtraBold.otf",52); inp=[]; fl=f"[0:v]crop={CROP[2]}:{CROP[3]}:{CROP[0]}:{CROP[1]},scale={BW}:{BH}:flags=lanczos,unsharp=5:5:0.5,pad=1080:1350:{X}:{Y},fps=30[v0];"
g=Image.new("L",(1,BH),0)
for y in range(int(BH*.6),BH): g.putpixel((0,y),int(165*(y-BH*.6)/(BH*.4)))
def png(t,n):
    im=Image.new("RGBA",(1080,1350)); 
    im.paste(Image.merge("RGBA",[Image.new("L",(BW,BH),0)]*3+[g.resize((BW,BH))]),(X,Y)); d=ImageDraw.Draw(im); L=t.split("\n")
    for i,l in enumerate(L):
        y=Y+BH-34-(len(L)-1-i)*66; sg=[(a,k%2) for k,a in enumerate(l.split("'")) if a]; w=sum(d.textlength(a,font=ft) for a,_ in sg); assert w<940,l; x=540-w/2
        for a,h in sg: d.text((x,y),a,font=ft,fill=(255,216,77) if h else (255,255,255),stroke_width=4,stroke_fill=(0,0,0),anchor="ls"); x+=d.textlength(a,font=ft)
    im.save(n)
last="v0"
for i,(s,e,t) in enumerate(S["subs"]):
    n=f"/tmp/s{i}.png"; png(t,n); inp+=["-i",n]; fl+=f"[{last}][{i+2}:v]overlay=enable='gte(t,{s-A:.2f})*lt(t,{e-A:.2f})'[v{i+1}];"; last=f"v{i+1}"
fl+=f"[{last}][1:v]overlay,format=yuv420p[v];[0:a]loudnorm=I=-16:TP=-1.5,afade=t=in:d=0.05,afade=t=out:st={B-A-.2:.2f}:d=0.2,aresample=48000[a]"
subprocess.run(["ffmpeg","-v","error","-y","-ss",str(A),"-t",str(B-A),"-i",SRC,"-i",C+"v4_card.png",*inp,"-filter_complex",fl,"-map","[v]","-map","[a]","-t",str(B-A),"-c:v","libx264","-crf","19","-preset","medium","-c:a","aac","-b:a","160k","-movflags","+faststart",D+"04.mp4"],check=True)
