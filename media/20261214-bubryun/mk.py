"""법륜스님 세상보기 쇼츠(11.19) → 4번 양식(stack). 세로 영상이라 영상 속 자막 위(얼굴~가슴)만 16:10으로 잘라 쓴다."""
import json, subprocess, sys
O = "media/20261214-bubryun/"; V = O + "video/y1.mp4"
WIDE = [0, 350, 720, 800]; MID = [90, 372, 630, 710]; ART = [0, 300, 720, 750]
S = "영상: 법륜스님과 함께하는 행복TV(11.19)"
def fr(t, crop, sub):
    if crop == "ART": return dict(img=O + "cand/art_pad.png", sub=sub)
    return dict(video=V, t=t, crop=crop, sub=sub)
def st(n, a, b): return {"kind": "stack", "out": O + f"{n:02d}.jpg", "src": S, "frames": [fr(*a), fr(*b)], "logo_dark": True}
spec = [
 st(2, (0.5, WIDE, "젊은이들이 이런 것은\n소위 말하는 '운동권 출신'"), (7.5, MID, "50대, 60대들의\n'언행불일치'라 할까")),
 st(3, (11.0, WIDE, "민주화를 얘기하면서\n실제로는 '비민주적으로' 산다든지"), (17.0, MID, "성평등을 얘기하면서\n집에서 부부지간에 생기는 문제라든지")),
 st(4, (29.0, WIDE, "이런 이유로 소위 말하는\n'민주화가 갖는 도덕성'은"), (33.0, MID, "젊은 세대한테는 없어지고\n오히려 '조롱거리'가 됐어요")),
 st(5, (58.0, WIDE, "80년대 학생운동 한창 할 때는\n'경찰서장 딸'도 데모하고"), (64.0, MID, "'군인 딸'도 데모하는\n일이 있었어요")),
 st(6, (77.0, WIDE, "지금 사회의 기득권 중 일부 초기득권은\n보수적인 사람이 가지고 있을지 몰라도"), (85.0, MID, "일반 사회의 '평균적 기득권'은\n진보 세력이 가지고 있다고 볼 수 있어요")),
 st(7, (91.0, WIDE, "정년 연장을 한다든지 하는\n여러 정책이"), (97.0, MID, "'기성세대를 위한' 정책을\n한다고 볼 수 있죠")),
 st(8, (100.5, WIDE, "그리고 학교에서는 이런 혐오가\n하나의 '놀이 풍토'가 됐어요"), (111.5, MID, "교육계에서도 아직 대응을 제대로 못 하고\n'탄압하는 식'으로 하고 있어요")),
 st(9, (117.0, "ART", "지난번 야구장에서\n학생들이 그랬던 것에 대해"), (121.0, MID, "처벌하는 식으로 대응하기 때문에\n'반발이 더한' 거예요")),
 st(10, (127.0, WIDE, "이 사람들이 보수냐고 하면\n'그렇지는 않습니다'"), (133.0, MID, "첫째는 '경제적 반감'이 제일 크고\n두 번째는 '문화적 반감'이에요")),
 {"kind": "single", "out": O + "11.jpg", "cap": O + "cand/ytcomment.png", "fit": "contain", "box_bg": [255, 255, 255],
  "src": "출처: 영상 댓글(에펨코리아 게시글 캡처, 아이디 가림)", "title": "그런데 이 영상에 달린 댓글\n'맞아봐야 아픈 줄 알지'"},
]
json.dump(spec, open(O + "spec.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/video_cap_card.py", O + "spec.json"], check=True)
