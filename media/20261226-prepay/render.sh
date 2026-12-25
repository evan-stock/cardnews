#!/bin/bash
# 저장소 루트에서 실행
D=media/20261226-prepay
python3 $D/mkspec.py
python3 scripts/cover_lay_one.py $D/cand/cover_v2.png $D/01.jpg "아이유 고교 '스승' 등판" "“네놈들이 벌어서 '직접' 해라”" "“#아이유건들지마라”" 890
python3 scripts/video_cap_card.py $D/spec_light.json; python3 scripts/react_light.py $D/react.json
montage $D/0[1-6].jpg -resize 640x800 -tile 3x2 -geometry +0+0 $D/all.jpg
