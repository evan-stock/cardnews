"""올라간 뒤 장 문구만 기존 말투에 호들갑만 얹어 바꾼 시안. 저장소 맨 위에서 실행."""
import json, subprocess, sys, shutil, glob
from PIL import Image
D = "media/20261230-nhis/"
N = {2: ("12월 29일 감사원 발표, 건보공단이 정부 한도를 넘겨", "직원 인건비로 8년간\n무려 '5,192억'을 더 썼다"),
     3: ("방법은 인건비 한도를 계산하는 엑셀이었다", "월급 적은 5·6급 직원이\n엑셀에선 '4급'으로 둔갑"),
     4: ("그렇게 생긴 여윳돈으로 해마다 월급을 올리면서", "117억이던 초과액이\n7년 만에 '11배'로 뛰었다"),
     5: ("2015년 내부 문서에 이미 '추가 가용재원'이라고 적음", "심지어 '알고' 있었다\n담당자는 \"좋은 기회\"라고 진술"),
     6: ("2024년 결국 들켰는데, 그해 8월 기재부와 만난 자리", "노조 관리하라고 했더니\n'입막음' 이미 해놨다고 함"),
     7: ("위반 금액이 확정되고 보름 뒤, 규정보다 72억 많게", "반성은커녕 성과급으로\n'510억'을 통 크게 쐈다"),
     8: ("8년간 더 쓴 5,192억 가운데", "건보료 등 보험 재정에서\n'4,292억'이나 빠져나감"),
     9: ("한 번에 안 깎고 12년에 나눠 깎기로 해서 2035년까지", "그런데 이게 끝이 아니다\n최대 '7,717억' 더 나갈 판")}
rows = json.load(open(D + "spec_light.json")); out = []
for r in rows:
    k = int(r["out"][-6:-4])
    if k in N: r["sub"], r["title"] = N[k]; r["out"] = f"{D}v5/{k:02d}.jpg"; out.append(r)
json.dump(out, open(D + "v5/spec_light.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/video_cap_card.py", D + "v5/spec_light.json"], check=True)
for k in range(1, 11):
    if k not in N: shutil.copy(f"{D}{k:02d}.jpg", D + "v5/")
fs = [Image.open(f"{D}v5/{k:02d}.jpg").convert("RGB").resize((540, 675)) for k in range(1, 11)]
z = Image.new("RGB", (2700, 1350))
for i, f in enumerate(fs): z.paste(f, (i % 5 * 540, i // 5 * 675))
z.save(D + "v5/all.jpg", quality=90)
