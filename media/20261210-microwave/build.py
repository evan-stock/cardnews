import os, sys, json, subprocess
from pathlib import Path
from PIL import Image
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path(__file__).resolve().parent; S = D/"src"; C = D/"cand"
W, H = 1080, 1350
# 표지 바탕: 왼쪽 주방 조리대(비비고 팩) + 오른쪽 닭곰탕, 가운데 페이드
mid = Image.open(S/"th_mid.png").convert("RGB")
L = mid.crop((215, 230, 695, 760))            # 팩·손이 보이는 부분
Rr = Image.open(S/"th_2.png").convert("RGB").crop((0, 20, 520, 880))
def fit(im, w, h):
    s = max(w/im.width, h/im.height); im = im.resize((int(im.width*s)+1, int(im.height*s)+1), Image.LANCZOS)
    x = (im.width-w)//2; return im.crop((x, 0, x+w, h))
PH = 1090
left = fit(L, 640, PH); right = fit(Rr, 640, PH)
base = Image.new("RGB", (W, H), (0, 0, 0))
base.paste(right, (440, 0))
mask = Image.new("L", (640, PH), 255)
for x in range(440, 640):
    v = int(255*(1-(x-440)/200))
    for y in range(PH): mask.putpixel((x, y), v)
base.paste(left, (0, 0), mask)
fade = Image.new("L", (W, H), 0)
for y in range(H):
    v = 0 if y < 840 else (255 if y >= PH else int(255*(y-840)/(PH-840)))
    fade.paste(v, (0, y, W, y+1))
base.paste(Image.new("RGB", (W, H)), (0, 0), fade)
base.save(C/"cover_bg.jpg", quality=95)
slides = [
  {"t": "\"요즘 술집은 전자레인지\"\n9천원 닭곰탕 '정체'", "b": "", "lay": "one", "image": str(C/"cover_bg.jpg")},
]
f = render(slides, str(D/"_r"))
Path(f[0]).replace(D/"01.jpg"); (D/"_r").rmdir()
spec = [
 {"kind":"single","theme":"light","out":str(D/"02.jpg"),"cap":str(C/"cap_thread.jpg"),"fit":"contain","box_bg":[16,16,16],"src":"스레드 원글(12.09)","title":"결혼 앞두고 간 청첩장 모임\n안주 닭곰탕이 '비비고'였다","box_w":1000,"cap_max_h":900},
 {"kind":"single","theme":"light","out":str(D/"03.jpg"),"cap":str(C/"cap_kitchen.jpg"),"fit":"contain","src":"스레드 원글 사진","title":"주방 조리대엔 닭곰탕 팩이\n'줄지어' 서 있었다","box_w":900,"cap_max_h":880},
 {"kind":"single","theme":"light","out":str(D/"04.jpg"),"cap":str(C/"cap_food.jpg"),"fit":"contain","src":"스레드 원글 사진 · 가격: 위키트리(12.10)","title":"그렇게 나온 닭곰탕 '9,000원'\n주먹밥은 4,500원","box_w":1000,"cap_max_h":880},
 {"kind":"single","theme":"light","out":str(D/"05.jpg"),"cap":str(C/"cap_kurly.jpg"),"fit":"contain","box_bg":[255,255,255],"src":"마켓컬리 판매 화면(12.10)","title":"같은 닭곰탕, 마트에선\n'4,320원'이면 산다","box_w":1000,"cap_max_h":900},
 {"kind":"single","theme":"light","out":str(D/"06.jpg"),"cap":str(C/"cap_wikitree.jpg"),"fit":"contain","box_bg":[255,255,255],"pad":40,"src":"위키트리(12.10) 기사 화면","title":"그런데 메뉴 설명엔 이미\n'레토르트'라고 적혀 있었다","box_w":1000,"cap_max_h":900},
 {"kind":"single","theme":"light","out":str(D/"07.jpg"),"cap":str(C/"cap_segye.jpg"),"fit":"contain","box_bg":[255,255,255],"pad":40,"src":"세계일보(2026.07.05) 기사 화면","title":"사장님들도 할 말은 있다\n이익률 12%에서 '8.7%'로","box_w":1000,"cap_max_h":900},
]
json.dump(spec, open(D/"spec_light.json","w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, str(R/"scripts/video_cap_card.py"), str(D/"spec_light.json")], check=True, cwd=R)
react = [{"out": str(D/"08.jpg"), "sub": "누리꾼 반응",
  "items": ["요즘 술집은 거대한 전자레인지란 말이 진짜 오바가 아닌 거 같음",
            "가리는 성의도 없네",
            "돈 받고 파는 거면 쪽파라도 썰어서 얹어줘라",
            "양념곱창 시켰는데 볶는 소리가 안 들림… 나중에 전자렌지 삐- 소리 나고 안주 나옴ㅋㅋ",
            "프차도 닭곰탕 같은 건 똑같이 제품임"],
  "title": "9천 원에 산 건 결국 '성의'였다",
  "note": "출처: 스레드 답글·에펨코리아 댓글(12.10)"}]
json.dump(react, open(D/"react.json","w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, str(R/"scripts/react_light.py"), str(D/"react.json")], check=True, cwd=R)
ims = [Image.open(D/f"{i:02d}.jpg").resize((360,450)) for i in range(1,9)]
a = Image.new("RGB",(360*4,450*2),(255,255,255))
for i,im in enumerate(ims): a.paste(im,((i%4)*360,(i//4)*450))
a.save(D/"all.jpg", quality=88); print("done")
