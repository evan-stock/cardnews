"""20261209-rooftop 영상 슬라이드(2·5장): 검정 1080x1350, 위 영상 1080x950, 아래 우리 말자막(실제 말 받아쓰기 기준)."""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R / "scripts"))
from video_cap_card import F, wrap, fix_quotes, draw_rich_center, plain, logo
D = Path(__file__).resolve().parent; T = D / "_vt"; T.mkdir(exist_ok=True)
W, H, VY, VH = 1080, 1350, 150, 940

def base_png(src):
    im = Image.new("RGBA", (W, H), (10, 10, 12, 255))
    im.paste((0, 0, 0, 0), (0, VY, W, VY + VH))  # 영상 자리 비움
    rgb = Image.new("RGB", (W, H), (10, 10, 12)); logo(rgb, 0, 52, 44, center=True)
    im.paste(rgb.crop((0, 0, W, VY)), (0, 0))
    d = ImageDraw.Draw(im); f = F("Medium", 24); w = d.textlength(src, font=f)
    d.text((W - 30 - w, VY + VH + 12), src, font=f, fill=(150, 156, 164))
    return im

def sub_png(text, path):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = F("ExtraBold", 56); lines = fix_quotes(wrap(d, text, f, 960)); pitch = 76
    y0 = VY + VH + 70 + (0 if len(lines) > 1 else 38)
    for i, ln in enumerate(lines): draw_rich_center(d, W / 2, y0 + i * pitch, ln, f)
    im.save(path)

def banner_png(text, path):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = F("SemiBold", 38); w = d.textlength(plain(text), font=f)
    d.rounded_rectangle((W / 2 - w / 2 - 28, VY + 24, W / 2 + w / 2 + 28, VY + 24 + 66), 14, fill=(10, 10, 12, 205))
    draw_rich_center(d, W / 2, VY + 36, text, f)
    im.save(path)

def build(name, src_video, parts, subs, src, crop_y, banner=None):
    b = T / f"{name}_base.png"; base_png(src).save(b)
    segs = []
    for i, (a, z) in enumerate(parts):
        o = T / f"{name}_p{i}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-to", str(z), "-i", str(src_video),
            "-vf", f"scale=1080:-2,crop=1080:{VH}:0:{crop_y},fps=30", "-af", "aresample=44100", "-c:v", "libx264", "-crf", "18", "-c:a", "aac", "-ar", "44100", str(o)], check=True)
        segs.append(o)
    lst = T / f"{name}.txt"; lst.write_text("".join(f"file '{s.name}'\n" for s in segs))
    cat = T / f"{name}_cat.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(cat)], check=True)
    inputs = ["-i", str(cat), "-loop", "1", "-i", str(b)]
    fc = f"color=c=0x0a0a0c:s={W}x{H}:r=30[bg];[bg][0:v]overlay=0:{VY}:shortest=1[v0];[v0][1:v]overlay=0:0:shortest=1[v1]"
    last = "v1"
    for k, (a, z, t) in enumerate(subs):
        p = T / f"{name}_s{k}.png"; sub_png(t, p); inputs += ["-loop", "1", "-i", str(p)]
        fc += f";[{last}][{k + 2}:v]overlay=0:0:shortest=1:enable='between(t,{a},{z})'[s{k}]"; last = f"s{k}"
    if banner:
        a, z, t = banner; p = T / f"{name}_bn.png"; banner_png(t, p); inputs += ["-loop", "1", "-i", str(p)]
        fc += f";[{last}][{len(subs) + 2}:v]overlay=0:0:shortest=1:enable='between(t,{a},{z})'[bn]"; last = "bn"
    out = D / f"{name}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", fc, "-map", f"[{last}]", "-map", "0:a",
        "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", "-movflags", "+faststart", str(out)], check=True)
    print(out)

SRC = "영상: 온라인 확산 영상(원 게시자 미상)"
build("02", D / "video/v4.mp4", [(0, 30.5)],
      [(0, 2.6, "\"나가, 당장 나가!\""), (2.6, 5.0, "\"너 몰라? '진짜 몰라?'\""), (5.0, 7.6, "\"너 진짜 몰라? (욕설)\""),
       (14.3, 16.6, "\"왜 그래? 뭐가 문제야?\""), (16.6, 19.4, "\"이건 내 거야\" \"뭐가 문제냐고?\""),
       (21.8, 25.3, "\"이리 와, 어서\""), (25.8, 30.5, "\"아니, 이리 와\"")], SRC, 330,
      banner=(0, 14.0, "쫓겨난 손님, 동네 상인들 사이 '좀도둑'으로 소문"))
# v2: 14.2~18.5(1992·1978) + 21.9~29.5(루프탑 코리안·인스타). 18.5~21.9 편집자 삽입 화면은 뺌. 위 배너·아래 원래 자막은 crop으로 잘라냄
build("05", D / "video/v2.mp4", [(14.2, 18.5), (21.9, 29.5)],
      [(0, 1.2, "\"이 할아버지, '1992년'!\""), (1.2, 2.3, "\"그때 거기 계셨죠?\""), (2.3, 4.3, "\"난 '1978년'에 여기 왔어\""),
       (4.3, 6.4, "\"'루프탑 코리안'!\" \"그렇지\""), (6.4, 8.8, "\"인스타 하세요?\" \"인스타 안 해\""), (8.8, 11.9, "\"아니 아니, 난 '너무 늙었어'\"")], SRC, 270)
