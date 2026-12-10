import os, sys, json, subprocess
from pathlib import Path
from PIL import Image, ImageDraw
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path(__file__).resolve().parent; C = D/"cand"
W, H = 1080, 1350
# 표지: 비 오는 새벽 맥도날드 앞 우산 대기줄(원본 선명한 윗부분을 위부터 꽉, 아래 페이드)
src = Image.open(C/"cover_src2.png").convert("RGB")
pass
base = Image.new("RGB", (W, H)); base.paste(src, (0, 0))
fade = Image.new("L", (W, H), 0); fd = ImageDraw.Draw(fade)
for y in range(H):
    v = 0 if y < src.height-220 else (255 if y >= src.height else int(255*(y-(src.height-220))/220))
    fd.line([(0, y), (W, y)], fill=v)
base.paste(Image.new("RGB", (W, H)), (0, 0), fade)
base.save(C/"cover_bg.jpg", quality=95)
slides = [{"t": "새벽 4시 맥도날드\n'치이카와' 풀리자 생긴 일", "b": "", "lay": "one", "image": str(C/"cover_bg.jpg")}]
f = render(slides, str(D/"_r"))
Path(f[0]).replace(D/"01.jpg"); (D/"_r").rmdir()

# 줄글 캡처 빨간 밑줄
def ul(src, dst, lines, crop=None):
    im = Image.open(src).convert("RGB")
    if crop: im = im.crop(crop)
    d = ImageDraw.Draw(im)
    for x0, x1, y in lines: d.line([(x0, y), (x1, y)], fill=(226, 32, 32), width=5)
    im.save(dst); return str(dst)
th = ul(C/"threads.png", C/"threads_ul.png", [(30, 432, 46), (30, 520, 318)], crop=(0, 20, 635, 950))
jp = ul(C/"cap_zdnet_jp.png", C/"zdnet_ul.png", [(700, 1112, 152), (68, 294, 450)])

spec = [
 {"kind":"single","theme":"light","out":str(D/"02.jpg"),"cap":str(C/"yh_stairs.png"),"fit":"contain","src":"연합뉴스TV(12.10) 화면 · 원본 인스타그램 영상","title":"12월 10일 새벽 4시\n계단까지 '오픈런' 줄","box_w":1000,"cap_max_h":820},
 {"kind":"single","theme":"light","out":str(D/"03.jpg"),"cap":th,"fit":"contain","box_bg":[255,255,255],"pad":24,"src":"스레드 원글(12.10)","title":"앱 주문은 오류로 '먹통'\n매장 앞엔 차까지 몰렸다","box_w":760,"cap_max_h":900},
 {"kind":"single","theme":"light","out":str(D/"04.jpg"),"cap":str(C/"yh_board.png"),"fit":"contain","src":"연합뉴스TV(12.10) 화면 · 원본 인스타그램 영상","title":"주문 번호는 벌써 '6천 번'대\n1시간 넘게 기다렸다","box_w":1000,"cap_max_h":820},
 {"kind":"single","theme":"light","out":str(D/"05.jpg"),"cap":str(C/"notice.png"),"fit":"contain","src":"온라인 커뮤니티(12.10)","title":"그리고 매장마다 붙은 안내문\n'준비된 수량 모두 소진'","box_w":900,"cap_max_h":840},
 {"kind":"single","theme":"light","out":str(D/"06.jpg"),"cap":str(C/"boxes.png"),"fit":"contain","src":"사진: 온라인 커뮤니티 · 주장: 지디넷코리아(12.10) 보도","title":"\"100개를 4명이 다 사 갔다\"\n'1인 구매 제한'이 없었다","box_w":1000,"cap_max_h":860},
 {"kind":"single","theme":"light","out":str(D/"07.jpg"),"cap":str(C/"daangn35.png"),"fit":"contain","box_bg":[16,16,16],"pad":30,"src":"당근 판매글 화면(12.10)","title":"몇 시간 뒤 당근엔\n'치이카와만 35개' 판매글","box_w":1000,"cap_max_h":700},
 {"kind":"single","theme":"light","out":str(D/"08.jpg"),"cap":str(C/"cap_daangn.png"),"fit":"contain","box_bg":[16,16,16],"src":"당근 검색 화면(12.10 오후 2시)","title":"4,800원 해피밀 4개 장난감\n당근엔 '4만원'에 올라왔다","box_w":900,"cap_max_h":900},
 {"kind":"single","theme":"light","out":str(D/"09.jpg"),"cap":str(C/"taobao_ul.png"),"fit":"contain","box_bg":[255,255,255],"src":"타오바오 검색 화면(루리웹 공유, 12.10)","title":"그런데 타오바오엔\n하나에 '2천~4천원'대","box_w":680,"cap_max_h":900},
 {"kind":"single","theme":"light","out":str(D/"10.jpg"),"cap":str(C/"arca_order.png"),"fit":"contain","box_bg":[255,255,255],"pad":24,"src":"아카라이브 핫딜 후기 채널(12.10)","title":"실제로 8종 세트를 산 사람\n결제는 '2만7,464원'","box_w":1000,"cap_max_h":760},
 {"kind":"single","theme":"light","out":str(D/"11.jpg"),"cap":jp,"fit":"contain","box_bg":[255,255,255],"pad":30,"src":"지디넷코리아(12.10) 기사 화면","title":"일본은 이미 막았다\n'구매권' 있는 사람만, 1인 '4개'","box_w":1000,"cap_max_h":800},
]
json.dump(spec, open(D/"spec_light.json","w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, str(R/"scripts/video_cap_card.py"), str(D/"spec_light.json")], check=True, cwd=R)
react = [{"out": str(D/"12.jpg"), "sub": "누리꾼 반응",
  "items": ["어휴 되팔이들만 신났네",
            "되팔이들 판치는 거 뻔한데 왜 규정을 안 하지?? 맥날도 어찌되든 걍 팔기만 하면 된다 마인드네;",
            "인당 캐릭터 한개씩이라도 수량제한 두지… 근데 또 체크하면서 내보내기 힘들긴하겠다 일하는 사람들도",
            "이래놓고 리셀하던데 진심 이해 안 됨",
            "역시 웨이팅이 유행인게 맞다"],
  "title": "2차는 17일, 이번엔 '제한' 걸까",
  "note": "출처: 인스티즈 댓글(12.10)"}]
json.dump(react, open(D/"react.json","w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, str(R/"scripts/react_light.py"), str(D/"react.json")], check=True, cwd=R)
n = 12
ims = [Image.open(D/f"{i:02d}.jpg").resize((288,360)) for i in range(1,n+1)]
a = Image.new("RGB",(288*6,360*2),(255,255,255))
for i,im in enumerate(ims): a.paste(im,((i%6)*288,(i//6)*360))
a.save(D/"all.jpg", quality=88); print("done")
