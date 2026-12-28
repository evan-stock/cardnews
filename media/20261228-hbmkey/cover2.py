"""표지 2차: 공식 미디어 키트 사진 인물 + SBS D포럼 강연 무대 (흐린 무대) 배경. 저장소 맨 위에서 실행."""
import os, subprocess, sys
from PIL import Image, ImageFilter
C = "media/20261228-hbmkey/cand"; W, H = 1080, 1350
if not os.path.exists(f"{C}/person_kit.png"):
    from rembg import remove, new_session
    remove(Image.open(f"{C}/kit.png"), session=new_session("isnet-general-use")).save(f"{C}/person_kit.png")
s = Image.open(f"{C}/stage_wide_raw.jpg").convert("RGB").crop((112, 110, 660, 640))  # 강연 무대(로고 아래)
k = H / s.height; s = s.resize((round(s.width * k), H), Image.LANCZOS)
im = s.crop((150, 0, 150 + W, H)).filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(v * .85)).convert("RGBA")
per = Image.open(f"{C}/person_kit.png"); z = 0.64
per = per.resize((round(per.width * z), round(per.height * z)), Image.LANCZOS)
a = per.getchannel("A").point(lambda v: 0 if v < 24 else v); per.putalpha(a)
lay = Image.new("RGBA", (W, H)); lay.paste(per, (-8, 62), per)
sh = Image.new("L", (W, H)); sh.paste(lay.getchannel("A").point(lambda v: v * 3 // 4), (18, 14)); sh = sh.filter(ImageFilter.GaussianBlur(22))
im.paste((0, 0, 0, 255), (0, 0), sh); im.alpha_composite(lay); im.convert("RGB").save(f"{C}/cover_c.png")
subprocess.run([sys.executable, "scripts/cover_lay_one.py", f"{C}/cover_c.png", "media/20261228-hbmkey/01.jpg",
                "'인류 멸망' 막을 열쇠", "'한국'이 쥐고 있는 이유", "“HBM 팔지 말라”", "800"], check=True)
