"""2장: 6번 흰 배경 single 틀에 영상과 말자막을 얹는다. 저장소 맨 위에서 실행."""
import subprocess, sys
sys.path.insert(0, "scripts")
from PIL import Image, ImageDraw
import video_cap_card as v
D = "media/20261228-ynuparody/"; CLIP = D + "video/clip.mp4"; BW, BH = 1000, 516  # 위 50px(박힌 출처 글씨)는 잘라내고 상자 아래 출처 줄로 대신
SUBS = [(0, 2.5, "저희들을 극우라고\n매도하는 사람이 있다면"), (2.5, 7.06, "그리고 저의 이 발언이\n극우라고 매도된다면"),
        (7.06, 9.63, "전 시원하게\n극우하겠습니다"), (9.63, 12.63, "우리가 국가보안법을\n위반했습니까?"),
        (12.63, 14.33, "대북 송금을 했습니까?"), (14.33, 17.82, "삼권분립과 자유는\n당연한 게 아니고요"),
        (17.82, 21.31, "'조희대가 탄핵되는 것이\n당연한 겁니까?'"), (21.31, 24.64, "민주주의는..."), (24.64, 27, "감사합니다")]
SUBS = [(max(0, a - .23), b - .23, t) for a, b, t in SUBS]  # 앞 0.23초(예고편 꼬리와 '딱' 소리)를 잘라낸 만큼 당김
base = v.single({"theme": "light", "video": CLIP, "t": 1, "box_w": BW, "box_h": BH, "src": "출처: 영남대학교 교육방송국 UBS",
                 "title": "갑자기 눈빛 바뀌더니\n'당연한 일이고요' 밈 재연ㅋㅋ"})
# 상자 위치: single()과 같은 계산
ts = 64; lg = round(ts * 73 / 54); gh = round(ts * 52 / 54)
Y = round(675 - (BH + 38 + 42 + lg + gh) / 2); X = (1080 - BW) // 2
base.save("/tmp/base.png")
corner = Image.new("L", (BW, BH), 255); ImageDraw.Draw(corner).rounded_rectangle((0, 0, BW - 1, BH - 1), 18, fill=0)
cr = Image.new("RGBA", (BW, BH)); cr.paste(base.crop((X, Y - 1, X + 1, Y)).resize((BW, BH)), (0, 0), corner)
cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-r", "30", "-i", "/tmp/base.png", "-i", CLIP]
fc = f"[1:v]crop=1080:558:0:50,scale={BW}:-2,crop={BW}:{BH}:0:0,setsar=1[c];[0:v][c]overlay={X}:{Y}:shortest=1[b0]"
for i, (a, b, t) in enumerate(SUBS):
    blk = Image.new("RGB", (BW, BH), (0, 0, 0)); wht = Image.new("RGB", (BW, BH), (255, 255, 255))
    out = []
    for bg in (blk, wht):
        im = v.shade(bg, alpha=130); v.subtitle(im, t, BH - 40, size=46); out.append(im)
    # 검은·흰 바탕 두 번 그려 투명도 역산
    import numpy as np
    B, Wt = (np.asarray(o).astype("int32") for o in out)
    al = (255 - (Wt - B).max(2)).clip(0, 255)
    rgb = (B * 255 / np.maximum(al, 1)[..., None]).clip(0, 255)
    ov = Image.fromarray(np.dstack([rgb, al]).astype("uint8"), "RGBA"); ov.alpha_composite(cr); ov.save(f"/tmp/s{i}.png")
    cmd += ["-i", f"/tmp/s{i}.png"]; fc += f";[b{i}][{i + 2}:v]overlay={X}:{Y}:enable='gte(t,{a})*lt(t,{b})'[b{i + 1}]"
cmd += ["-filter_complex", fc, "-map", f"[b{len(SUBS)}]", "-map", "1:a", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
        "-r", "30", "-c:a", "aac", "-b:a", "160k", "-t", "26.7", "-movflags", "+faststart", D + "02.mp4"]
subprocess.run(cmd, check=True)
