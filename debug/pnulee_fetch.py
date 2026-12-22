"""20261222-pnulee 한 번용: SBS 현장영상(페이지 플레이어가 부르는 주소)·유튜브 검색 목록·현장 사진 받기 + 받아쓰기"""
import subprocess, json, time, os, re
from playwright.sync_api import sync_playwright
D="media/20261222-pnulee/video"; os.makedirs(D,exist_ok=True)
log=open(D+"/fetch.log","w"); hits=[]
def L(*a): print(*a,file=log,flush=True); print(*a,flush=True)
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Safari/537.36"
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",args=["--autoplay-policy=no-user-gesture-required"]); pg=b.new_page(user_agent=UA,locale="ko-KR")
    pg.on("request",lambda r: hits.append(r.url) if re.search(r"\.mp4|\.m3u8|youtube\.com/embed|media/|vod",r.url) else None)
    for u in ["https://news.sbs.co.kr/news/newsPlayerIframe.do?news_id=N1008903942&type=NEWS&plink=SBSNEWS&autoplay=Y&NoAD=N&vodId=","https://news.sbs.co.kr/news/endPage.do?news_id=N1008903942"]:
        try:
            pg.goto(u,timeout=30000,wait_until="domcontentloaded"); time.sleep(8)
            for f in pg.frames:
                h=f.content().replace("\\u003d","=").replace("\\u0026","&"); hits+=re.findall(r"https?:[^\"'\s<>]+?\.(?:mp4|m3u8)[^\"'\s<>]*",h.replace("\\/","/"))
        except Exception as e: L("ERR",u,repr(e)[:200])
    b.close()
hits=list(dict.fromkeys(hits)); L("HITS"); [L(h[:400]) for h in hits]
for h in [h for h in hits if (".mp4" in h or ".m3u8" in h) and not re.search(r"ad[sv]?[./]",h.split("?")[0])][::-1][:8]:
    if "voddown" not in h: continue
    r=subprocess.run(["ffmpeg","-y","-loglevel","error","-user_agent",UA,"-headers","Referer: https://news.sbs.co.kr/\r\n","-i",h,"-c","copy",D+"/t.mp4"],capture_output=True,text=True,timeout=150)
    if r.returncode: L("dl fail",h[:120],r.stderr[-200:]); continue
    d=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",D+"/t.mp4"],capture_output=True,text=True).stdout or 0)
    L("dl",h[:160],d,os.path.getsize(D+"/t.mp4"))
    if d>120: subprocess.run(["ffmpeg","-y","-loglevel","error","-i",D+"/t.mp4","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","4M","-bufsize","8M","-c:a","aac","-b:a","160k",D+"/sbs.mp4"],check=True); break
if os.path.exists(D+"/t.mp4"): os.remove(D+"/t.mp4")
import numpy as np
from faster_whisper import WhisperModel
m=WhisperModel("medium",device="cpu",compute_type="int8")
for f in ["sbs"]:
    if not os.path.exists(f"{D}/{f}.mp4"): continue
    a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"{D}/{f}.mp4","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
    segs,_=m.transcribe(a,language="ko",word_timestamps=True)
    out=[{"start":round(s.start,2),"end":round(s.end,2),"text":s.text.strip(),"words":[{"w":w.word,"s":round(w.start,2),"e":round(w.end,2)} for w in s.words]} for s in segs]
    json.dump(out,open(f"{D}/{f}.words.json","w"),ensure_ascii=False,indent=1)
