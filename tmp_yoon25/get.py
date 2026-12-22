import json,os,subprocess,time
from playwright.sync_api import sync_playwright
O='media/20261222-yoon25/src'; os.makedirs(O,exist_ok=True); L=open(O+'/log2.txt','w')
def log(*a): print(*a,flush=True); print(*a,file=L,flush=True)
UA='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/126 Safari/537.36'
def curl(u,o,ref=''): 
    r=subprocess.run(['curl','-sSL','-m','40','-A',UA,'-e',ref,'-o',O+'/'+o,u],capture_output=True,text=True); log(o,r.returncode,r.stderr[:200])
urls=[]
def dl(name,page_url,play=None):
    urls.clear()
    with sync_playwright() as p:
        b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required'])
        pg=b.new_page(user_agent=UA,viewport={'width':1280,'height':720})
        def rq(r):
            u=r.url
            if not any(u.split('?')[0].endswith(x) for x in('.js','.css','.png','.jpg','.gif','.woff2','.ts')): log('REQ',u[:300])
            if 'm3u8' in u or '.mp4' in u: urls.append(u)
        pg.on('request',rq); pg.on('requestfailed',lambda r:log('FAIL',r.url[:200],r.failure))
        try: pg.goto(page_url,timeout=60000,wait_until='domcontentloaded')
        except Exception as e: log('goto',e)
        pg.wait_for_timeout(9000)
        if not urls:
            pg.mouse.click(640,360); pg.wait_for_timeout(8000)
        try: log('state',pg.evaluate("(()=>{try{return playerGetStreamUri()}catch(e){return String(e)}})()"))
        except Exception as e: log(e)
        pg.screenshot(path=O+f'/{name}.png'); b.close()
    seen=list(dict.fromkeys(urls)); log('M3U8',seen)
    for u in seen:
        o=O+f'/{name}.mp4'
        r=subprocess.run(['ffmpeg','-loglevel','error','-y','-rw_timeout','20000000','-user_agent',UA,'-headers',f'Referer: {page_url}\r\n','-i',u,'-t','400','-c','copy','-bsf:a','aac_adtstoasc',o],capture_output=True,text=True)
        log('ff',u[:120],r.returncode,r.stderr[-300:])
        if os.path.exists(o) and os.path.getsize(o)>200000: break
# ktv.mp4 는 받음(playlist.m3u8)
from faster_whisper import WhisperModel
m=WhisperModel('medium',device='cpu',compute_type='int8')
for f in ('src/ktv.mp4','src/ref.mp4'):
    p='media/20261222-yoon25/'+f
    if not os.path.exists(p): continue
    log(subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,duration,bit_rate','-of','csv=p=0',p],capture_output=True,text=True).stdout)
    import numpy as np
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
    s,_=m.transcribe(a,language='ko',word_timestamps=True)
    json.dump([{'s':x.start,'e':x.end,'t':x.text,'w':[[w.word,round(w.start,2),round(w.end,2)] for w in x.words]} for x in s],open(p[:-4]+'.words.json','w'),ensure_ascii=False,indent=0)
