"""20261222-pnujun 한 번용: 이준혁 발언 영상(커뮤니티 첨부)·유튜브 검색 목록 받기 + 받아쓰기"""
import subprocess, json, os, concurrent.futures as cf
import numpy as np
D="media/20261222-pnujun/video"; os.makedirs(D,exist_ok=True); log=open(D+"/fetch.log","w")
def L(*a): print(*a,file=log,flush=True); print(*a,flush=True)
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Safari/537.36"
r=subprocess.run(["yt-dlp","--write-info-json","--write-comments","-o",D+"/ig%(autonumber)s.%(ext)s","https://www.instagram.com/p/DhOyfwjj68O/"],capture_output=True,text=True,timeout=120); L("IG",r.returncode,r.stderr[-400:])
import glob,re,urllib.parse
for f in glob.glob(D+"/ig*.info.json"):
    d=json.load(open(f)); L(f,{k:str(d.get(k))[:1500] for k in("description","uploader","duration","width","height","like_count")}); L([c.get("text") for c in d.get("comments") or []][:40]); os.remove(f)
for cl in ["android_vr","tv","web_embedded","mweb"]:
    r=subprocess.run(["yt-dlp","--extractor-args","youtube:player_client="+cl,"-f","bv*[height<=1080]+ba/b","--merge-output-format","mp4","-o",D+"/yna.mp4","https://www.youtube.com/watch?v=S3Ftv0Kasuw"],capture_output=True,text=True,timeout=150); L("YT",cl,r.returncode,r.stderr[-200:])
    if r.returncode==0: break
def get(u):
    r=subprocess.run(["curl","-sSL","-m","25","-A",UA,u],capture_output=True); return r.stdout.decode("utf8","ignore")
for u in ["https://www.yonhapnewstv.co.kr/search?query="+urllib.parse.quote("부산대 21학번"),"https://search.naver.com/search.naver?where=news&query="+urllib.parse.quote("연합뉴스TV 현장쏙 부산대 21학번 극우 운동"),"https://search.naver.com/search.naver?where=video&query="+urllib.parse.quote("부산대 이준혁 극우 운동")]:
    h=get(u); L("PAGE",u[:60],len(h)); L("\n".join(sorted(set(re.findall(r"https?://(?:n\.news\.naver|tv\.naver|www\.yonhapnewstv|m\.yonhapnewstv|www\.youtube|v\.daum|x\.com|news\.sbs)[^\"'<>\\s\\\\]+",h)))[:3000]))
from faster_whisper import WhisperModel
m=WhisperModel("medium",device="cpu",compute_type="int8")
for f in ["yna"]+sorted(os.path.basename(x)[:-4] for x in glob.glob(D+"/ig*.mp4")):
    if not os.path.exists(f"{D}/{f}.mp4"): continue
    a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"{D}/{f}.mp4","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
    segs,_=m.transcribe(a,language="ko",word_timestamps=True)
    json.dump([{"start":round(s.start,2),"end":round(s.end,2),"text":s.text.strip(),"words":[{"w":w.word,"s":round(w.start,2),"e":round(w.end,2)} for w in s.words]} for s in segs],open(f"{D}/{f}.words.json","w"),ensure_ascii=False,indent=1)
