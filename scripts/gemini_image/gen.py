"""Gemini 이미지 생성: drafts/gemini_image.json 의 prompts 를 그려 state/gemini_image/ 에 저장.
키는 GEMINI_API_KEY 에서만 읽고 출력하지 않는다. 모델은 cfg.model 이 없으면 목록에서 이미지 모델을 고른다.
(2026-11-21) 인자: gen.py [원고 json] [결과 폴더] — 없으면 예전 그대로. 원고에 "refs"(저장소 안 그림 경로 목록)를 주면
참고 그림으로 함께 보낸다(그림체 맞추기). 항목별 "refs"도 가능."""
import base64, json, os, sys, time, requests
cfg = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "drafts/gemini_image.json")); key = os.environ.get("GEMINI_API_KEY", "").strip()
out = sys.argv[2] if len(sys.argv) > 2 else "state/gemini_image"; os.makedirs(out, exist_ok=True)


def ref_part(path):
    mime = "image/png" if path.lower().endswith(".png") else "image/jpeg"
    return {"inline_data": {"mime_type": mime, "data": base64.b64encode(open(path, "rb").read()).decode()}}
if not key: print("GEMINI_API_KEY 없음"); sys.exit(1)
H = {"x-goog-api-key": key}
# 2026-12-01: 인증·한도 오류(401/402 크레딧 소진/403/429)면 예비 키(GEMINI_API_KEY_FALLBACK)로 한 번 바꿈
spare = os.environ.get("GEMINI_API_KEY_FALLBACK", "").strip()
if spare == key: spare = ""
def use_spare():
    global spare
    if not spare: return False
    print("예비 키로 바꿈"); H["x-goog-api-key"] = spare; spare = ""; return True
_ml = requests.get("https://generativelanguage.googleapis.com/v1beta/models?pageSize=200", headers=H, timeout=60)
if _ml.status_code in (400, 401, 403, 429) and use_spare():
    _ml = requests.get("https://generativelanguage.googleapis.com/v1beta/models?pageSize=200", headers=H, timeout=60)
models = _ml.json().get("models", [])
img = [m["name"].split("/")[-1] for m in models if "image" in m["name"] and "generateContent" in m.get("supportedGenerationMethods", [])]
print("이미지 모델:", img)
# 2026-12-07 사용자: Pro 이미지 모델은 비싸서 허락 없이 쓰지 않는다. 원고에 "allow_pro": true 가 있을 때만 Pro 사용(대체 후보 포함).
allow_pro = bool(cfg.get("allow_pro"))
if not allow_pro: img = [m for m in img if "pro" not in m]
want = cfg.get("model")
if want and "pro" in want and not allow_pro: print("Pro 모델 요청 무시(allow_pro 없음):", want); want = None
order = [want] if want else []
order += [m for m in img if "flash" in m and "lite" not in m] + img
cands = []
for m in order:
    if m in img and m not in cands: cands.append(m)
if not cands: print("이미지 모델 없음"); sys.exit(1)
print("후보 모델:", cands)
style = cfg.get("style", "")
report = []
bad = set()
for it in cfg["prompts"]:
    parts = [ref_part(x) for x in it.get("refs", cfg.get("refs", []))] + [{"text": (style + "\n\n" + it["prompt"]).strip()}]
    body = {"contents": [{"parts": parts}],
            "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": it.get("aspect", "9:16")}}}
    if it.get("size"):  # "2K"/"4K": gemini-3 pro·3.1 flash 이미지 모델만 지원(2026-11-30 화질 개선용)
        body["generationConfig"]["imageConfig"]["imageSize"] = it["size"]
    ok = False
    for model in [m for m in cands if m not in bad]:
        r = None
        for attempt in range(3):
            b = json.loads(json.dumps(body))
            if "gemini-3" not in model: b["generationConfig"]["imageConfig"].pop("imageSize", None)  # 2K/4K 는 gemini-3 계열만
            r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent", json=b, headers=H, timeout=300)
            if r.status_code == 200: break
            print(it["name"], model, "HTTP", r.status_code, r.text[:160].replace("\n", " "))
            if r.status_code in (401, 402, 403, 429) and use_spare(): continue
            if r.status_code in (429, 403, 404) and ("limit: 0" in r.text or r.status_code != 429): break
            time.sleep(10)
        if r.status_code != 200:
            if "limit: 0" in r.text or r.status_code in (403, 404): bad.add(model)
            continue
        for c in r.json().get("candidates", []):
            for p in c.get("content", {}).get("parts", []):
                d = p.get("inlineData") or p.get("inline_data")
                if d and d.get("data"):
                    ext = "png" if "png" in d.get("mimeType", d.get("mime_type", "png")) else "jpg"
                    open(f"{out}/{it['name']}.{ext}", "wb").write(base64.b64decode(d["data"])); ok = True; break
            if ok: break
        if ok: report.append(f"{it['name']}: 성공 ({model})"); break
    if not ok: report.append(f"{it['name']}: 실패")
print("\n".join(report)); open(f"{out}/report.txt", "w").write("\n".join(report) + "\n")
