#!/bin/bash
# 저장소 루트에서 실행
D=media/20261224-jipgeson
python3 $D/mkspec.py
python3 $D/cover.py $D/cand/cover_bg.png $D/01.jpg "갈라치기하려 '주작'하다" "걸렸다는 '집게손' 폭로글" "“마녀사냥으로 죽었습니다”" ${KY:-800} 0
python3 scripts/video_cap_card.py $D/spec_light.json; python3 scripts/react_light.py $D/react.json
montage $D/0[1-9].jpg -resize 540x675 -tile 5x2 -geometry +0+0 $D/all.jpg
