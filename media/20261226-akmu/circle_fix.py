"""찬혁 원 사진: 제미나이 복원본 화면 캡처에서 원에 들어갈 부분만 자른다. 인자: 화면 캡처."""
import sys
from PIL import Image
g = Image.open(sys.argv[1]).convert("RGB").crop((125, 60, 725, 660))
g.resize((1000, 1000), Image.LANCZOS).save("media/20261226-akmu/cand/chanhyuk2.png")
