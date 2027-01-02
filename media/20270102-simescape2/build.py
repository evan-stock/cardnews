"""시뮬레이션 탈출법 17장판. 저장소 맨 위에서: python media/20270102-simescape2/build.py 2,3,..."""
import sys, subprocess; sys.path.insert(0, "media/20270102-simescape2")
import lib; from lib import *
W = set(sys.argv[1].split(",")); IV = WHO; DR = "논문 내용을 바탕으로 직접 그림"; OLD = "media/20270101-simescape/"
def still(f, text, out, **k): scene(f, 1000, 720, text, **k).save(C + out)
if "2" in W: card(C+"s3.png", "사이언스얼럿 기사 화면(2016.10)", "2016년 '억만장자' 둘이 몰래\n과학자까지 고용했단 보도", "02.jpg")
if "3" in W:
    p = Image.open(C+"paper.png").convert("RGB"); s = Image.new("RGB", (1000, 850), (255,)*3); s.paste(scene(C+"who1.png", 1000, 590, fy=.2), (0, 0))
    q = Image.new("RGB", (1420, 308), (255,)*3); q.paste(p.crop((0, 20, 1420, 262)), (0, 0)); q.paste(p.crop((0, 718, 1420, 784)), (0, 242)); s.paste(q.resize((920, 200), Image.LANCZOS), (40, 624))
    s.save(C+"s2.png"); card(C+"s2.png", IV+" / LessWrong 논문 소개 화면", "괴담으로 끝나나 했는데 7년 뒤\n교수가 '탈출법 논문'을 냄", "03.jpg")
if "4" in W:
    V = "media/20270101-simescape-c/video/y1.mp4"; seg = [(25.85, 29.75), (54.25, 62.65), (72.45, 82.85)]
    fc = "".join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[a{i}];" for i, (a, b) in enumerate(seg)) + "[v0][a0][v1][a1][v2][a2]concat=n=3:v=1:a=1[v][a]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", V, "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-c:a", "aac", "-b:a", "192k", D+"video/iv.mp4"], check=True)
    video(D+"video/iv.mp4", 0, 22.6, "crop=1946:1440:120:0", 740, IV, "논문 쓴 교수 본인은 거의 확신\n진짜일 확률 '10억분의 1'이라고",
        [(0, 1.3, "여기가 시뮬레이션이라고요?"), (1.45, 3.9, "'거의 확신'합니다"), (3.95, 8.7, "감당할 만한 값이 되면\n저는 시뮬레이션을 돌릴 겁니다"), (8.7, 12.2, "지금 이 순간을 '수십억 개'로요"),
         (12.4, 16.2, "이 인터뷰를 '10억 번' 돌릴 거예요"), (16.2, 17.6, "왜요?"), (17.7, 20.2, "그럼 통계상 당신은\n지금 '그 안'에 있는 거니까요"), (20.2, 22.6, "진짜에 있을 확률은\n'10억분의 1'이죠")], "04", size=50, t0=2.5)
if "5" in W: card(C+"g5.png", DR, "그래서 떠올린 발상이 이거\nAI가 나오면 '우리도' 나간다", "05.jpg")
if "6" in W: card(C+"g6s.png", DR, "그렇게 정리한 탈출 단계\n'의심'하다가 '이주'까지 함", "06.jpg")
if "7" in W:
    video(OLD+"video/y1.mp4", 2.9, 26.3, "crop=1360:1006:560:68", 740, "유튜브 'SethBling'(2016.03)", "'버그 찾기' 예시는 슈퍼마리오\n조작만으로 게임을 갈아 끼움",
        [(.1, 5.9, "빈 메모리에 코드 '331바이트'를\n하나씩 써 넣었습니다"), (6.4, 11, "자리 옮기고 점프, 옮기고 점프\n이걸 '331번' 했어요"), (11.4, 16.3, "이 코드가 바로\n'플래피 버드'였습니다"),
         (16.7, 20.2, "그리고 '마지막 점프'로\n마지막 한 칸까지 써 넣자"), (20.4, 22.4, "슈퍼마리오가 멈추고"), (22.4, 26.3, "심어 둔 '플래피 버드'가\n실행됐습니다")], "07", lambda a: None if a == 22.4 else 350, 50)
if "8" in W: card(C+"g8.png", DR, "현실에서 노릴 버그는 '양자역학'\n이걸 사람 크기로 키우면 탈출구", "08.jpg")
if "9" in W: still(C+"server.jpg", "1억 명이 가만히 있다가\n'한꺼번에' 움직여 과부하 걸기", "s9.png"); card(C+"s9.png", "사진: BalticServers.com", "버그를 못 찾으면 힘으로\n세상 돌리는 '서버 터뜨리기'", "09.jpg")
if "10" in W: card(C+"g10.png", DR, "아니면 그냥 '꺼내 달라' 하기\n밖에서 도와주는 게 제일 쉽다고", "10.jpg")
if "11" in W: still(C+"who2.png", "안 꺼내 주면 우리도 똑같이\n'지옥 시뮬' 돌린다고 하기", "s11.png", fy=.15); card(C+"s11.png", IV, "부탁해도 안 꺼내 주면\n그땐 만든 쪽을 '협박'하기", "11.jpg")
if "12" in W: card(C+"g12.png", DR, "근데 이미 해 본 방법들은\n싹 다 '효과 없음'ㅋㅋ", "12.jpg")
if "13" in W: card(C+"g6.png", DR, "그래서 AI한테 맡기는 '커닝'\n먼저 탈출하면 그대로 베끼기", "13.jpg")
if "15" in W: card(C+"g15.png", DR, "문제는 탈출 준비만 해도\n세상이 '꺼질' 수도 있다는 것", "15.jpg")
if "14" in W:  # 원본은 말소리 없이 음악만 있어 무음으로 둔다
    V = "media/20270102-simescape2-g/video/y1.mp4"; seg = [(10.2, 11.2), (33.6, 35.7), (36, 39.4), (40.75, 42.15)]
    fc = "".join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];" for i, (a, b) in enumerate(seg)) + "".join(f"[v{i}]" for i in range(len(seg))) + f"concat=n={len(seg)}:v=1[v]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", V, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-filter_complex", fc, "-map", "[v]", "-map", "1:a", "-shortest", "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-c:a", "aac", D+"video/fish.mp4"], check=True)
    video(D+"video/fish.mp4", 0, 7.8, "crop=1460:1080:200:0", 740, "영상: 로이터(2022.01)", "탈출해도 '몸'부터 바꿔야 함\n금붕어가 '차' 타고 땅 다니듯",
        [(0, 3.1, "어항에 바퀴를 달고"), (3.1, 7.8, "'금붕어'가 가는 쪽으로\n차도 따라 움직이는 실험")], "14", size=50, t0=5)
