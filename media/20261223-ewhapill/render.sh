#!/bin/bash
# 저장소 루트에서 실행
D=media/20261223-ewhapill
python3 $D/graphics.py && python3 $D/mkspec.py
KX=${KX:-} ; [ -z "$KX" ] && unset KX
python3 $D/cover.py $D/cand/cover_bg.png $D/01.jpg "'이대'까지 합세한 총회" "'남녀갈등' 문화 끝나는 분위기" "“왜 화면만 켜면 매일 전시상황일까”" 850 &
python3 scripts/video_cap_card.py $D/spec_light.json & python3 scripts/react_light.py $D/react.json & wait
montage $D/0[1-9].jpg $D/10.jpg -resize 540x675 -tile 5x2 -geometry +0+0 $D/all.jpg
