"""화장실에서 밥 먹는 부모들(6번 흰 배경). 스레드 글 캡처(엑스 민토 글에 묶여 퍼진 8장)를 잘라 흰 여백으로 맞춘다."""
import json, sys, shutil; sys.path.insert(0, ".")
from PIL import Image
D = "media/20261203-toiletmeal/"
C = {  # 파일: (crop 박스)  — 프로필 사진·스크롤바·답글 선은 잘라냄
 1: (20, 55, 1148, 1020), 2: (140, 22, 1185, 610), 3: (112, 12, 975, 1080),
 4: (112, 10, 960, 1070), 5: (112, 0, 962, 1212), 6: (115, 5, 995, 1196),
 7: (110, 5, 942, 1150), 8: (112, 12, 962, 1110)}
MAXR = 940 / 860
for i, b in C.items():
    im = Image.open(D + f"cand/m{i}.png").convert("RGB").crop(b)
    w, h = im.size
    W = max(w, round(h / MAXR)); W += 40
    c = Image.new("RGB", (W, h + 30), (255, 255, 255)); c.paste(im, ((W - w) // 2, 15))
    c.save(D + f"cand/c{i}.jpg", quality=94); print(i, c.size)
# 표지 사진: 1번 글 사진 부분
im = Image.open(D + "cand/m1.png").convert("RGB").crop((70, 228, 1100, 1000)); im.save(D + "cand/photo_cover.jpg", quality=95)
T = {
 1: "아기 깨면 안 되니까\n호텔 '화장실 바닥'에 한 상 차렸다",
 2: "이 글 밑에 부모들이\n'우리도 그랬다'며 사진을 올렸다",
 3: "피자 한 판도\n화장실에서 '소리 없이' 먹었다",
 4: "변기를 등 뒤에 두고\n수건 깔고 '브이'까지 했다",
 5: "아기 첫 돌 제주 여행\n회 한 접시는 '욕조' 위에 놓였다",
 6: "컵라면 먹으며\n유리창 너머 '자는 아들'을 봤다",
 7: "일본 가성비 숙소에선\n'센서등' 하나 켜고 먹었다",
 8: "반대로 한 집도 있었다\n'아기를' 화장실에 재웠다",
}
spec = [{"kind": "single", "out": D + f"{i+1:02d}.jpg", "cap": D + f"cand/c{i}.jpg", "fit": "contain",
         "box_bg": [255, 255, 255], "cap_max_h": 940, "src": "스레드 화면", "title": t, "theme": "light"} for i, t in T.items()]
json.dump(spec, open(D + "spec_light.json", "w"), ensure_ascii=False, indent=1)
