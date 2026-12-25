#!/bin/bash
# 저장소 루트에서 실행
D=media/20261225-bibilike
python3 $D/mkspec.py
python3 media/20261223-ewhapill/cover.py $D/cand/cover_bg.png $D/01.jpg "연예계 '입꾹닫' 속" "비비의 '소리 없는' 하트" "" 0 0
python3 $D/cover_strip.py
python3 scripts/video_cap_card.py $D/spec_light.json; python3 scripts/react_light.py $D/react.json; python3 $D/react_cap.py
montage $D/0[1-6].jpg -resize 540x675 -tile 3x2 -geometry +0+0 $D/all.jpg
