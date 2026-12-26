"""전 여친 사진: 눈가만 부드럽게 흐림(검은 막대는 이상하다는 사용자 지적). 저장소 맨 위에서 실행. 인자: 원본 폴더"""
import sys, math
from PIL import Image, ImageDraw, ImageFilter
S = sys.argv[1] + "/"; C = "media/20261226-dickhunter/cand/"
# 눈 가림 막대: (왼쪽 끝, 오른쪽 끝, 두께) 원본 좌표
JOB = {"cafe": ("59a3e9314839d636d6e48b7df02ef86b", [((742, 384), (906, 376), 50)]),
       "four": ("3b223a34970d6950696ff2cb553d67b2", [((112, 214), (224, 196), 32), ((734, 226), (848, 240), 32), ((98, 832), (194, 786), 32), ((694, 766), (792, 774), 32)]),
       "mirror": ("44e8a744a6793c41f056f1c96e718fca", [((410, 418), (484, 439), 24)])}
for k, (f, bars) in JOB.items():
    im = Image.open(S + f + ".webp").convert("RGB")
    for (x0, y0), (x1, y1), t in bars:
        L = math.hypot(x1 - x0, y1 - y0); nx, ny = -(y1 - y0) / L * t * .62, (x1 - x0) / L * t * .62
        m = Image.new("L", im.size, 0)
        ImageDraw.Draw(m).polygon([(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)], fill=255)
        im.paste(im.filter(ImageFilter.GaussianBlur(L * (.06 if k == "four" else .09))), (0, 0), m.filter(ImageFilter.GaussianBlur(t * .16)))
    im.save(C + k + ".png")
