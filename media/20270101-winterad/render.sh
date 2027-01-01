#!/bin/bash
# 저장소 맨 위에서 실행
set -e
D=media/20270101-winterad
python3 $D/build.py
ffmpeg -v error -y -ss 5 -i $D/video/ad.mp4 -frames:v 1 $D/cand/adf.png
ffmpeg -v error -y -ss 13.5 -i $D/video/ad.mp4 -frames:v 1 $D/cand/ad5.png
NO_QUOTE='제목이 윈터 본인 메시지 인용이고 제공 자막 카드가 붙음' python3 scripts/cover_lay_one.py $D/cand/cover_bg.png $D/01.jpg "“너네 '뭘' 제공한 거야?”" "'윈터'도 놀란 MBC 광고"
python3 scripts/video_cap_card.py $D/spec_light.json
python3 scripts/react_light.py $D/react.json
# 4장: 카드 틀 안 사진 자리에 광고 영상을 얹는다
python3 - <<'P'
from PIL import Image, ImageDraw
from pathlib import Path
import json
D="media/20270101-winterad/cand/"
bh=round(720*1000/1280); y=round(675-(bh+80+87+62)/2)
b=Image.open(D+"04_base.png").convert("RGBA"); m=Image.new("L",b.size,255)
ImageDraw.Draw(m).rounded_rectangle((42,y+2,1037,y+bh-3),17,fill=0)
b.putalpha(m); b.save(D+"04_over.png"); Path(D+"y.txt").write_text(str(y))
P
ffmpeg -v error -y -i $D/video/ad.mp4 -loop 1 -i $D/cand/04_over.png -filter_complex "[0:v]scale=1000:562,pad=1080:1350:40:$(cat $D/cand/y.txt):white[v];[v][1:v]overlay=shortest=1,format=yuv420p" -c:v libx264 -preset fast -crf 18 -r 30 -c:a aac -ar 48000 -b:a 160k -use_editlist 0 -movflags +faststart $D/04.mp4
