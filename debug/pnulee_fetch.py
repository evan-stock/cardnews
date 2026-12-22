"""20261222-pnujun 한 번용: 참고 게시물 사진 장(댓글)·커뮤니티 댓글 원문 받기"""
import subprocess, json, os, re, html, glob
D="media/20261222-pnujun/video"; os.makedirs(D,exist_ok=True); log=open(D+"/fetch.log","w")
def L(*a): print(*a,file=log,flush=True); print(*a,flush=True)
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Safari/537.36"
def get(u): return subprocess.run(["curl","-sSL","-m","30","-A",UA,u],capture_output=True).stdout.decode("utf8","ignore")
h=get("https://www.instagram.com/p/DhOyfwjj68O/embed/captioned/"); L("embed",len(h))
us=[]
for u in re.findall(r'https:[^"\s]{20,900}?\.(?:jpg|webp)[^"\s]{0,900}',h):
    u=html.unescape(u.replace("\\\\","\\").replace("\\/","/").replace("\\u0026","&")).rstrip("\\")
    if u.split("?")[0] not in [x.split("?")[0] for x in us]: us.append(u)
L("imgs",len(us))
for i,u in enumerate(us[:14]):
    r=subprocess.run(["curl","-sSL","-m","20","-A",UA,"-w","%{http_code} %{size_download}","-o",f"{D}/ref{i}.jpg",u],capture_output=True,text=True); L(i,r.stdout,u[:120])
r=subprocess.run(["pip","install","-q","gallery-dl"]); r=subprocess.run(["gallery-dl","-D",D+"/gd","https://www.instagram.com/p/DhOyfwjj68O/"],capture_output=True,text=True,timeout=90); L("gd",r.returncode,r.stdout[-500:],r.stderr[-300:])
h=get("https://www.fmkorea.com/best/10679125755"); L("fm",len(h))
for m in re.findall(r'<div class="comment-content">(.*?)</div>',h,re.S)[:60]: L("C|",re.sub(r"\s+"," ",html.unescape(re.sub("<[^>]+>"," ",m))).strip()[:200])
