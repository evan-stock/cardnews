import json
D = "media/20261223-celebsilent/"
R = [("iuyuri_c.png", "사진: 뉴시스", "2024년 12월, 탄핵 표결을 앞둔 여의도", "아이유는 '국밥', 유리는 '김밥'\n집회 가는 팬들에게 쐈다"),
 ("lsh_c.png", "사진: 뉴시스(2024.12.13)", "먹거리로 끝난 게 아니었다", "이승환은 '탄핵 집회' 공연\n음악인 762명은 시국선언"),
 ("chat.png", "화면: 이채연 팬 소통 플랫폼(2024.12)", "정치 얘기할 위치가 아니라는 말에 이채연은", "“연예인이니까\n'목소리' 내는거지”"),
 ("snu.png", "사진: 연합뉴스(2026.12.23)", "그로부터 2년 뒤, 이번엔 대법원장 탄핵소추", "대학 '12곳'이 들고일어났다\n서울대 규탄 찬성 95.9%"),
 ("article.png", "헤럴드경제(2026.12.22) 기사 화면", "그런데 그때 나섰던 연예계가 잠잠하자", "'선택적 침묵'이라는\n비판이 터져 나왔다"),
 ("iucmt.png", "아이유 인스타그램 댓글 일부(2026.12.23)", "불똥은 2년 전 선결제했던 아이유에게로", "“탄핵때 했던것처럼”\n'국밥' 보내라는 댓글 폭주")]
json.dump([dict(theme="light", box_w=1000, cap_max_h=880, sub_pos="below",
    box_bg=[24, 25, 29] if c in ("chat.png",) else [12, 16, 20] if c == "iucmt.png" else [255, 255, 255],
    kind="single", fit="contain", cap=D + "cand/" + c, src=s, sub=b, title=t, out=f"{D}{i:02d}.jpg", **({"body": "(베리굿 출신 신지원은 22일 대학생들을 공개 응원)"} if c == "article.png" else {})) for i, (c, s, b, t) in enumerate(R, 2)],
    open(D + "spec_light.json", "w"), ensure_ascii=False, indent=1)
json.dump([dict(out=D + "08.jpg", sub="누리꾼 반응", title="", note="온라인 커뮤니티 반응(2026.12.22~23)", items=[
 "애초에아무말안햇으면 뭐라하나 ㅋㅋㅋ\n선택적 정치 선택적 일침",
 "깨어있는 시민인척 깝칠땐 언제고 지금 쥐 죽은듯 있는게 존* 웃기긴해 ㅋㅋㅋ",
 "탄핵때 목소리낸 연예인들 여기에 침묵하면 내로남불소리 들을수밖에 없을듯",
 "선택적 목소리 한결같네"])], open(D + "react.json", "w"), ensure_ascii=False, indent=1)
