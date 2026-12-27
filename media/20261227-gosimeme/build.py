"""고딩 시위 밈 모음: 표지(제미나이 AI 이미지) + 6번 흰 배경 가벼운 소재 틀. 저장소 맨 위에서 실행."""
import json, subprocess, sys
from PIL import Image, ImageDraw
M = "media/20261227-gosimeme/"; C = M + "cand/"
subprocess.run([sys.executable, "scripts/cover_lay_one.py", C + "cover_bg.png", M + "01.jpg", "대학생도 '감당' 못 하는", "'고딩 시위' 밈 모음", "“시위를 좀 대국적으로 하십시오”", "868"], check=True)
E, EP = "에브리타임 댓글", "에브리타임 게시글"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "2.6", "-i", C + "don.mp4", "-frames:v", "1", C + "don.png"], check=True)
rows = [("02", "diff", 800, EP, "대학생은 '자중' 모드\n고딩은 '더쳐맞자' 모드ㅋㅋ"),
("03", "yea", 940, EP, "극우 소리 들은 10대\n대답은 짧고 굵게 '예아!'"),
("04", "damim", 940, EP, "시위 나갔는데 하필\n'담임쌤' 카톡 도착ㄷㄷ"),
("05", "gako", 900, EP, "나갈 거면 '게임' 끊길\n각오까지 하라는 서울대생"),
("06", "don", 1000, "온라인 커뮤니티 확산 영상", "여의도 한복판에서\n갑자기 '돈까스'가 왜 나와ㅋㅋ"),
("07", "daeguk", 940, E, "'대국적으로' 하라고\n훈수 듣는 대학생들"),
("08", "gamdang", 940, E, "경북대생마저\n'감당 불가' 선언"),
("09", "p6", 900, "펜앤마이크 라이브 화면", "1호선 스타 '의왕깡패 할배'\n현장서 고딩들이랑 팬미팅")]
json.dump([dict(theme="light", kind="single", fit="contain", box_w=w, cap_max_h=900, box_bg=[255, 255, 255], cap=C + n + ".png", src=s, sub="", title=t, out=M + k + ".jpg") for k, n, w, s, t in rows], open(M + "spec_light.json", "w"), ensure_ascii=False, indent=1)
json.dump([dict(sub="누리꾼 반응", items=["MBC추산 12명", "???? : 히히 재밌다\n이걸 여태 왜 안했대", "성인에게서는 볼 수 없는 광기다", "다들 표정에 지친 기색이 1도 없음 ㅋㅋㅋㅋㅋ\n재밌어 죽겠다는 표정임 ㅋㅋㅋㅋㅋ"], title="", note="온라인 커뮤니티 반응(2026.12.27)", out=M + "10.jpg")], open(M + "react.json", "w"), ensure_ascii=False, indent=1)
for a in (["scripts/video_cap_card.py", M + "spec_light.json"], ["scripts/react_light.py", M + "react.json"]): subprocess.run([sys.executable] + a, check=True)
# 06 영상: 카드 상자 자리에 영상 얹기 (gosiwi build.py와 같은 방식)
im = Image.open(C + "don.png"); bh = round(im.height * 1000 / im.width); lg = round(64 * 73 / 54); gh = round(64 * 52 / 54)
y = 320  # 소제목이 없을 때 06.jpg 사진 상자 위끝(재서 맞춤)
m = Image.new("L", (1000, bh // 2 * 2), 0); ImageDraw.Draw(m).rounded_rectangle((2, 2, 997, bh - 3), 16, fill=255); m.save(C + "mask.png")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-i", M + "06.jpg", "-i", C + "don.mp4", "-loop", "1", "-framerate", "30", "-i", C + "mask.png", "-filter_complex",
 f"[1:v]scale=1000:{bh//2*2}[v];[2:v]format=gray[m];[v][m]alphamerge[a];[0:v][a]overlay=40:{y}:shortest=1,format=yuv420p[o]", "-map", "[o]", "-map", "1:a", "-c:v", "libx264", "-crf", "18", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-shortest", M + "06.mp4"], check=True)
