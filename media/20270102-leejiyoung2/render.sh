set -e
M=media/20270102-leejiyoung2
KX=${KX:-610} python3 scripts/cover_lay_one.py $M/cand/cover_bg.png $M/01.jpg "일타강사 '이지영' 근황" "'여론이 뒤집힌' 이유" "“학생 생각한다면서|이렇게 비싸요?”" ${KY:-745}
python3 $M/inner.py; python3 scripts/preview_sheet.py $M/ 3
