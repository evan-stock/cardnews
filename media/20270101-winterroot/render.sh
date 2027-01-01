#!/bin/bash
set -e
D=media/20270101-winterroot
python3 $D/build.py
NO_QUOTE='윈터 본인 댓글 카드가 한마디 역할' python3 scripts/cover_lay_one.py $D/cand/cover_bg.png $D/01.jpg "사람 사는 거 다 '똑같다'는" "'윈터'가 인스타에 단 댓글"
python3 $D/card_on.py
python3 scripts/video_cap_card.py $D/spec_light.json
python3 scripts/react_light.py $D/react.json
