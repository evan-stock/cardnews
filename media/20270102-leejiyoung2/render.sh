set -e
M=media/20270102-leejiyoung2
python3 $M/mk.py
KX=610 python3 scripts/cover_lay_one.py $M/cand/cover_bg.png $M/A/01.jpg "일타 '이지영' 저격 영상" "'43만 회' 터진 이유" "“왜 을 코스프레를|하느냐 그거예요”" 745
KX=610 python3 scripts/cover_lay_one.py $M/cand/cover_bg.png $M/B/01.jpg "일타강사 '이지영' 근황" "'여론이 뒤집힌' 이유" "“학생 생각한다면서|이렇게 비싸요?”" 745
python3 scripts/video_cap_card.py $M/A/spec4.json; python3 scripts/graphic_cards.py $M/A/react.json
python3 scripts/video_cap_card.py $M/B/spec_light.json; python3 scripts/react_light.py $M/B/react.json
python3 scripts/preview_sheet.py $M/A/ 4; python3 scripts/preview_sheet.py $M/B/ 3
