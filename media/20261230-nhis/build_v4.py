"""올라간 뒤 장 문구만 전부 커뮤 말투로 바꾼 시안. 저장소 맨 위에서 실행."""
import json, subprocess, sys, shutil, glob
from PIL import Image
D = "media/20261230-nhis/"
N = {2: ("12월 29일 감사원이 공개한 건보공단 감사 결과", "건보공단 진짜 너무하네\n8년간 '5,192억' 더 받아감"),
     3: ("인건비 한도 계산하는 엑셀에 5·6급 직원 수를 4급으로 넣음", "아니 5·6급을 왜\n'4급' 단가로 계산하냐고"),
     4: ("정부 한도를 넘겨 쓴 인건비, 2016년엔 117억이었는데", "안 걸리니까 매년 더 씀\n2023년엔 '1,320억' ㄷㄷ"),
     5: ("2015년 내부 문서에 이미 '추가 가용재원'이라고 적혀 있음", "얘네 '알고도' 그런 거임\n좋은 기회라고 생각했대ㅋㅋ"),
     6: ("2024년 8월, 외부에 안 알려지게 하라는 기재부 요구에", "노조 '입막음' 해놨다고 함\n기재부까지 이게 맞냐??"),
     7: ("2024년 12월 지급, 규정보다 72억 많은 돈", "위반 확정되고 보름 뒤에\n성과급 '510억' 실화냐"),
     8: ("더 쓴 5,192억 중 건보료 등 보험 재정에서 나간 돈", "여기서만 '4,292억'인데\n이거 다 우리 돈 아님?"),
     9: ("이러면 2035년까지 최대 7,717억이 더 나갈 수 있음(감사원 추산)", "환수도 아니고 '12년' 할부\n정직하게 지킨 데만 바보됨")}
rows = json.load(open(D + "spec_light.json")); out = []
for r in rows:
    k = int(r["out"][-6:-4])
    if k in N: r["sub"], r["title"] = N[k]; r["out"] = f"{D}v4/{k:02d}.jpg"; out.append(r)
json.dump(out, open(D + "v4/spec_light.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/video_cap_card.py", D + "v4/spec_light.json"], check=True)
for k in range(1, 11):
    if k not in N: shutil.copy(f"{D}{k:02d}.jpg", D + "v4/")
fs = [Image.open(f"{D}v4/{k:02d}.jpg").convert("RGB").resize((540, 675)) for k in range(1, 11)]
z = Image.new("RGB", (2700, 1350))
for i, f in enumerate(fs): z.paste(f, (i % 5 * 540, i // 5 * 675))
z.save(D + "v4/all.jpg", quality=90)
