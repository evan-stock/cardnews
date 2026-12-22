"""20261222-pnujun 한 번용: 이준혁 발언 영상(커뮤니티 첨부)·유튜브 검색 목록 받기 + 받아쓰기"""
import subprocess, json, os, concurrent.futures as cf
import numpy as np
D="media/20261222-pnujun/video"; os.makedirs(D,exist_ok=True); log=open(D+"/fetch.log","w")
def L(*a): print(*a,file=log,flush=True); print(*a,flush=True)
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Safari/537.36"
B="https://media.fmkorea.com/files/attach/new5/20261222/10679125755_486616_"
for i,n in enumerate(["dd546218b1c66933c4899458c5b5a145","9f28024956b6f654236b6ef24b4cb497"],1):
    r=subprocess.run(["curl","-sSL","-m","60","-A",UA,"-e","https://www.fmkorea.com/","-w","%{http_code} %{content_type}","-o",f"{D}/f{i}.mp4",f"{B}{n}.mov.mp4"],capture_output=True,text=True); L("fm",i,r.stdout,r.stderr[:100])
    p=subprocess.run(["ffprobe","-v","error","-show_entries","stream=width,height:format=duration","-of","csv=p=0",f"{D}/f{i}.mp4"],capture_output=True,text=True); L(p.stdout,p.stderr[:80])
    if p.returncode: os.remove(f"{D}/f{i}.mp4")
def yt(q): return q,subprocess.run(["yt-dlp","--flat-playlist","--print","%(id)s | %(title)s | %(channel)s | %(duration)s | %(view_count)s","ytsearch15:"+q],capture_output=True,text=True).stdout
with cf.ThreadPoolExecutor(4) as ex:
    for q,o in ex.map(yt,["부산대 이준혁","부산대 이준혁 학생총회 발언","우리가 하는 건 극우 운동입니까 부산대","채널PNU 부산대 학생총회 자유발언"]): L("YT",q); L(o)
from faster_whisper import WhisperModel
m=WhisperModel("medium",device="cpu",compute_type="int8")
for f in ["f1","f2"]:
    if not os.path.exists(f"{D}/{f}.mp4"): continue
    a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"{D}/{f}.mp4","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
    segs,_=m.transcribe(a,language="ko",word_timestamps=True)
    json.dump([{"start":round(s.start,2),"end":round(s.end,2),"text":s.text.strip(),"words":[{"w":w.word,"s":round(w.start,2),"e":round(w.end,2)} for w in s.words]} for s in segs],open(f"{D}/{f}.words.json","w"),ensure_ascii=False,indent=1)
