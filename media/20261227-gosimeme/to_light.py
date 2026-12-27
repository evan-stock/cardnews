"""에브리타임 다크 모드 캡처를 흰 화면으로 바꾼다(밝기만 뒤집고 색은 유지, 프로필 그림·첨부 사진은 원본 그대로). 저장소 맨 위에서 실행."""
import numpy as np
from PIL import Image, ImageDraw
C = "media/20261227-gosimeme/cand/"
# 이름: (위에서 잘라낼 높이, 원본 그대로 둘 칸들(x0,y0,x1,y1,둥글기))
S = {"yea": (118, [(52, 139, 130, 218, 17)]),
     "chokbeop": (0, [(49, 23, 97, 71, 11), (106, 214, 154, 263, 11), (106, 462, 154, 511, 11)]),
     "poktan": (92, [(49, 111, 122, 185, 16)]),
     "damim": (0, [(73, 32, 151, 111, 17), (73, 293, 826, 465, 24)])}
for n, (top, keep) in S.items():
    im = Image.open(C + n + ".png").convert("RGB")
    a = np.asarray(im).astype(np.float32)
    hi, lo = a.max(2), a.min(2)
    L = (hi + lo) / 2
    L2 = np.where(L < 22, 255, 255 - (L - 17) / 238 * 235).clip(0, 255)
    out = a - L[..., None]
    out = np.where((hi - lo)[..., None] > 14, out, 0) + L2[..., None]
    new = Image.fromarray(out.clip(0, 255).astype(np.uint8))
    m = Image.new("L", (im.width * 4, im.height * 4), 0)
    for x0, y0, x1, y1, r in keep:
        # 둘레에 남는 어두운 테두리 지우기: 바로 옆 바탕색으로 칠한 뒤 살짝 안쪽만 원본을 얹는다
        ImageDraw.Draw(new).rectangle((x0 - 3, y0 - 3, x1 + 3, y1 + 3), fill=new.getpixel((x0 - 7, y0 + 20)))
        x0, y0, x1, y1 = x0 + 3, y0 + 3, x1 - 3, y1 - 3
        ImageDraw.Draw(m).rounded_rectangle((x0 * 4, y0 * 4, x1 * 4, y1 * 4), r * 4, fill=255)
    new.paste(im, (0, 0), m.resize(im.size, Image.LANCZOS))
    new.crop((0, top, im.width, im.height)).save(C + n + "_w.png")
