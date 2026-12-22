import json
D = "media/20261223-ewhapill/"
R = [("g_survey.png", 1000, "출처: 서울신문·현대리서치연구소(2021.7)", "5년 전 20대가 꼽은 가장 심각한 갈등", "빈부격차도 이념도 아닌\n'남녀 갈등'이 1위"),
 ("stairs.png", 1000, "사진: 이데일리(2026.12.22)", "그런데 입장을 미루던 이대에서도", "자정까지 '1,490명' 모여\n학생총회가 열렸다"),
 ("pass.png", 1000, "화면: 이화여대 방송국 EUBS", "31명이 모자라 멈췄다 다시 모인 끝에", "새벽 4시 반 '가결'\n찬성 1,312명·반대 111명"),
 ("pill.png", 960, "출처: 온라인 커뮤니티(2026.12.23)", "그런데 그날 밤 조회 19만 회를 넘긴 글", "이대 총회 보고\n'빨간약' 먹었다는 사람"),
 ("g_eta7.png", 900, "출처: 에브리타임(2026.12.22) 재구성", "대학생들 사이에서도 하루 전부터", "“이 기회에 '사라졌음' 하는가”\n공감 371개"),
 ("eta9a.png", 1000, "출처: 에브리타임(2026.12.22)", "그러자 5년 전 그 그래프를 들고", "'남녀갈등' 종영 인사까지\n올라온 상황 ㅋㅋ")]
out = [dict(theme="light", box_w=w, cap_max_h=880, sub_pos="below", box_bg=[17, 17, 17] if "eta" in c or "yeocho" in c else [255, 255, 255], kind="single", fit="contain",
            cap=D + "cand/" + c, src=s, sub=b, title=t, out=f"{D}{i:02d}.jpg") for i, (c, w, s, b, t) in enumerate(R, 2)]
json.dump(out, open(D + "spec_light.json", "w"), ensure_ascii=False, indent=1)
json.dump([dict(out=D + "08.jpg", sub="누리꾼 반응", title="", note="온라인 커뮤니티 반응(2026.12.22~23)", items=[
 "남녀싸우지않는 시대를 원한다!", "사회에서도 경상도, 전라도 구분없이 잘 지내고 있음", "이제라도 여기 있는 젊은 사람들은 갈라치기에 속지 말기를",
 "일시적으로라도 합쳐져서 다행이네", "이거되면 진짜 돌아갈수 없었던걸 돌이키는거임"])], open(D + "react.json", "w"), ensure_ascii=False, indent=1)
