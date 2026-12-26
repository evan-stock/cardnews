set -e
I=media/20261226-jennietree
python3 $I/prep.py; python3 $I/mkspec.py
KX=385 python3 scripts/cover_lay_one.py $I/cand/cover_bg.png $I/01.jpg "'나뭇가지'만 남았다는" "제니 '트리 근황' 정체" "“저 나무 탈모 걸린 거 아님?”" 828
python3 scripts/video_cap_card.py $I/spec_light.json; python3 scripts/react_light.py $I/react.json
python3 - <<'P'
from PIL import Image
I="media/20261226-jennietree/"; W=Image.new("RGB",(4*540+50,2*675+30),(120,120,120))
for k in range(7): W.paste(Image.open(f"{I}{k+1:02d}.jpg").resize((540,675)),(10+k%4*550,10+k//4*685))
W.save(I+"all.jpg",quality=90)
P
