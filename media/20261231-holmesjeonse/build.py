"""20261231-holmesjeonse 안쪽 장(6번 흰 배경) + 4장 영상. 저장소 맨 위에서 실행. 표지는 cover_bg.py → cover_lay_one.py → cover_card.py."""
import json, subprocess, sys
sys.path.insert(0, "scripts")
import numpy as np
from PIL import Image, ImageDraw
import video_cap_card as v
D = "media/20261231-holmesjeonse/"; C = D + "cand/"
KBS, DMBC = "영상: KBS뉴스 대구경북(12.30)", "영상: 대구MBC 뉴스데스크(12.30)"
def crop(n, box, out): Image.open(n).convert("RGB").crop(box).save(C + out)
crop(C + "f_bldg.png", (112, 60, 1660, 955), "p2.png")
a = Image.open(C + "f_promo.png").convert("RGB").crop((975, 300, 1791, 745)).resize((1632, 890), Image.LANCZOS)
import os
if os.path.exists("/tmp/w/pr4.png"): a = Image.blend(a, Image.open("/tmp/w/pr4.png").convert("RGB").resize(a.size, Image.LANCZOS), .5)
if not os.path.exists(C + "p3.png") or os.path.exists("/tmp/w/pr4.png"): a.save(C + "p3.png")
crop(C + "f_talk.png", (250, 128, 1560, 830), "p5.png")
crop(C + "../cand/press.jpg", (0, 130, 1200, 640), "p6.png")
crop(C + "w107.png", (330, 60, 1660, 905), "p7.png")
crop(C + "f_sign2.png", (250, 0, 1650, 803), "p8.png")
# 9장: 기사 제목 + 해당 문단(빨간 밑줄)
h, p1, p2 = [Image.open(C + f"art_{k}.png").convert("RGB") for k in ("h", "p1", "p2")]
po = Image.open(C + "art_poster.png").convert("RGB").resize((1312, 418), Image.LANCZOS)
for x0, x1, y in ((438, 636, 47), (618, 1016, 101)): ImageDraw.Draw(p2).line((x0, y, x1, y), fill=(226, 32, 32), width=5)
y1 = 40 + h.height + 26; y2 = y1 + po.height + 34; z = Image.new("RGB", (1392, y2 + p2.height + 34), (255, 255, 255))
z.paste(h, (40, 40)); z.paste(po, (40, y1)); z.paste(p2, (40, y2)); z.save(C + "p9.png")
R = [("02", "p2.png", KBS + " 화면(2019.11.10 방송분)", "2019년 11월 10일 '구해줘! 홈즈' 대구 편", "자기 건물을 '매물'로 소개한\n공인중개사 집주인"),
 ("03", "p3.png", KBS + " 화면", "방송이 나간 뒤 부동산 중개 사이트에는", "'홈즈 출연' 이력을 내걸고\n세입자를 모았다"),
 ("05", "p5.png", DMBC + " 화면", "또 다른 사회초년생 세입자의 집은", "경매 넘어가기 '열흘 전'에\n전세 계약을 갱신했다"),
 ("06", "p6.png", "사진: 전세사기·깡통전세 피해 대구대책위", "결국 세입자들은 12월 30일 집단 고소에 나섰다", "건물 17채에 120여 가구\n피해 추산 '52억 원'"),
 ("07", "p7.png", KBS + " 화면", "경찰이 사기 혐의로 수사하는 가운데 집주인은", "\"보증금 반환 늦어져 '죄송',\n법적 절차 성실히 임할 것\""),
 ("08", "p8.png", KBS + " 화면", "그런데 2025년 6월 이후 처음 계약한 세입자는", "전세사기 '특별법'으로\n보호도 못 받는다"),
 ("09", "p9.png", "중앙일보(2023.01.11) 기사 화면", "'홈즈' 출연자가 전세사기 논란에 휩싸인 건 처음이 아니다", "2019년 같은 해 5월 방송엔\n'413채 빌라왕'이 나왔다")]
rows = [dict(theme="light", kind="single", fit="contain", box_w=1000, cap_max_h=880, sub_pos="below", box_bg=[255] * 3, cap=C + n, src=src, sub=u, title=t, out=f"{D}{k}.jpg") for k, n, src, u, t in R]
json.dump(rows, open(D + "spec_light.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/video_cap_card.py", D + "spec_light.json"], check=True)
subprocess.run([sys.executable, "scripts/react_light.py", D + "react.json"], check=True)
# 4장: 영상(실제 말자막)
S0, T, BW, BH = 31.3, 30.7, 1000, 640
SUBS = [(31.35, 34.6, "지난 4월 한 세입자도\n20여 년간 모은 2억 5천만 원으로"), (34.6, 38.1, "A씨와 전세 계약을 맺었습니다"), (38.4, 40.4, "보증보험 가입이 가능하고"),
 (40.4, 44.2, "전 세입자에게 보증금도\n돌려줬다는 말을 믿었습니다"), (44.55, 46.6, "하지만 두 달 뒤 이사해 보니"), (46.6, 50.1, "전 세입자는 보증금을\n돌려받지 못한 상태였습니다"),
 (50.3, 54.9, "“완전히 신뢰했고 이사하는 그 당일날\n('임차권등기'가) 들어왔다는 게 제일 충격이었어요”"), (55.2, 58.9, "“처음부터 그냥 '속일 작정'으로\n나를 속였구나”"), (59.15, 62.0, "결국 집은 12월 초 경매에 넘어갔습니다")]
base = v.single(dict(theme="light", video=D + "video/y2.mp4", t=33, crop=[440, 0, 1659, 780], box_w=BW, box_h=BH, src=KBS, sub="2026년 4월, 이 집주인과 계약한 한 세입자는", title="20년 모은 '2억 5천' 넣었다가\n이사 당일 알게 된 사실"))
base.save("/tmp/base.png"); lg, gh = round(64 * 73 / 54), round(64 * 52 / 54); Y = round(675 - (58 + BH + 38 + 42 + lg + gh) / 2); X = 40
m = Image.new("L", (BW, BH), 255); ImageDraw.Draw(m).rounded_rectangle((0, 0, BW - 1, BH - 1), 18, fill=0)
cr = Image.new("RGBA", (BW, BH)); cr.paste((247, 246, 242), (0, 0), m); cr.save("/tmp/cr.png")
vid = D + "video/y2.mp4"
cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-r", "30", "-i", "/tmp/base.png", "-ss", str(S0), "-t", str(T), "-i", vid, "-i", "/tmp/cr.png"]
fc = f"[1:v]crop=1219:780:440:0,scale={BW}:{BH},setsar=1[c];[c][2:v]overlay=0:0[c2];[0:v][c2]overlay={X}:{Y}:shortest=1[b0]"
for i, (s, e, t) in enumerate(SUBS):
    o = []
    for bg in ((0, 0, 0), (255, 255, 255)):
        im = Image.new("RGB", (BW, BH), bg); v.subtitle(im, t, BH - 34, size=44); o.append(np.asarray(im).astype("int32"))
    al = (255 - (o[1] - o[0]).max(2)).clip(0, 255); rgb = (o[0] * 255 / np.maximum(al, 1)[..., None]).clip(0, 255)
    Image.fromarray(np.dstack([rgb, al]).astype("uint8"), "RGBA").save(f"/tmp/s{i}.png")
    cmd += ["-i", f"/tmp/s{i}.png"]; fc += f";[b{i}][{i + 3}:v]overlay={X}:{Y}:enable='gte(t,{s - S0:.2f})*lt(t,{e - S0:.2f})'[b{i + 1}]"
cmd += ["-filter_complex", fc, "-map", f"[b{len(SUBS)}]", "-map", "1:a", "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "160k", "-t", str(T), "-movflags", "+faststart", D + "04.mp4"]
subprocess.run(cmd, check=True)
