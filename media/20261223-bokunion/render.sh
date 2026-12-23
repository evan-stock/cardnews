#!/bin/bash
# 저장소 루트에서 실행
D=media/20261223-bokunion
python3 $D/graphics.py
python3 $D/cover.py $D/cand/cover_bg.png $D/01.jpg "${1:-“중앙은행이 'ATM'이냐”}" "${2:-제대로 '빡친' 한국은행}" "${3:-“이제 전쟁이다”}" 610 0
python3 scripts/video_cap_card.py $D/spec_light.json; python3 scripts/react_light.py $D/react.json
montage $D/0[1-9].jpg $D/10.jpg -resize 560x700 -tile 5x2 -geometry +4+4 $D/all.jpg
