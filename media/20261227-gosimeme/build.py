"""고딩 시위 밈 모음: 표지(제미나이 AI 이미지) + 6번 흰 배경 가벼운 소재 틀. 저장소 맨 위에서 실행."""
import json, subprocess, sys
M = "media/20261227-gosimeme/"; C = M + "cand/"
subprocess.run([sys.executable, "scripts/cover_lay_one.py", C + "cover_bg.png", M + "01.jpg", "대학생도 '감당' 못 하는", "'고딩 시위' 밈 모음", "“시위를 좀 대국적으로 하십시오”", "868"], check=True)
E, N = "에브리타임 댓글", "온라인 커뮤니티 게시글"
rows = [("02", "p2", 1000, "온라인 커뮤니티 확산 사진", "영하에 시위 나온 고딩들\n표정은 '수학여행'ㅋㅋ"),
("03", "daeguk", 940, E, "'대국적으로' 하라고\n훈수 듣는 대학생들ㅋㅋ"),
("04", "gamdang", 940, E, "경북대생마저\n'감당 불가' 선언"),
("05", "malgeun", 940, E, "맑은 눈에\n'광기'가 돈다고 함ㄷㄷ"),
("06", "p6", 900, "펜앤마이크 라이브 화면", "1호선 스타 '의왕깡패 할배'\n현장서 고딩들이랑 팬미팅"),
("07", "wave_c", 1000, "온라인 커뮤니티 확산 사진", "시위하다 말고\n갑자기 '파도타기' 가즈아~"),
("08", "p8", 940, N, "보기만 해도\n'도가니' 시린 아저씨들"),
("09", "p9", 940, N, "28일 총회인 '경북대'\n부담 백배 됨ㅋㅋㅋ")]
json.dump([dict(theme="light", kind="single", fit="contain", box_w=w, cap_max_h=900, box_bg=[255, 255, 255], cap=C + n + ".png", src=s, sub="", title=t, out=M + k + ".jpg") for k, n, w, s, t in rows], open(M + "spec_light.json", "w"), ensure_ascii=False, indent=1)
json.dump([dict(sub="누리꾼 반응", items=["MBC추산 12명", "???? : 히히 재밌다\n이걸 여태 왜 안했대", "도파민 터져버렸다고 ㅋㅋㅋㅋ", "다들 표정에 지친 기색이 1도 없음 ㅋㅋㅋㅋㅋ\n재밌어 죽겠다는 표정임 ㅋㅋㅋㅋㅋ"], title="", note="온라인 커뮤니티 반응(2026.12.27)", out=M + "10.jpg")], open(M + "react.json", "w"), ensure_ascii=False, indent=1)
for a in (["scripts/video_cap_card.py", M + "spec_light.json"], ["scripts/react_light.py", M + "react.json"]): subprocess.run([sys.executable] + a, check=True)
