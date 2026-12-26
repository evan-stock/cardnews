#!/bin/bash
# 저장소 루트에서 실행. 표지 누끼는 먼저 cover_cut.py 0.6
D=media/20261226-chuucomment
python3 $D/mkspec.py
KX=${KX:-716} python3 scripts/cover_lay_one.py $D/cand/cover_cut_dim.png $D/01.jpg "JTBC 뉴스 출연한 '츄'" "'인스타 댓글창' 근황" "“언팔하고|갑니다 안녕”" ${KY:-330}
python3 scripts/video_cap_card.py $D/spec_light.json; python3 scripts/react_light.py $D/react.json
montage $D/0[1-9].jpg $D/10.jpg -resize 540x675 -tile 5x2 -geometry +6+6 $D/all.jpg
