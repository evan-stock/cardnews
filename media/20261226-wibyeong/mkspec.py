import json
from PIL import Image
D="media/20261226-wibyeong/"
Image.open(D+"cand/r_flag.jpg").convert("RGB").crop((250,0,1350,593)).save(D+"cand/flag.jpg",quality=95)
TV="영상: TV조선 뉴스9(2026.12.25)"
S=[("02","night",TV,"내년부터 육군 학교기관 2곳 위병소에서","현역 병사 옆에\n'민간 경비원'도 같이 선다"),
("03","troops",TV,"이유는 간단하다. 군대 갈 사람이 줄어서","병사는 '훈련'에 집중하고\n문 지키는 일은 '외주'로"),
("04","gun",TV,"그럼 총은? 시범사업 동안에는","총은 '현역만' 든다\n민간 경비원에겐 '안 준다'"),
("05","flag","영상: TJB / 뉴시스(2026.03.13) 보도","그런데 지난겨울엔 일부 부대 현역들까지","총 대신 '삼단봉' 들었다가\n논란 커지자 '철회'했다"),
("06","gate",TV,"그럼 누가 뚫고 들어오면? 육군이 내놓은 보완책은","감시장비 돌리고\n상황 터지면 '군이 출동'"),
("07","g80",TV,"육군은 시범사업에서 나온 문제를 보완해","2곳으로 시작해 2032년엔\n'80개 부대'까지 늘릴 계획")]
json.dump([{"theme":"light","box_w":1000,"cap_max_h":880,"sub_pos":"below","box_bg":[255,255,255],"kind":"single","fit":"contain","cap":f"{D}cand/{c}.jpg","src":s,"sub":b,"title":t,"out":f"{D}{n}.jpg"} for n,c,s,b,t in S],open(D+"spec_light.json","w"),ensure_ascii=False,indent=1)
json.dump([{"out":D+"08.jpg","sub":"누리꾼 반응","title":"","note":"온라인 커뮤니티 반응(2026.12.26)","items":["이지랄인데도 여성징병은 말도 못꺼냄 ㅋㅋ","이런거보면 누가 해먹을까 생각됨 ㅋㅋㅋ 5,500 미만 수의계약","부대 경계를 외주 주는 생각은 어떻게 나온 걸까?","서로마제국이 군인수가 부족해서 용병외인들에게 경비를 맡겼다지?"]}],open(D+"react.json","w"),ensure_ascii=False,indent=1)
