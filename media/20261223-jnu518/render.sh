#!/bin/bash
# 저장소 루트에서 실행
D=media/20261223-jnu518
python3 $D/cover.py $D/cand/cover_bg.png $D/01.jpg "${1:-전남대 총회 장소가}" "${2:-'5·18 광장'으로 바뀐 이유}" "${3:-“정면승부 미쳤네ㅋㅋㅋㅋ”}" 831 &
python3 scripts/video_cap_card.py $D/spec_light.json & python3 scripts/react_light.py $D/react.json & wait
montage $D/0[1-9].jpg $D/10.jpg -resize 540x675 -tile 5x2 -geometry +0+0 $D/all.jpg
