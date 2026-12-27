"""20261228-bigsleep2: 인물·이론 소재 시안. 흰 배경 6번에 사진 아래 설명 서너 줄을 더한 판. 저장소 맨 위에서 실행."""
import json, sys; sys.path.insert(0, "scripts")
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps
from video_cap_card import F, draw_rich_center, logo, parts, plain
P = "media/20261228-bigsleep2/"; C = P + "cand/"
BG, INK, GR, SUB = (247, 246, 242), (24, 24, 28), (140, 142, 148), (70, 72, 78)
O = lambda f: Image.open(C + f).convert("RGB")
fit = lambda im, w, h, c=(.5, .5): ImageOps.fit(im, (w, h), Image.LANCZOS, centering=c)

def rich(d, cx, y, text, size):
    """본문 줄: '강조'는 굵게, 나머지는 보통 굵기"""
    fs = {True: F("ExtraBold", size), False: F("Medium", size)}
    x = cx - sum(d.textlength(p, font=fs[h]) for p, h in parts(text)) / 2
    for p, h in parts(text):
        d.text((x, y), p, font=fs[h], fill=INK if h else SUB); x += d.textlength(p, font=fs[h])

def card(n, img, src, title, body):
    """사진 → 출처 → 굵은 두 줄 → 설명 서너 줄. 묶음을 로고 위에서 세로 가운데로."""
    im = Image.new("RGB", (1080, 1350), BG); w, h = img.size; T, B = title.split("\n"), body
    tall = h + 48 + 34 + 76 * len(T) + 26 + sum(58 if b else 22 for b in B)
    y = max(56, (1262 - tall) // 2 + 14); x = (1080 - w) // 2
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=255)
    sh = Image.new("L", im.size, 0); sh.paste(60, (x, y + 10), m); im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(16)))
    im.paste(img, (x, y), m); d = ImageDraw.Draw(im); y += h + 12
    d.text((x + w - 8, y), src, font=F("Medium", 22), fill=GR, anchor="ra"); y += 36 + 34
    for t in T: draw_rich_center(d, 540, y, t, F("Black", 56), base=INK, marker=True); y += 76
    y += 26
    for b in B:
        if b: rich(d, 540, y, b, 39)
        y += 58 if b else 22
    print(n, "아래 끝", y); logo(im, 0, 1282, 38, alpha=1, center=True, dark=True); im.save(P + f"{n:02d}.jpg", quality=95)

# 표지 배경: 인물만 따서 어둡게 한 배경 앞에
a = cv2.imread(C + "fengji.png"); h, w = a.shape[:2]; mk = np.full((h, w), cv2.GC_PR_BGD, np.uint8)
cv2.fillPoly(mk, [np.array([[455, 60], [830, 60], [850, 420], [760, 560], [1050, 680], [1050, h], [80, h], [110, 740], [440, 560]])], cv2.GC_PR_FGD)
mk[:40] = 0; cv2.fillPoly(mk, [np.array([[790, 380], [w, 380], [w, 720], [1005, 655], [880, 588], [790, 548]])], 0); mk[:700, :150] = 0; mk[:480, :400] = 0; mk[:480, 870:] = 0
cv2.ellipse(mk, (650, 330), (130, 200), 0, 0, 360, 1, -1); cv2.fillPoly(mk, [np.array([[500, 600], [740, 580], [960, 700], [960, h], [240, h], [240, 700]])], 1)
cv2.grabCut(a, mk, None, np.zeros((1, 65)), np.zeros((1, 65)), 7, cv2.GC_INIT_WITH_MASK)
al = np.where((mk == 1) | (mk == 3), 255, 0).astype(np.uint8); k, lb, st, _ = cv2.connectedComponentsWithStats(al); al[lb != 1 + st[1:, 4].argmax()] = 0
al = Image.fromarray(al).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.8)); f = O("fengji.png")
bk = Image.blend(f.filter(ImageFilter.GaussianBlur(70)), Image.new("RGB", f.size, (8, 14, 18)), .62)
sd = Image.new("L", f.size, 0); sd.paste(al.point(lambda v: v * 6 // 10), (0, 0)); bk.paste((0, 0, 0), (0, 0), sd.filter(ImageFilter.GaussianBlur(40))); bk.paste(f, (0, 0), al)
S = 1.12; bk = bk.resize((round(w * S), round(h * S)), Image.LANCZOS); L = round(640 * S) - 540
cv = Image.new("RGB", (1080, 1350), (8, 12, 15)); cv.paste(bk.crop((L, 0, L + 1080, bk.height)), (0, 0)); cv.save(C + "cover_bg.png")

W = 960
p = fit(O("fengji.png"), W, 600, (.5, .08)); g = O("logoart.png").resize((350, 163), Image.LANCZOS); fr = Image.new("RGB", (362, 175), (255, 255, 255)); fr.paste(g, (6, 6)); p.paste(fr, (26, 398))
card(2, p, "사진: 게이머스카이, 게임사이언스", "중국발 '잠이나 자라' 이론\n'검은신화: 오공' 대표가 불 지핌", ["'3일 만에 1,000만 장' 판 게임을 만든 펑지", "발매일엔 '가서 게임하라'며", "직원들 쉬게 해 준 회사까지 나옴"])
card(3, fit(O("bird.png"), W, 590), "영상: 펑지 웨이보(12.12), AI가 만든 애니메이션", "그런 펑지가 이번 달에\nAI한테 '만화영화'를 시켜 봄", ["코드 짜기, 3D 움직임, 음악까지 AI 혼자 다 함", "펑지가 고쳐 달라고 한 횟수 '0번'", "걸린 시간 '53분'"])
card(4, fit(O("game.png"), W, 590, (.5, .4)), "게임 화면: 검은 신화: 오공", "근데 이 사람이 오공 만드는 덴\n'6년' 넘게 걸렸음ㄷㄷ", ["6년을 갈아 넣어 게임 하나 만든 사람 앞에", "AI가 '한 시간도 안 돼서'", "애니메이션을 뚝딱 내놓은 상황"])
t = O("weibo.png").crop((0, 8, 1450, 528)); d = ImageDraw.Draw(t); d.rectangle((1240, 0, 1450, 92), fill=(255, 255, 255)); d.rectangle((1444, 0, 1450, 520), fill=(255, 255, 255)); d.line((164, 466, 304, 466), fill=(226, 32, 32), width=6); d.line((1124, 302, 1398, 302), fill=(226, 32, 32), width=6); d.line((164, 356, 882, 356), fill=(226, 32, 32), width=6)
bx = Image.new("RGB", (1520, 590), (255, 255, 255)); bx.paste(t, (35, 35)); card(5, bx.resize((W, round(590 * W / 1520)), Image.LANCZOS), "펑지 웨이보 글(2026.12.12)", "그날 바로 올린 글\n한마디로 '참혹하다'", ["펑지: '\"내 뇌에 얼마 없는 주름이'", "'한 번씩 다림질돼서 점점 매끈해지는 중\"'", "", "AI가 다 해 버리니까", "머리 쓸 일이 없어진다는 얘기"])
card(6, fit(O("cctv.png").crop((330, 8, 1036, 450)), W, 600), "사진: CCTV 인터뷰(2024.10)", "그럼 사람은 뭐 하냐면\n그냥 '푹 자라'고 함", ["잘 자고, 잘 먹고, 운동하고, 남한테 잘하면", "그걸로 '완벽한 사람'이라고", "AI로 번 시간은 '그냥 낭비해도 됨'"])
card(7, O("s_ex.png").resize((W, round(1130 * W / 1500)), Image.LANCZOS), "온라인 커뮤니티 경험담(2026.12.27) 재구성", "왜 자는 게 이득이냐면\n'다음 AI'가 알아서 다 함", ["밤새 붙잡고 있던 사람만 손해라는 게", "'대수면 이론'"])
t = O("comment.png").crop((0, 150, 1535, 784)); cm = Image.new("RGB", (1535, 634), (255, 255, 255)); cm.paste(t, (0, 0)); d = ImageDraw.Draw(cm)
d.rectangle((262, 122, 1400, 206), fill=(255, 255, 255)); d.text((270, 164), "널리 알려라. 펑 대표가 대수면 이론 인증함", font=F("SemiBold", 54), fill=(40, 40, 44), anchor="lm")
d.rectangle((384, 438, 1100, 516), fill=(255, 255, 255)); d.text((392, 476), "맞음. 물 많이 마시고 많이 걷기도", font=F("ExtraBold", 54), fill=(40, 40, 44), anchor="lm")
card(8, cm.resize((W, round(634 * W / 1535)), Image.LANCZOS), "펑지 웨이보 댓글(2026.12.12) 한국어로 번역", "팬이 '대수면 이론' 꺼내니까\n본인이 '맞다'고 인증ㅋㅋ", ["나: 그래도 AI 강의라도 들어야 하지 않나?", "'펑지: 불안하다고 돈 내지 마라'", "", "나: 그럼 어떻게 배움?", "'펑지: AI한테 물어봐라'"])
card(9, fit(O("lim.jpg").crop((0, 0, 1350, 759)), W, 540), "영상: 유튜브 '이면서다'(12.22)", "근데 한국 변호사는\n'가장 멍청한 선택 중 하나'라고 함", ["'임현서 변호사' 반박은 이럼", "AI한테 일 맡기는 길을 미리 뚫어 놔야", "'새 AI 나오자마자 바로 써먹는다'"])
r = json.load(open(P + "react.json")); r[0]["out"] = P + "10.jpg"; r[0]["items"][0] = "그래서 요즘 노는중"; json.dump(r, open(P + "react.json", "w"), ensure_ascii=False, indent=1)
