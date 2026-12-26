import json
D = "media/20261226-chuucomment/"
W, K, G = [255, 255, 255], [23, 23, 23], [37, 40, 47]
S = [  # (자료, 상자 바탕, 출처, 굵은 두 줄). 사실 전달형 + 배경 맥락. 참고 instagram.com/p/DhaTQLqD9RH (2026-12-26)
 ("c_attack.png", W, "가수 츄 인스타그램 댓글 일부(2026.12.26)", "산타 머리띠 사진 한 장에\n'정치 댓글' 줄줄이"),
 ("weather_full.png", K, "JTBC News 유튜브(2026.12.24)", "츄는 성탄절 이브 JTBC에서\n'일일 기상캐스터'를 맡음"),
 ("c_post.png", G, "츄 인스타그램(2026.12.25)", "다음 날 '뉴스룸' 사진 올림\n정치 얘기는 없었음"),
 ("c_candle.png", K, "츄 SNS 스토리(2024.12) / 스포츠경향 보도", "그런데 2년 전 탄핵 때 올린\n'촛불 이모지'가 재소환됨"),
 ("c_march.png", K, "사진: 더팩트(2026.12.23) / 대법원장 탄핵 규탄 행진", "'대법원장 탄핵' 규탄 행진엔\n왜 말이 없냐는 이유"),
 ("c_iu.png", K, "츄 공식 인스타그램(2026.12.23)", "아이유도 입장 요구받다가\n먼저 '댓글창' 닫은 상황"),
 ("c_fans.png", W, "츄 인스타그램 댓글 일부(2026.12.26)", "여기에 외국인들까지 가세해\n'손가락 이모지'로 맞대응"),
 ("c_limit.png", G, "츄 인스타그램(2026.12.26)", "하트 7만 개 받은 츄 사진도\n하루 만에 '댓글 제한'"),
]
out = []
for i, (c, bg, src, t) in enumerate(S, 2):
    d = {"theme": "light", "box_w": 1000, "cap_max_h": 880, "sub_pos": "below", "box_bg": bg, "kind": "single", "fit": "contain",
         "cap": D + "cand/" + c, "src": src, "title": t, "out": f"{D}{i:02d}.jpg"}
    out.append(d)
json.dump(out, open(D + "spec_light.json", "w"), ensure_ascii=False, indent=1)
json.dump([{"out": D + "10.jpg", "sub": "누리꾼 반응", "title": "", "note": "온라인 커뮤니티 반응(2026.12.26)", "items": [
 "아 저래서 댓글 막아뒀구나",
 "근데 그런 정치적 제스쳐 한번 올리면 다음부터는 부작위도 작위로 해석된다니까",
 "외국인들은 왜 저래 ㅋㅋㅋㅋㅋ",
 "진짜 좌던 우던 역겨움 지들편 안들면 사상검증 하고 돌팔매질 하는 거",
 "츄한테 왜 그래ㅠㅠ 츄 나한테 기대렴"]}], open(D + "react.json", "w"), ensure_ascii=False, indent=1)
