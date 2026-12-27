import json
P="media/20261227-bigsleep/"
def s(n,src,title,**k): return {"theme":"light","kind":"single","fit":"contain","box_w":1000,"cap_max_h":900,"box_bg":[255,255,255],"cap":f"{P}cand/s{n}.png","src":src,"sub":"","title":title,"out":f"{P}0{n}.jpg",**k}
json.dump([
 s(2,"자료사진: 위키미디어 공용","어차피 다음 AI가 다 하니까\n'잠이나 자라'는 대수면 이론"),
 s(3,"사진: 게이머스카이 / 펑지 웨이보 글(2026.12.12) 번역·요약","불 지핀 건 '검은신화 오공' 대표\nAI 써 보더니 '낭비' 권장ㅋㅋ"),
 s(4,"보리스 처니 게시물(2026.12.17) 한국어 자동 번역 화면","'클로드 코드' 만든 사람네 팀도\n이미 '미루는 중'ㄷㄷ",box_w=940),
 s(5,"자료: Liu·Zheng 논문(arXiv, 2026.12.23) 재구성","급기야 '논문'까지 나왔는데\n'자다 온 팀'이 4개월 빠름"),
 s(6,"자료: Liu·Zheng 논문(arXiv, 2026.12.23) 재구성","근데 너무 푹 자면\n그냥 '꼴찌'라고 함ㅋㅋ"),
],open(P+"spec_light.json","w"),ensure_ascii=False,indent=1)
json.dump([{"sub":"누리꾼 반응","items":["그래서 요즘 노는중","백날 공부해봐야 그냥 업데이트 시킨 llm이 알아서 다 함 ㅋㅋㅋ","대수면 이론에 따라 일을 퇴사하고 잠자러가야겠다","인간은 잠이나 자도록","근데 내 취업은 ai가 해결해주지 않는걸.."],"title":"","note":"온라인 커뮤니티 반응(2026.12.27)","out":P+"07.jpg"}],open(P+"react.json","w"),ensure_ascii=False,indent=1)
