# 애니메이션 스킬 (오늘의쓸모 쇼츠 설명 그래픽용)

출처: github.com/artemnovitckii/claude-animation-skills (MIT, LICENSE). 2026-12-08 설치. 빠른 스킬 8개만 가져옴
(graph·map-route·breakdown·kurzgesagt·low-poly·minecraft·dan-koe·minimalistic-graphics). 막대 인간·3D 만화 엔진은 음성이 한국어를 못 해서 뺌.

바꾼 점: kit/anim.py 가 템플릿 글꼴마다 한글 구간을 Pretendard(kit/fonts)로 자동으로 덮는다. 스펙에 한글을 그냥 쓰면 된다.
템플릿에 박힌 영어(예: kurzgesagt 의 행성 이름·Moon/Earth 태그, map-route 의 "min"·"km to go"·"Arrived")는 템플릿을 스펙 옆에 복사해 고치고 스펙에 "template": "<사본>.html".

## 쓰는 법
```bash
bash scripts/anim_skills/setup.sh                                   # 세션마다 한 번(약 1분)
python3 scripts/anim_skills/skills/graph/build.py media/<id>/gfx1.graph.json
# -> media/<id>/gfx1.graph.mp4 (1080x1920, 30fps, 4~5초) + .sheet.jpg (빨간 틀 = 안전 영역)
```
스펙 형식·취향 규칙은 각 skills/<이름>/SKILL.md. 렌더: 2D 약 10~15초, 3D(map-route·breakdown·low-poly·minecraft) 약 1.5~2분.
나온 mp4 는 card_render.py 원고의 그래픽 장면 클립으로 넣는다(실사 → 그래픽 → 실사 구성은 그대로).

## 어디에 맞나
- graph: 숫자가 변하는 흐름(통계·가격·기록). 출처 있는 숫자만.
- map-route: 경로·이동 거리(지도는 장식용 가상 도시).
- breakdown: 물건 속 구조 6층 분해(다른 물건은 템플릿 수정).
- kurzgesagt: 우주·크기 비교(새 장면은 템플릿 수정).
- low-poly / minecraft / dan-koe / minimalistic-graphics: 분위기·은유 장면.

## 주의
- 같은 틀만 반복하면 비진정성(양산형) 위험. 영상 전체를 이걸로 만들지 말고 설명 구간 그래픽으로만.
- 시험 렌더: 프로젝트 문서 claude/애니스킬_시험_1208/.
