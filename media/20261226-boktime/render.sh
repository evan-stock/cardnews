#!/bin/bash
# 저장소 루트에서 실행
D=media/20261226-boktime
python3 $D/prep.py
python3 scripts/cover_lay_one.py $D/cand/cover_bg.png $D/01.jpg "'세종' 가라 했더니" "한은이 '버티는' 이유" "“심장을 몸에서|분리하는 것과 같다”" 700
python3 scripts/video_cap_card.py $D/spec_light.json; python3 scripts/react_light.py $D/react.json
montage $D/0[1-9].jpg -resize 540x675 -tile 5x2 -geometry +0+0 $D/all.jpg
