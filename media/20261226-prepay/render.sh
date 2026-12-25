#!/bin/bash
# 저장소 루트에서 실행
D=media/20261226-prepay
python3 $D/mkspec.py
python3 scripts/cover_lay_one.py $D/cand/cover_A.png $D/01.jpg "“선결제 왜 안 해?” 댓글에" "'스승'까지 등판한 이유"
python3 scripts/video_cap_card.py $D/spec_light.json; python3 scripts/react_light.py $D/react.json
montage $D/0[1-8].jpg -resize 540x675 -tile 4x2 -geometry +0+0 $D/all.jpg
