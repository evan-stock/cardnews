"""영상 장(5·6·7). 저장소 맨 위에서 python3 media/20261231-secondrally/video.py  (subs.json의 자막 시간은 각 영상 파일 기준 초)"""
import json,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
D="media/20261231-secondrally/"; C=D+"cand/"; BW,BH,X,Y=1000,625,40,205
ft=ImageFont.truetype("assets/fonts/Pretendard-ExtraBold.otf",52)
g=Image.new("L",(1,BH),0)
for y in range(int(BH*.6),BH): g.putpixel((0,y),int(165*(y-BH*.6)/(BH*.4)))
def png(t,n):
    im=Image.new("RGBA",(1080,1350)); im.paste(Image.merge("RGBA",[Image.new("L",(BW,BH),0)]*3+[g.resize((BW,BH))]),(X,Y)); d=ImageDraw.Draw(im); L=t.split("\n")
    for i,l in enumerate(L):
        y=Y+BH-34-(len(L)-1-i)*66; sg=[(a,k%2) for k,a in enumerate(l.split("'")) if a]; w=sum(d.textlength(a,font=ft) for a,_ in sg); assert w<940,l; x=540-w/2
        for a,h in sg: d.text((x,y),a,font=ft,fill=(255,216,77) if h else (255,255,255),stroke_width=4,stroke_fill=(0,0,0),anchor="ls"); x+=d.textlength(a,font=ft)
    im.save(n)
for no,S in json.load(open(D+"subs.json")).items():
    if len(sys.argv)>1 and no not in sys.argv[1:]: continue
    A,B=S["start"],S["end"]; SRC=D+"video/"+S["src"]; w,h,cx,cy=S["crop"]; cr=f"crop={w}:{h}:{cx}:{cy},scale={BW}:{BH}"; k=f"v{no}_"
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(A),"-i",SRC,"-frames:v","1","-vf",cr,C+k+"first.png"],check=True)
    sp=[dict(theme="light",kind="single",fit="contain",box_w=BW,cap_max_h=880,top=Y,cap=C+k+"first.png",src="영상: JTBC News 유튜브(2026.12.31)",sub=S["sub"],title=S["title"],out=D+f"{no}.jpg")]
    json.dump(sp,open(C+k+"spec.json","w"),ensure_ascii=False); subprocess.run(["python3","scripts/video_cap_card.py",C+k+"spec.json"],check=True)
    card=Image.open(D+f"{no}.jpg").convert("RGBA"); m=Image.new("L",(1080*4,1350*4),255); ImageDraw.Draw(m).rounded_rectangle(((X+2)*4,(Y+2)*4,(X+BW-2)*4,(Y+BH-2)*4),17*4,fill=0); card.putalpha(m.resize((1080,1350),Image.LANCZOS)); card.save(C+k+"card.png")
    inp=[]; fl=f"[0:v]{cr}:flags=lanczos,pad=1080:1350:{X}:{Y},fps=30[v0];"; last="v0"
    for i,(s,e,t) in enumerate(S["subs"]):
        n=f"/tmp/s{no}_{i}.png"; png(t,n); inp+=["-i",n]; fl+=f"[{last}][{i+2}:v]overlay=enable='gte(t,{s-A:.2f})*lt(t,{e-A:.2f})'[v{i+1}];"; last=f"v{i+1}"
    fl+=f"[{last}][1:v]overlay,format=yuv420p[v];[0:a]loudnorm=I=-16:TP=-1.5,afade=t=in:d=0.05,afade=t=out:st={B-A-.2:.2f}:d=0.2,aresample=48000[a]"
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(A),"-t",str(B-A),"-i",SRC,"-i",C+k+"card.png",*inp,"-filter_complex",fl,"-map","[v]","-map","[a]","-t",str(B-A),"-c:v","libx264","-crf","19","-preset","medium","-c:a","aac","-b:a","160k","-movflags","+faststart",D+f"{no}.mp4"],check=True)
    # 표지 이미지(모음·미리보기용)는 첫 자막이 보이는 순간으로 (게시 파일은 mp4)
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(S.get("thumb",S["subs"][0][0]-A+.5)),"-i",D+f"{no}.mp4","-frames:v","1","-q:v","2",D+f"{no}.jpg"],check=True)
