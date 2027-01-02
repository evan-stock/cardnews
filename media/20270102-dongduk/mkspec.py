import json
D = "media/20270102-dongduk/"
R = [("c_notice.png", "출처: 동덕여자대학교 공지(2026.11.30)", "학교 홈페이지 공지에 적힌 한 줄", "2029학년도부터\n'남녀공학 전환 확정'"),
 ("g_pharm.png", "온라인 커뮤니티 반응(2027.1) 재구성", "이 소식에 좋아요 150개가 몰린 댓글", "학교보다 궁금한 건\n인서울 '약대 TO'"),
 ("c_press.png", "사진: 머니투데이(2026.11.27)", "그런데 학교가 이름에서 ‘여자’도 빼려 하자 학생들은", "“학생 의견 배제하는\n교명 변경 '규탄한다'”"),
 ("g_survey.png", "자료: 동덕여대 의견수렴 결과(2026.11.30)", "사흘 뒤 학교가 공개한 설문 결과 보고서엔", "264명 빼고 계산하니\n'찬반이 뒤집힌' 표가 있었다"),
 ("c_quote.png", "출처: 동덕여대 의견수렴 결과(2026.11.30)", "같은 보고서에는 이런 재학생 의견도 실렸다", "‘여자’의 ‘자’는 남자니\n'이름 그대로' 쓰자는 것"),
 ("c_table.png", "출처: 동덕여대 의견수렴 결과(2026.11.30)", "아예 새 이름을 써낸 사람도 61명", "서울동덕대, 한국대에\n'솜솜대'까지 나왔다")]
out = [dict(theme="light", box_w=1000, cap_max_h=880, sub_pos="below", box_bg=[255, 255, 255], kind="single", fit="contain", cap=D + "cand/" + c, src=s, sub=b, title=t, out=f"{D}{i:02d}.jpg") for i, (c, s, b, t) in enumerate(R, 2)]
json.dump(out, open(D + "spec_light.json", "w"), ensure_ascii=False, indent=1)
json.dump([dict(out=D + "08.jpg", sub="누리꾼 반응", title="", note="온라인 커뮤니티 반응(2027.01.02)", items=[
 "팩트 1. 졸업하신 동문들이 돈이라도 좀 대줬으면 학교가 공학으로 안바뀌었음…",
 "와 근데 동덕여대 그 학생들이랑 같이 학교 다니고 싶은 남자가 있나?…",
 "걍 아무도 지원 안하다가 2029학년도 남자만 지원해서 동덕남대되시길",
 "드디어 정상화~"])], open(D + "react.json", "w"), ensure_ascii=False, indent=1)
