set -e
M=media/20270102-leejiyoung2
python3 $M/mk.py
KX=${KX:-610} python3 scripts/cover_lay_one.py $M/cand/cover_bg.png $M/01.jpg "이지영 '참스승' 논란" "'월 1만7천 원'의 반전" "“학생 생각한다면서|이렇게 비싸요?”" ${KY:-745}
python3 scripts/video_cap_card.py $M/spec_light.json; python3 scripts/react_light.py $M/react.json; python3 scripts/preview_sheet.py $M/ 3
