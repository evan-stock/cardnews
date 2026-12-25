set -e
python3 media/20261225-knudrip/prep.py
python3 media/20261225-knudrip/cover_bg.py
KX=48 python3 scripts/cover_lay_one.py media/20261225-knudrip/cand/cover_bg2.jpg media/20261225-knudrip/01.jpg "안 가면 '의절'당한다는" "'경북대' 총회 근황" "“니는 뭔데 안나가냐?”" 868
python3 scripts/video_cap_card.py media/20261225-knudrip/spec_light.json
python3 scripts/react_light.py media/20261225-knudrip/react.json
python3 - <<'P'
from PIL import Image
D='media/20261225-knudrip/'; s=Image.new('RGB',(6*600,1500),(247,246,242))
for i in range(11): s.paste(Image.open(D+f'{i+1:02d}.jpg').resize((600,750)),(i%6*600,i//6*750))
s.save(D+'all.jpg',quality=88)
P
