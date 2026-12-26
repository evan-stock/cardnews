set -e
D=media/20261227-wigeunwoo
python3 $D/cover_bg.py
python3 scripts/cover_lay_one.py $D/cand/cover_src.png $D/01.jpg "'전라도·여자 좋다' 박수에" "'욕' 박은 위근우" "“이게 폭력이라고|시X롬들아”" 640
python3 $D/quotes.py
python3 scripts/video_cap_card.py $D/spec_dark.json
python3 scripts/graphic_cards.py $D/react.json
python3 -c "
from PIL import Image
o=Image.new('RGB',(5*432,2*540),'white')
for i in range(9):o.paste(Image.open(f'$D/0{i+1}.jpg').resize((432,540)),(i%5*432,i//5*540))
o.save('$D/all.jpg',quality=88)"
