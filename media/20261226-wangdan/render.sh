#!/bin/bash
# 저장소 루트에서 실행
D=media/20261226-wangdan
python3 $D/cover_bg.py yna; python3 $D/cover_person.py; python3 $D/prep.py; python3 $D/mkspec.py
KX=${KX:-662} python3 scripts/cover_lay_one.py $D/cand/cover_bg_person.png $D/01.jpg "천안문 주역이 '샤라웃'한" "한국 대학생 '총궐기'" "“젊은 세대는|침묵하면 안 된다”" ${KY:-815}
python3 scripts/video_cap_card.py $D/spec_light.json; python3 scripts/react_light.py $D/react.json
montage $D/0[1-9].jpg -resize 540x675 -tile 5x2 -geometry +4+4 $D/all.jpg
