# 양식 본보기 (자동 정리 대상 아님, 2026-12-26 사용자 요청)

`media/`는 매일 정리되어 지난 게시물의 코드·원고가 지워진다. 그래서 양식별 본보기의 원고와 코드만 여기에 둔다. 사진까지 든 폴더 전체는 `/mnt/project-files/본보기/`에 있다.
최근 게시물을 우선하고, 최근에 쓴 게시물이 없는 양식만 옛 게시물로 채웠다.

| 용도 | 게시물 | 올린 날짜 | 폴더 |
|---|---|---|---|
| 4번 장면 두 개 위아래 | 이지영 강의 중단 | 12월 25일 | `20261225-leejiyoung` |
| 밈·가벼운 소재 | 현우진의 팩트폭행 | 12월 26일 | `20261226-hwjai` |
| 6번 흰 배경 | 할 말 한 연예인들 | 12월 24일 | `20261224-celebspeak` |
| 인물 + 캡처 카드 표지 | 비비의 소리 없는 하트 | 12월 25일 | `20261225-bibilike` |
| 흰 배경 안 그래프 | 이대생과 남녀갈등 | 12월 23일 | `20261223-ewhapill` |
| 2번 캡처 카드 | 수능 연기 안 하는 이유 | 11월 16일 | `20261116-knew` |
| 3번 검은 바탕 틀 | 젠슨 황 사임 | 11월 13일 제작 | `20261113-kress` |
| 5번 그래픽 장 | 김준표 유튜브 영상 삭제 | 11월 26일 | `20261126-kimjunpyo` |
| 7번 썰 매거진형 | 사토시 비트코인 | 12월 4일 | `20261204-satoshi-7` |

## 쓰는 법
- `media/<새 id>/`로 복사해 문구·사진·경로만 바꾼다.
- **틀과 수치만 참고한다.** 옛 게시물의 마지막 팔로우 장, 엑스 출처, 두 줄이 아닌 표지는 지금 규칙과 다르니 따라 하지 않는다.
- 표지 글자는 언제나 `scripts/cover_lay_one.py`로 만든다. 지난 게시물의 cover.py에는 옛 글자 비율이 들어 있다.

## 옛 구도 코드가 필요할 때 (git 기록)
`gh api "repos/evan-stock/cardnews/contents/media/<경로>?ref=<커밋>" -H 'Accept: application/vnd.github.raw'`

| 무엇 | 경로 | 커밋 |
|---|---|---|
| 표지 하단 그라데이션 기준(고려대 근조화환) | `20261215-kuwreath/build_cover_v2.py` | 88dc4e3744ab |
| 단독 인물 누끼 + 그림자 | `20261208-nimol/build_cover_v2.py` | a23ebd5d5a5d |
| 유명인 + 원형 방송 장면 | `20261207-hemsworth/build_cover_v5.py` | ee85699653d6 |
| 인물 뒤 캡처 카드 | `20261209-ningning/build.py` | d26261e45a39 |
| AI 배경 + 캡처 카드 | `20261210-pdcheat2/cover_ai2.py` | abb253dc0cde |
| 표지 사진 카드 붙이기 | `20261215-missgrand/build_cover_card.py` | 0b13a8190510 |
| 내용에 맞춘 그래픽 장 | `20261215-missgrand/custom_cards.py` | dfd8dfbb859a |
| 발언 장(faces) | `20261202-buffett/faces.json` | 7a70009f9050 |
| 패널·표·체크 장 | `20261204-g5demo/graphics.json` | 2eb4df664fc3 |
| summary·rundown·numbered | `20261204-g5demo/graphics2.json` | 66258290f6b0 |
| 7번 다른 예 | `20261204-techspeed-7/spec.json` | 76122652457d |
| 4번 옵션 전체 | `20261126-vcapdemo/spec.json` | 59cfe666c607 |
| 4번 커뮤니티 캡처 한 장 | `20261128-sam7/spec4b.json` | 119cd67f5830 |
| 검은 배경판 | `20261130-darkdemo/spec.json` | 119cd67f5830 |
| 기사 캡처 다듬기 | `20261122-jensennyt/caps2.json` | 700f6b9d359a |
