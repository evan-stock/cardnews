"""올라간 뒤 장 문구만 글쓴이 말투로 바꾼 시안. 저장소 맨 위에서 실행."""
import json, subprocess, sys, shutil, glob
from PIL import Image
D = "media/20261230-nhis/"
N = {3: ("월급 적은 5·6급 직원 수를 4급 칸에 넣어 한도 부풀리기", "5·6급을 '4급'으로 계산?\n이게 어떻게 가능하냐"),
     6: ("2024년 8월, 노조 관리하라는 기재부 요구에 공단이 한 답", "노조 '입막음' 해놨다니\n이게 말이 되나??"),
     7: ("2024년 12월 지급, 규정보다 72억 많은 돈", "위반 확정 보름 뒤에\n성과급 '510억'을 줬다고??"),
     9: ("2035년까지 최대 7,717억이 더 나갈 수 있다는 감사원 추산", "이걸 '12년' 나눠 깎는다고?\n그 돈은 결국 누가 내냐")}
rows = json.load(open(D + "spec_light.json")); out = []
for r in rows:
    k = int(r["out"][-6:-4])
    if k in N: r["sub"], r["title"] = N[k]; r["out"] = f"{D}v3/{k:02d}.jpg"; out.append(r)
json.dump(out, open(D + "v3/spec_light.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/video_cap_card.py", D + "v3/spec_light.json"], check=True)
for k in range(1, 11):
    if k not in N: shutil.copy(f"{D}{k:02d}.jpg", D + "v3/")
fs = [Image.open(f"{D}v3/{k:02d}.jpg").convert("RGB").resize((540, 675)) for k in range(1, 11)]
z = Image.new("RGB", (2700, 1350))
for i, f in enumerate(fs): z.paste(f, (i % 5 * 540, i // 5 * 675))
z.save(D + "v3/all.jpg", quality=90)
