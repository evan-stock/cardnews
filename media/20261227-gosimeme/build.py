"""고딩 시위 밈 모음: 표지(제미나이 AI 이미지) + 6번 흰 배경 가벼운 소재 틀. 저장소 맨 위에서 실행."""
import json, subprocess, sys
from PIL import Image, ImageDraw
M = "media/20261227-gosimeme/"; C = M + "cand/"
subprocess.run([sys.executable, "scripts/cover_lay_one.py", C + "cover_bg3.png", M + "01.jpg", "대학생도 '감당' 못 하는", "'고딩 시위' 드립 모음", "“시위를 좀 대국적으로 하십시오”", "868"], check=True)
E, EP = "에브리타임 댓글", "에브리타임 게시글"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "2.6", "-i", C + "don.mp4", "-frames:v", "1", C + "don.png"], check=True)
# 자막은 최소로(사용자 요청): 짤만으로 읽히는 장은 비우고, 맥락이 필요한 06만 한 줄
O = "온라인 커뮤니티 게시글"
# 예아를 맨 앞, MBC 두 장은 뒤로(사용자 요청). 06은 영상 자리
rows = [("02", "yea_w", 1000, EP, ""), ("03", "chokbeop_w", 1000, E, ""), ("04", "yumo", 1000, O, ""), ("05", "jingyeok", 1000, O + " / 뉴스1", ""),
("06", "don", 1000, "온라인 커뮤니티 확산 영상", "'서영교 돈까스' 소환ㅋㅋ"),
("07", "damim_w", 1000, EP, ""), ("08", "mbc_why", 1000, O + " / MBC 보도 화면", ""), ("09", "mbc_state", 1000, O + " / MBC 보도 화면", "")]
json.dump([dict(theme="light", kind="single", fit="contain", box_w=w, cap_max_h=1010, box_bg=[255, 255, 255], cap=C + n + ".png", src=s, sub="", title=t, out=M + k + ".jpg") for k, n, w, s, t in rows], open(M + "spec_light.json", "w"), ensure_ascii=False, indent=1)
json.dump([dict(sub="누리꾼 반응", items=["MBC추산 12명", "선배님 시위를 좀 대국적으로 하십시오!!", "성인에게서는 볼 수 없는 광기다", "지금 10대는 우리도 감당못함 ㅋㅋㅋㅋ"], title="", note="온라인 커뮤니티 반응(2026.12.27)", out=M + "10.jpg")], open(M + "react.json", "w"), ensure_ascii=False, indent=1)
for a in (["scripts/video_cap_card.py", M + "spec_light.json"], ["scripts/react_light.py", M + "react.json"]): subprocess.run([sys.executable] + a, check=True)
# 06 영상: 카드 상자 자리에 영상 얹기 (gosiwi build.py와 같은 방식)
im = Image.open(C + "don.png"); bh = round(im.height * 1000 / im.width); lg = round(64 * 73 / 54); gh = round(64 * 52 / 54)
y = 364  # 소제목이 없을 때 06.jpg 사진 상자 위끝(재서 맞춤)
m = Image.new("L", (1000, bh // 2 * 2), 0); ImageDraw.Draw(m).rounded_rectangle((2, 2, 997, bh - 3), 16, fill=255); m.save(C + "mask.png")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-i", M + "06.jpg", "-i", C + "don.mp4", "-loop", "1", "-framerate", "30", "-i", C + "mask.png", "-filter_complex",
 f"[1:v]scale=1000:{bh//2*2}[v];[2:v]format=gray[m];[v][m]alphamerge[a];[0:v][a]overlay=40:{y}:shortest=1,format=yuv420p[o]", "-map", "[o]", "-map", "1:a", "-c:v", "libx264", "-crf", "18", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-t", "4.8", "-shortest", M + "06.mp4"], check=True)
