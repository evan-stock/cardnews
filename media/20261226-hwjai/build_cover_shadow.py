"""표지 배경 최종: 원본 셀카(cover_bg_raw) + 누끼 그림자(75%, +18/+14, 블러 22). 저장소 맨 위에서 실행."""
from PIL import Image, ImageFilter, ImageChops
C = "media/20261226-hwjai/cand/"
im = Image.open(C + "cover_bg_raw.png").convert("RGB"); al = Image.open(C + "alpha.png").convert("L")
sh = ImageChops.offset(al, 18, 14).filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v * .75))
bg = im.copy(); bg.paste((0, 0, 0), (0, 0), sh); bg.paste(im, (0, 0), al); bg.save(C + "cover_bg_final.png")
