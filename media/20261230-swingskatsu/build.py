import json, sys
from PIL import Image
D = "media/20261230-swingskatsu/"
r = Image.open(D + "cand/r3.jpg"); print(r.size)
r.crop((502, 902, 998, 1458)).resize((992, 1112), Image.LANCZOS).save(D + "cand/raspo.png")
s = Image.open(D + "cand/story.png"); s.crop((0, 120, 1080, 1790)).save(D + "cand/story_c.png")
L = {"theme": "light", "kind": "single", "fit": "contain", "sub": ""}
json.dump([
 {**L, "box_w": 860, "cap_max_h": 860, "cap": D + "cand/raspo_c.png", "src": "사진: MBC 라디오스타(2020.12.30)", "title": "원래 '돈까스' 하면\n10년 넘게 스윙스였음", "out": D + "02.jpg"},
 {**L, "box_w": 550, "cap_max_h": 860, "cap": D + "cand/story_c.png", "src": "스윙스 인스타그램 스토리 · 합성 이미지", "title": "그걸 본 '원조' 스윙스\n타이틀 뺏겼다고 인정함ㅋㅋ", "out": D + "05.jpg"}],
 open(D + "spec.json", "w"), ensure_ascii=False, indent=1)
Image.open(D + "cand/raspo.png").crop((0, 0, 992, 980)).save(D + "cand/raspo_c.png")
json.dump([{"sub": "누리꾼 반응", "items": ["와 자기가 직접 올렸네 ㅋㅋㅋ", "???: 서영교는 돈까스를 뱉어내라!!!!!", "스윙스형 안타깝네....\n돈까스의 아이콘 자리를 빼앗겼어", "원래 돈까스하면 스윙스부터 떠올라야하는데\n이제 서영교부터 떠오르겠네", "이거 힙합이네요"],
 "title": "", "note": "온라인 커뮤니티 반응(2026.12.27~30)", "out": D + "06.jpg"}], open(D + "react.json", "w"), ensure_ascii=False, indent=1)
