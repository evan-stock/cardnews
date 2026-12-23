#!/bin/bash
# 저장소 루트에서 실행
D=media/20261224-studentbridge
python3 $D/cover_bg.py
python3 $D/cover.py $D/cand/cover_bg.png $D/01.jpg "신촌에서 국회까지 '1시간 50분'" "서강대교 꽉 채운 '학생들'" "" 
python3 scripts/video_cap_card.py $D/spec_light.json; python3 $D/timeline.py; python3 scripts/react_light.py $D/react.json
montage $D/0[1-9].jpg $D/10.jpg -resize 540x675 -tile 5x2 -geometry +0+0 $D/all.jpg
