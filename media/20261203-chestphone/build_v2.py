"""v2(사용자 지시 12.3 '원본 사진 거의 그대로, 원본 게시물을 우리 디자인으로'): todopick 원본 캐러셀 장면을 크롬 화면으로 받아(raw/) 6번 흰 배경 틀에 넣는다.
뺀 장: 3장 밈(개구리 그림), 8장 아래 'A양이 뛰어내리는' 장면(자해 묘사)."""
import json, sys, shutil, subprocess; sys.path.insert(0, ".")
from PIL import Image
D = "media/20261203-chestphone/"; R = D + "raw/"; V = D + "v2/"
def crop(src, box, out):
    Image.open(R + src + ".jpg").convert("RGB").crop(box).save(V + "c_" + out + ".jpg", quality=94); return V + "c_" + out + ".jpg"
A = (0, 60, 1080, 668); B = (0, 0, 1080, 608)
caps = {
 "02": crop("s02a", (38, 25, 1043, 470), "02"),
 "03": crop("s02b", (38, 140, 1043, 772), "03"),
 "04": crop("s04", (0, 74, 1080, 680), "04"),
 "05": crop("s05b", B, "05"), "06": crop("s06b", B, "06"), "07": crop("s07b", B, "07"),
 "08": crop("s08a", A, "08"), "09": crop("s09b", B, "09"), "10": crop("s10a", A, "10"), "11": crop("s11b", B, "11"),
}
EV = "에브리타임 게시글(온라인 커뮤니티 확산) 화면"; OBS = "OBS 뉴스픽 화면"
T = [("02", EV, "'여자가 숨기기 유리하다'\n대학 커뮤니티에 돌던 '음모론'"),
     ("03", EV, "댓글 반응도 '설마'\n'금속탐지기도 애매할 텐데'"),
     ("04", OBS, "그런데 고등학교 시험장에서\n'진짜로' 벌어졌다"),
     ("05", OBS, "1학기 기말고사 치던 고1\n폰 2대는 '가슴 부위'에"),
     ("06", OBS, "시험지 찍는 모습을\n감독 교사가 '목격'"),
     ("07", OBS, "'여교사 휴게실'로 데려가\n스스로 꺼내게 했다"),
     ("08", OBS, "학교가 아버지에게\n'부정행위 사실'을 알렸다"),
     ("09", OBS, "아버지가 고소한 건\n평소 알던 '부장 교사'"),
     ("10", OBS, "경찰은 '무혐의'\n학교는 '교권 침해'로 신고"),
     ("11", OBS, "그런데 교권보호위원회는\n'교권 침해 아니다'")]
spec = []
for n, s, t in T:
    ex = {"box_bg": [255, 255, 255]} if n in ("03",) else {}
    spec.append({"kind": "single", "out": V + n + ".jpg", "cap": caps[n], "fit": "contain", "cap_max_h": 760,
                 "src": s, "title": t, "theme": "light", **ex})
json.dump(spec, open(V + "spec_light.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/video_cap_card.py", V + "spec_light.json"], check=True)
# 표지: 원본 표지 사진(위 1080x550) + 에타 글 머리(원본 표지처럼 왼쪽 아래 겹침) → lay one
ph = Image.open(R + "s01a.jpg").convert("RGB").crop((0, 0, 1080, 545))
ph = ph.resize((int(1080 * 900 / 545), 900), Image.LANCZOS); x0 = (ph.size[0] - 1080) // 2 + 120
cv = Image.new("RGB", (1080, 1350), (8, 8, 10)); top = ph.crop((x0, 0, x0 + 1080, 900))
mask = Image.linear_gradient("L").resize((1080, 260)).point(lambda v: 255 - v)  # 640~900 서서히 검정으로
m = Image.new("L", (1080, 900), 255); m.paste(mask, (0, 640)); cv.paste(top, (0, 0), m)
et = Image.open(R + "s02a.jpg").convert("RGB").crop((38, 25, 1043, 290)); et = et.resize((int(et.size[0] * 0.62), int(et.size[1] * 0.62)))
cv.paste(et, (70, 560)); cv.save(V + "cover_bg.jpg", quality=95)
from cardnews.render import render
f = render([{"t": "결국 이번에 현실이 됐다는\n'부정행위 음모론'", "b": "", "lay": "one", "image": V + "cover_bg.jpg"}], V + "tmp")
shutil.copy(f[0], V + "01.jpg"); shutil.rmtree(V + "tmp")
ims = [Image.open(V + f"{i:02d}.jpg").resize((360, 450)) for i in range(1, 12)]
c = Image.new("RGB", (370 * 4, 460 * 3), (40, 40, 40))
for i, im in enumerate(ims): c.paste(im, ((i % 4) * 370, (i // 4) * 460))
c.save(V + "all.jpg", quality=88)
