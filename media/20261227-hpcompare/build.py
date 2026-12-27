"""해리포터 신구 비교(4번 양식 stack, 표지는 lay one 위아래). 저장소 맨 위에서: python3 media/20261227-hpcompare/build.py <원본 폴더>"""
import sys, json, subprocess
from PIL import Image, ImageDraw, ImageFont
S = sys.argv[1]; D = 'media/20261227-hpcompare'
C = {'ron01': (30, 0, 1263, 771), 'ron26': (330, 206, 1730, 1081), 'her01c': (560, 0, 2390, 1144), 'her26': (415, 60, 1615, 810),
     'snape01b': (85, 0, 909, 515), 'snape26': (20, 0, 1520, 937), 'dumb01c': (530, 0, 2360, 1144), 'dumb26': (650, 30, 1850, 780),
     'hag01c': (250, 0, 2080, 1144), 'hag26': (210, 20, 1610, 895), 'mcg01c': (560, 0, 2390, 1144), 'mcg26c': (515, 0, 2345, 1144),
     'mal01': (0, 80, 1201, 831), 'mal26': (523, 90, 1523, 715), 'durs01': (0, 40, 980, 652), 'durs26': (560, 120, 2560, 1370)}
for k, b in C.items():
    Image.open(f'{S}/src_{k}.png').convert('RGB').crop(b).resize((1080, 675), Image.LANCZOS).save(f'{D}/cand/{k}.jpg', quality=95)
# 표지 배경: 위 2001 / 아래 2026
bg = Image.new('RGB', (1080, 1350), (8, 8, 10))
a = Image.open(f'{S}/src_harry01.png').convert('RGB').crop((0, 0, 1880, 978)).resize((1080, 562), Image.LANCZOS)
b = Image.open(f'{S}/src_harry26.png').convert('RGB').crop((230, 0, 1830, 1081)).resize((1080, 730), Image.LANCZOS)
b = b.point([min(255, round(255 * (v / 255) ** 0.82)) for v in range(256)] * 3)
# 하단 그라데이션(1.02 고정)에 얼굴이 묻히지 않게 얼굴 높이까지만 미리 밝힌다
import numpy as np
n = np.asarray(b).astype('float32'); y = np.arange(730) + 562; t = np.clip((y - 567) / 783, 0, 1)
al = np.where(t < .45, .734 * t / .45, .734 + .255 * (t - .45) / .55); g = np.clip((1 - al) ** -0.8, 1, 2.0) 
g = np.where(y > 930, np.maximum(1, g - (y - 930) / 200), g)
b = Image.fromarray(np.clip(255 * (1 - np.exp(-n * g[:, None, None] / 255 * 1.15)) / (1 - np.exp(-1.15 * g[:, None, None])) * np.minimum(g[:, None, None], 1.6) ** .35, 0, 255).astype('uint8'))
bg.paste(b, (0, 562)); bg.paste(a, (0, 0)); bg.save(f'{D}/cand/cover_bg.png')
subprocess.run(['python3', 'scripts/cover_lay_one.py', f'{D}/cand/cover_bg.png', f'{D}/01.jpg', "'25년' 만에 다시 돌아온", "'해리포터' 신구 비교", '"해리 왜케|송은이슨배님 닮음?"', '630', '0'], check=True, env={**__import__('os').environ, 'KX': '40'})
im = Image.open(f'{D}/01.jpg'); d = ImageDraw.Draw(im); f = ImageFont.truetype('assets/fonts/Pretendard-Black.otf', 76)
for y, t in ((520, '2001'), (890, '2026')): d.text((1036, y), t, font=f, fill=(255, 255, 255), anchor='rs', stroke_width=4, stroke_fill=(0, 0, 0))
im.save(f'{D}/01.jpg', quality=93)
P = [('ron01', 'ron26', '론 · 루퍼트 그린트', '앨러스테어 스타우트', '빨간 머리는 끝까지 사수함'),
     ('her01c', 'her26', '헤르미온느 · 엠마 왓슨', '아라벨라 스탠턴', '전교 1등 눈빛 그대로'),
     ('snape01b', 'snape26', '스네이프 · 앨런 릭먼', '파파 에시에두', '캐스팅 때부터 제일 시끄러웠던 자리'),
     ('dumb01c', 'dumb26', '덤블도어 · 리처드 해리스', '존 리스고', '이번 교장쌤은 미국 배우'),
     ('hag01c', 'hag26', '해그리드 · 로비 콜트레인', '닉 프로스트', '<새벽의 황당한 저주> 그 배우 맞음'),
     ('mcg01c', 'mcg26c', '맥고나걸 · 매기 스미스', '재닛 맥티어', '모자 벗어도 무서운 교수님'),
     ('mal01', 'mal26', '말포이 · 톰 펠턴', '록스 프랫', '올백 버리고 곱슬로 돌아온 도련님'),
     ('durs01', 'durs26', '이모네 부부\n리처드 그리피스·피오나 쇼', '다니엘 릭비·벨 파울리', '얄밉던 이모네도 확 젊어짐')]
spec = [{"kind": "stack", "out": f"{D}/{i:02d}.jpg", "src": "사진: 워너브러더스 / HBO",
         "frames": [{"img": f"{D}/cand/{o}.jpg", "sub": f"'2001' {on}"}, {"img": f"{D}/cand/{n}.jpg", "sub": f"'2026' {nn}"}]} for i, (o, n, on, nn, c) in enumerate(P, 2)]
json.dump(spec, open(f'{D}/spec.json', 'w'), ensure_ascii=False, indent=1)
subprocess.run(['python3', 'scripts/video_cap_card.py', f'{D}/spec.json'], check=True)
json.dump([{"kind": "reactions", "out": f"{D}/10.jpg", "bg": f"{D}/cand/cover_bg.png", "sub": "누리꾼 반응",
  "items": ["이번해리 너무 송은이닮아서\n그냥 비보티비 보는거같단말야", "일단 원조 해리가 너무 해리포터 같이 생김", "영화는 걍 캐스팅+브금이 완벽함", "진짜 해리포터 1편 다니엘 래드클리프는\n그냥 책에서 끄집어낸거같네", "저 영화를 내가 25년전 영화관에서\n봤다는게 안 믿겨짐 ㅋㅋㅋ"],
  "title": "당신은 '2001'파? '2026'파?", "note": "온라인 커뮤니티 반응(2026.12.27)"}], open(f'{D}/react.json', 'w'), ensure_ascii=False, indent=1)
subprocess.run(['python3', 'scripts/graphic_cards.py', f'{D}/react.json'], check=True)
s = Image.new('RGB', (5 * 540, 2 * 675))
for i in range(10): s.paste(Image.open(f'{D}/{i+1:02d}.jpg').resize((540, 675), Image.LANCZOS), (i % 5 * 540, i // 5 * 675))
s.save(f'{D}/all.jpg', quality=88)
