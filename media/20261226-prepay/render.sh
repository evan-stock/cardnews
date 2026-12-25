#!/bin/bash
# 저장소 루트에서 실행. /tmp/rg.pth = realesr-general-x4v3.pth
D=media/20261226-prepay
python3 $D/build.py && python3 scripts/graphic_cards.py $D/graphics.json
python3 scripts/cover_lay_one.py $D/cand/cover_v3.png $D/01.jpg "아이유 고교 '스승' 등판" "“네놈들이 벌어서 '직접' 해라”" "“#아이유건들지마라”" 775
montage $D/0[1-8].jpg -resize 540x675 -tile 4x2 -geometry +0+0 $D/all.jpg
