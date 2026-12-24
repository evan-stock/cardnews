#!/bin/bash
# 저장소 루트에서 실행
D=media/20261224-celebspeak
python3 $D/mkspec.py
python3 media/20261223-ewhapill/cover.py $D/cand/cover_v3.png $D/01.jpg "다들 '입꾹닫'할 때" "'할 말' 한 연예인들" "“대학생들 눈 부셔서 밤에도 선글라스 껴”" ${KY:-820} 0
python3 scripts/video_cap_card.py $D/spec_light.json; python3 scripts/react_light.py $D/react.json
montage $D/0[1-8].jpg -resize 540x675 -tile 4x2 -geometry +0+0 $D/all.jpg
