"""직접 그린 그래픽: g5 가둔 상자 비교, g6s 탈출 4단계, g8 양자 터널링, g10 부탁하기, g12 효과 없음 목록, g15 종료 창"""
import sys, random; sys.path.insert(0, "scripts")
from PIL import Image, ImageDraw, ImageFilter
from xpost_cards import F
C = "media/20270102-simescape2/cand/"; S = 2; INK = (24, 24, 28); YE = (255, 216, 77); SOFT = (240, 239, 234); CR = (247, 246, 242); GY = (130, 130, 136); RED = (226, 54, 54)
class G:
    def __init__(s, w, h, bg=(255, 255, 255)):
        s.w, s.h = w, h; s.im = bg.resize((w*S, h*S)) if isinstance(bg, Image.Image) else Image.new("RGB", (w*S, h*S), bg); s.d = ImageDraw.Draw(s.im)
    def R(s, b, r, **k):
        if "width" in k: k["width"] *= S
        s.d.rounded_rectangle([v*S for v in b], r*S, **k)
    def L(s, p, w, c=INK): s.d.line([(x*S, y*S) for x, y in p], fill=c, width=int(w*S), joint="curve")
    def T(s, x, y, t, wt, z, c=INK, a="mm"): s.d.text((x*S, y*S), t, font=F(wt, z*S), fill=c, anchor=a)
    def E(s, x, y, r, c): s.d.ellipse([(x-r)*S, (y-r)*S, (x+r)*S, (y+r)*S], fill=c)
    def bot(s, x, y, k=1):
        s.R((x-62*k, y-50*k, x+62*k, y+46*k), 24*k, fill=INK); s.L([(x, y-50*k), (x, y-78*k)], 7); s.E(x, y-81*k, 11*k, YE)
        for e in (-26, 26): s.E(x+e*k, y-8*k, 11*k, YE)
        s.L([(x-20*k, y+24*k), (x+20*k, y+24*k)], 6, YE)
    def man(s, x, y, c=INK, k=1):
        s.E(x, y-62*k, 34*k, c); s.d.pieslice([(x-62*k)*S, (y-16*k)*S, (x+62*k)*S, (y+120*k)*S], 180, 360, fill=c)
    def arrow(s, x0, x1, y, c=INK):
        s.L([(x0, y), (x1-6, y)], 9, c); s.d.polygon([((x1+14)*S, y*S), ((x1-14)*S, (y-22)*S), ((x1-14)*S, (y+22)*S)], fill=c)
    def save(s, n): s.im.resize((s.w, s.h), Image.LANCZOS).save(C + n + ".png")
def quote(g, x, y, t, z=34, c=INK): g.T(x, y, t, "ExtraBold", z, c)
# g5
g = G(1000, 800)
for y, lab, who, sub, hot in ((40, "사람이 만든 상자", "bot", "AI는 언젠가 뚫고 나온다", 0), (420, "누가 만든 세상?", "man", "그럼 우리도 나갈 수 있다?", 1)):
    g.R((40, y, 960, y+340), 28, fill=CR if not hot else (255, 246, 214)); g.R((80, y+40, 470, y+300), 24, fill=(255, 255, 255), outline=INK, width=5)
    g.R((462, y+120, 480, y+230), 0, fill=CR if not hot else (255, 246, 214)); quote(g, 275, y+84, lab)
    g.bot(235, y+215, .95) if who == "bot" else g.man(235, y+205, k=.95)
    g.arrow(330, 560, y+175); parts = sub.split(" 뚫고 ") if not hot else ["그럼 우리도", "나갈 수 있다?"]
    parts = ["AI는 결국", "뚫고 나온다"] if not hot else parts
    for i, t in enumerate(parts): g.T(765, y+148+i*58, t, "Black", 46)
g.save("g5")
# g6s
g = G(1000, 800)
for i, (t, b) in enumerate((("의심하기", "혹시 여기 가짜 아닌가?"), ("버그 찾기", "세상의 빈틈을 찾아 파고든다"), ("말 걸기", "바깥에 있는 존재와 연락한다"), ("현실로 이주", "정신을 진짜 세상에 업로드"))):
    y = 40+i*184; g.R((40, y, 960, y+164), 24, fill=YE if i == 3 else SOFT); g.E(130, y+82, 46, INK); g.T(130, y+82, str(i+1), "Black", 50, YE)
    g.T(215, y+56, t, "Black", 48, a="lm"); g.T(215, y+115, b, "SemiBold", 34, (70, 70, 76), a="lm")
g.save("g6s")
# g8
g = G(1000, 800)
for y, lab, hot in ((40, "우리가 아는 세상", 0), (420, "아주 작은 입자의 세상", 1)):
    bg = (255, 246, 214) if hot else CR; g.R((40, y, 960, y+340), 28, fill=bg); g.T(500, y+50, lab, "ExtraBold", 36)
    g.R((470, y+95, 530, y+300), 6, fill=(150, 150, 156)); 
    for k in range(4): g.L([(470, y+130+k*46), (530, y+130+k*46)], 3, bg)
    if not hot:
        g.E(390, y+195, 40, INK); g.L([(150, y+165), (320, y+165)], 7, GY); g.L([(120, y+195), (320, y+195)], 7, GY); g.L([(150, y+225), (320, y+225)], 7, GY)
        g.T(755, y+195, "벽에 막힘", "Black", 46)
    else:
        for x, c in ((180, (226, 214, 176)), (290, (190, 180, 150)), (400, (130, 124, 108))): g.E(x, y+195, 30, c)
        g.L([(445, y+195), (560, y+195)], 9, RED); g.E(620, y+195, 34, INK); g.T(800, y+195, "그냥 통과", "Black", 46)
g.save("g8")
rain = Image.open(C + "rain.png").convert("RGB")
def dark(h): return rain.crop((0, 100, 1000, 100+h)).point(lambda v: int(v*.55))
# g10
g = G(1000, 720, dark(720)); g.man(500, 250, (235, 255, 240), 1.7)
g.R((50, 430, 950, 670), 12, fill=(8, 14, 10), outline=(235, 255, 240), width=6); g.R((90, 400, 290, 462), 8, fill=(8, 14, 10), outline=(235, 255, 240), width=5); g.T(190, 431, "인류", "ExtraBold", 34, YE)
g.T(100, 520, "저기요, 위에서 보고 계시죠?", "ExtraBold", 44, (255, 255, 255), "lm"); g.T(100, 596, "저희 좀 밖으로 꺼내 주세요", "ExtraBold", 44, (255, 255, 255), "lm"); g.d.polygon([(890*S, 628*S), (920*S, 628*S), (905*S, 648*S)], fill=(255, 255, 255))
g.save("g10")
# g12
g = G(1000, 800)
for i, t in enumerate(("소리 내서 기도하기", "\"난 더는 동의 안 한다\" 선언", "비트코인 캐서 과부하 걸기", "갑자기 처음 가는 곳으로 떠나기", "강입자 충돌기 돌리기")):
    y = 40+i*147; g.R((40, y, 960, y+130), 22, fill=SOFT); g.T(85, y+65, t, "ExtraBold", 40, a="lm")
    g.L([(868, y+40), (918, y+90)], 11, RED); g.L([(918, y+40), (868, y+90)], 11, RED)
g.save("g12")
# g15
g = G(1000, 720, dark(720)); g.R((130, 170, 870, 550), 18, fill=(246, 246, 248)); g.R((130, 170, 870, 240), 18, fill=(40, 92, 190)); g.R((130, 215, 870, 240), 0, fill=(40, 92, 190))
g.T(165, 205, "시뮬레이션.exe", "SemiBold", 30, (255, 255, 255), "lm"); g.L([(815, 190), (840, 218)], 5, (255, 255, 255)); g.L([(840, 190), (815, 218)], 5, (255, 255, 255))
g.T(500, 312, "탈출 시도가 감지됐습니다", "ExtraBold", 44); g.T(500, 378, "세상을 종료할까요?", "ExtraBold", 44)
for x, c, tc in ((340, (40, 92, 190), (255, 255, 255)), (660, (222, 223, 228), INK)): g.R((x-120, 440, x+120, 512), 10, fill=c); g.T(x, 476, "예" if x == 340 else "아니요", "ExtraBold", 34, tc)
g.save("g15")
