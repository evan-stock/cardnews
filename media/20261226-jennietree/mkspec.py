import json
I = "media/20261226-jennietree/"
rows = [
 ("c2.png", "제니 인스타그램(2023.12.31)", "2023년 마지막 날, 제니가 올린 트리 인증샷", "선물까지 쫙 깔아 둔\n천장 닿을 듯한 '대형 트리'"),
 ("c3.png", "제니 유튜브 'This or That'(2024.12.14)", "그런데 1년 뒤 영상 속 트리는", "갑자기 '반쪽'이 됐다\n슬슬 귀찮아진 건가ㅋㅋ"),
 ("c4.png", "온라인 커뮤니티 확산 이미지", "그리고 2026년 버전이라며 퍼진 사진", "잎은 다 어디 가고\n'나뭇가지'에 방울 몇 개ㅋㅋ"),
 ("c5.png", "왼쪽: 제17회 대중문화예술상 현장 영상(2026.10.29)", "근데 이 옷, 이 머리 어디서 봤다 했더니", "10월 '수상소감' 영상에\n나뭇가지만 '합성'한 짤이었음"),
 ("c6.png", "제니 인스타그램(2026.12.25)", "짤이 퍼진 그날 저녁, 제니가 올린 사진", "진짜 2026년 트리는\n줄기는커녕 '초대형'이었음ㅋㅋ"),
]
json.dump([dict(theme="light", box_w={"c5.png":1000,"c2.png":690,"c6.png":630}.get(c,860), cap_max_h=900, sub_pos="below", box_bg=[255,255,255], kind="single", fit="contain",
  cap=I+"cand/"+c, src=s, sub=b, title=t, out=f"{I}{n:02d}.jpg") for n,(c,s,b,t) in enumerate(rows, 2)], open(I+"spec_light.json","w"), ensure_ascii=False, indent=1)
json.dump([dict(out=I+"07.jpg", sub="누리꾼 반응", title="", note="온라인 커뮤니티 반응(2026.12.26)", items=[
 "이 정도면 내년에는 크리스마스날 그냥 자겠는데", "저 나무 탈모 걸린 거 아님?", "내년엔 나뭇가지 하나에 트리장식 하나 올려놓겠네",
 "이해감 저거 치우고 정리하기 빡셈", "왜 점점 시들어가냐"])], open(I+"react.json","w"), ensure_ascii=False, indent=1)
