#!/bin/bash
# 저장소 맨 위에서 실행
D=media/20261227-moduaidev
(cd $D && python3 cover_bg3.py)
KX=530 python3 scripts/cover_lay_one.py $D/cand/cover_bg.png $D/01.jpg "'클로드' 안 부럽다던" "'모두의 AI' 개발 썰" "“Claude code 안 썼으면|오픈도 못했을것 같네요”" 828
python3 $D/build_inner.py
montage $D/0[1-8].jpg -resize 540x675 -tile 4x2 -geometry +4+4 $D/all.jpg
