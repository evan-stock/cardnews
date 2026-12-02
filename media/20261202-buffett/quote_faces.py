"""버핏 5장: 얼굴 사진 + 꼭지 없는 네모 말상자(사용자 요청 12.2). graphic_cards 틀(배경·꼬리표·결론·로고)을 그대로 쓴다.
rows: [{"face","crop","name","role","t","side":"left|right"}]"""
import json, sys
from pathlib import Path
sys.path.insert(0, "scripts")
import graphic_cards as G
from PIL import ImageDraw

def k_faces(im, s):
    d = ImageDraw.Draw(im)
    y = G.tag(d, s["_y0"], s["sub"]) + 56 if s.get("sub") else s["_y0"]
    FS = 190
    for r in s["rows"]:
        fc = G.face_img(r["face"], FS, r.get("crop"))
        f = G.F("Black", 40)
        bw = 640
        lines = G.fix_quotes(G.wrap(d, r["t"], f, bw - 72))
        bh = 56 + 58 * len(lines)
        left = r.get("side", "left") == "left"
        fx = 100 if left else G.W - 100 - fc.width
        bx = fx + fc.width + 30 if left else fx - 30 - bw
        block = max(fc.height + 86, bh)
        fy = y
        im.paste(fc, (fx, fy)); d = ImageDraw.Draw(im)
        for i, (txt, ft, col) in enumerate(((r["name"], G.F("Black", 30), G.WHITE), (r.get("role", ""), G.F("Medium", 22), G.MU))):
            if txt:
                w = d.textlength(txt, font=ft)
                d.text((fx + fc.width / 2 - w / 2, fy + fc.height + 12 + i * 40), txt, font=ft, fill=col)
        by = fy + (fc.height - bh) // 2
        d.rectangle((bx, by, bx + bw, by + bh), fill=G.WHITE)
        for i, ln in enumerate(lines):
            xx = bx + 36
            for p, hl in G.parts(ln):
                d.text((xx, by + 26 + i * 58), p, font=f, fill=(200, 150, 0) if hl else (12, 12, 14))
                xx += d.textlength(p, font=f)
        y += block + 50
    return im, G.footer(im, s, y + 10)

G.KINDS["faces"] = k_faces
if __name__ == "__main__":
    G.main()
