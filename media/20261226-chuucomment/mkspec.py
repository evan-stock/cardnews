import json
D = "media/20261226-chuucomment/"
W, K, G = [255, 255, 255], [23, 23, 23], [37, 40, 47]
S = [
 ("c_attack.png", W, "가수 츄 인스타그램 댓글 일부(2026.12.26)", "산타 머리띠 쓴 사진 한 장에 달린 댓글들", "“좌파” 두 글자에\n하트가 '455개' 붙었다", ""),
 ("weather_full.png", K, "JTBC News 유튜브(2026.12.24)", "츄가 그날 JTBC에 간 이유는 따로 있었다", "성탄절 이브 아침 날씨 전한\n'일일 기상캐스터'", ""),
 ("c_post.png", G, "츄 인스타그램(2026.12.25)", "그리고 다음 날 밤, 앵커석 기념사진을 올렸다", "글은 “Jtbc 뉴스룸” 한 줄\n'정치 얘기'는 없었다", ""),
 ("c_candle.png", K, "츄 SNS 스토리(2024.12) / 스포츠경향 보도", "그러자 온라인에선 2년 전 이 게시물이 다시 돌았다", "윤 전 대통령 탄핵 때 올린\n'촛불 이모지' 하나", ""),
 ("c_iu.png", K, "츄 공식 인스타그램(2026.12.23)", "조짐은 이틀 전부터, 대법원장 탄핵에 입장을 내라는 요구 속에", "아이유와 찍은 성탄 영상도\n'정치 댓글'로 시끄러웠다", ""),
 ("c_fans.png", W, "츄 인스타그램 댓글 일부(2026.12.26)", "댓글창엔 해외 팬으로 보이는 계정들까지 몰려왔다", "“그만 괴롭혀라”에\n'손가락 이모지' 맞불까지", ""),
 ("c_limit.png", G, "츄 인스타그램(2026.12.26)", "사진을 올린 지 하루도 안 돼 뜬 문구", "하트 7만 개 받은 사진\n'댓글창'은 결국 닫혔다", ""),
]
out = []
for i, (c, bg, src, sub, t, b) in enumerate(S, 2):
    d = {"theme": "light", "box_w": 1000, "cap_max_h": 880, "sub_pos": "below", "box_bg": bg, "kind": "single", "fit": "contain",
         "cap": D + "cand/" + c, "src": src, "sub": sub, "title": t, "out": f"{D}{i:02d}.jpg"}
    if b: d["body"] = b
    out.append(d)
json.dump(out, open(D + "spec_light.json", "w"), ensure_ascii=False, indent=1)
json.dump([{"out": D + "09.jpg", "sub": "누리꾼 반응", "title": "", "note": "온라인 커뮤니티 반응(2026.12.26)", "items": [
 "미쳤네 사람들 제정신 아니구만 선은 좀 지켜야지",
 "진짜 좌던 우던 역겨움 지들편 안들면 사상검증 하고 돌팔매질 하는 거",
 "도대체 아이유 츄 공격하면 중도가 넘어올거라고 생각하나?",
 "아 저래서 댓글 막아뒀구나"]}], open(D + "react.json", "w"), ensure_ascii=False, indent=1)
