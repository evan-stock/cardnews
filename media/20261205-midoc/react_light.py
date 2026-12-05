import sys, json
sys.path.insert(0, '/home/claude/cardnews/scripts')
from PIL import Image, ImageDraw
from xpost_cards import W, H, YE, F
from video_cap_card import wrap, plain, fix_quotes, draw_rich_center, logo
s = json.load(open(sys.argv[1]))[0]
BGC = (247, 246, 242); INK = (24, 24, 28)
im = Image.new("RGB", (W, H), BGC); d = ImageDraw.Draw(im)
f = F("Black", 40); x0, x1 = 70, W - 70
blocks = []
for it in s["items"]:
    lines = []
    for para in it.split("\n"): lines += wrap(d, para, f, x1 - x0 - 64)
    blocks.append(lines)
ft = F("Black", 54); tl = fix_quotes(wrap(d, s["title"], ft, 900))
total = 52 + 40 + sum(52 * len(b) + 52 + 26 for b in blocks) + 14 + 73 * len(tl) + 20 + 36
y = max(80, round(640 - total / 2))
# sub tag: dark gray text centered
fs = F("SemiBold", 32); w = d.textlength(s["sub"], font=fs)
d.text((W / 2 - w / 2, y), s["sub"], font=fs, fill=(90, 92, 98)); y += 52 + 40
for lines in blocks:
    h = 52 * len(lines) + 52
    d.rectangle((x0, y, x1, y + h), fill=(255, 255, 255), outline=YE, width=5)
    for i, ln in enumerate(lines):
        d.text((x0 + 32, y + 24 + i * 52), plain(ln), font=f, fill=(12, 12, 14))
    y += h + 26
y += 14
for i, ln in enumerate(tl):
    draw_rich_center(d, W / 2, y + i * 73, ln, ft, base=INK, marker=True)
y += 73 * len(tl) + 6
fn = F("Medium", 24); w = d.textlength(s["note"], font=fn)
d.text((W / 2 - w / 2, y), s["note"], font=fn, fill=(140, 142, 148)); y += 36
print("bottom", y)
logo(im, 0, H - 78, 40, center=True, dark=True)
im.save(s["out"], quality=92)
