import json
D = "media/20261225-bibilike/"
R = [("c2.png", "명피디 인스타그램 화면(2026.12.24)", "성탄 전야, 인스타그램 화면 한 장이 퍼졌다", "'좋아요' 누른 사람에\n가수 '비비' 이름이 떴다"),
 ("c3.png", "명피디 인스타그램(화질 보정본)", "비비가 누른 건 23일 밤 서강대교를 건넌 대학생들 사진", "“2026년 역사에 남을\n'최고의 사진'”"),
 ("iucmt.png", "아이유 인스타그램 댓글 일부(2026.12.23)", "그 무렵 다른 연예인 SNS는 이런 댓글로 몸살이었다", "“학생들에게 힘을 보태주세요”\n아이유는 결국 '댓글창' 닫았다"),
 ("c5.png", "비비 인스타그램(2026.11.20)", "연예인들이 입장을 요구받던 그때, 비비는", "말 대신 '좋아요' 하나\n그 '한 번'에 난리가 났다"),
 ("c6.png", "온라인 커뮤니티 반응", "좋아요 하나를 두고 이런 글까지 올라왔다", "“밤양갱 비비 얘 '2찍'이었냐?”\n좋아요 한 번에 '날 선 말'도")]
json.dump([dict(theme="light", box_w=1000, cap_max_h=880, sub_pos="below", box_bg=[12, 16, 22] if c == "iucmt.png" else [255, 255, 255],
    kind="single", fit="contain", cap=D + "cand/" + c, src=s, sub=b, title=t, out=f"{D}{i:02d}.jpg") for i, (c, s, b, t) in enumerate(R, 2)],
    open(D + "spec_light.json", "w"), ensure_ascii=False, indent=1)
json.dump([dict(out=D + "07.jpg", sub="누리꾼 반응", title="", note="온라인 커뮤니티 반응(2026.12.25)", items=[
 "오늘부터 비비팬이다", "우리의 애국자 비비님 당신이 있어서 든든합니다", "할수있지ㅇㅇ",
 "필요하면 좋아요 누를수 있지 그걸 득달같이 캡처해서 논란을 만드나 참나"])], open(D + "react.json", "w"), ensure_ascii=False, indent=1)
