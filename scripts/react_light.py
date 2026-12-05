"""6번 양식(흰 배경) 누리꾼 반응 장 (2026.12.05 사용자 확정: "6번 양식에서 누리꾼 반응 장 재구성해서 넣으라 하면 이렇게").
실제 댓글을 노란 테두리 흰 박스(굵은 검정 Black 40)에 세로로 쌓고, 위 진한 회색 소제목 sub, 아래 검정 결론 title('강조' 노란 형광펜),
회색 출처 note, 하단 가운데 검정 로고. 바탕 미색(247,246,242). spec은 graphic_cards.py reactions와 같다.
사용: python scripts/react_light.py spec.json   예시: media/20261205-midoc/react.json"""
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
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
ft = F("Black", 54); tl = fix_quotes(wrap(d, s["title"], ft, 900)) if s.get("title") else []  # 결론 줄 없이도 됨(2026.12.06)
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
