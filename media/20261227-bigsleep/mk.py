import json
P="media/20261227-bigsleep/"
def s(n,src,title,o=None,**k): return {"theme":"light","kind":"single","fit":"contain","box_w":1000,"cap_max_h":900,"box_bg":[255,255,255],"cap":f"{P}cand/s{n}.png","src":src,"sub":"","title":title,"out":f"{P}0{o or n+2}.jpg",**k}
json.dump([
 s('_intro',"그림: 신지위안 / 한국어로 번역","요즘 중국에서 난리 난\nAI '대수면 이론'",o=2,box_w=880),
 s(2,"자료사진: 위키미디어 공용","어차피 '다음 AI'가 다 해줌\n그러니까 '잠이나 자라'는 이론",o=3),
 s('_ex',"온라인 커뮤니티 경험담(2026.12.27) 재구성","사람이 끙끙대는 것보다\n'다음 AI' 기다리는 게 빠름ㅋㅋ",o=4),
 s(3,"사진: 게이머스카이 / 펑지 웨이보 글(2026.12.12) 번역·요약","이 이론 불 지핀 건 '검은신화 오공' 대표\nAI 써 보더니 '낭비' 권장ㅋㅋ"),
 s(4,"보리스 처니 게시물(2026.12.17) 한국어 자동 번역 화면","'클로드 코드' 만든 사람네 팀도\n이미 '미루는 중'ㄷㄷ",box_w=940),
 s(5,"자료: Liu·Zheng 논문(arXiv, 2026.12.23) 재구성","진짠지 '논문'으로 따져 보니\n'자다 온 팀'이 4개월 빠름"),
 s(6,"자료: Liu·Zheng 논문(arXiv, 2026.12.23) 재구성","근데 너무 푹 자면\n그냥 '꼴찌'라고 함ㅋㅋ"),
],open(P+"spec_light.json","w"),ensure_ascii=False,indent=1)
json.dump([{"sub":"누리꾼 반응","items":["지금 일안하고 돈최대한 안쓰고 버티라는거지!?","백날 공부해봐야 그냥 업데이트 시킨 llm이 알아서 다 함 ㅋㅋㅋ","대수면 이론에 따라 일을 퇴사하고 잠자러가야겠다","인간은 잠이나 자도록","근데 내 취업은 ai가 해결해주지 않는걸.."],"title":"","note":"온라인 커뮤니티 반응(2026.12.27)","out":P+"09.jpg"}],open(P+"react.json","w"),ensure_ascii=False,indent=1)
