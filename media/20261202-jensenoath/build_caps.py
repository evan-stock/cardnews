"""젠슨 황 하원 증언: 기사·성명 화면에서 제목·해당 문단만 잘라 흰 여백으로 붙인다."""
from PIL import Image
D = "media/20261202-jensenoath/cand/"
def stack(src, parts_box, out, gap=36, pad=(40, 30)):
    im = Image.open(D + src).convert("RGB")
    parts = [im.crop(b) for b in parts_box]
    w = max(p.size[0] for p in parts) + pad[0] * 2
    h = sum(p.size[1] for p in parts) + gap * (len(parts) - 1) + pad[1] * 2
    c = Image.new("RGB", (w, h), (255, 255, 255)); y = pad[1]
    for p in parts:
        c.paste(p, (pad[0], y)); y += p.size[1] + gap
    c.save(D + out, quality=92); print(out, c.size)
# 미크스 성명: 제목 + 첫 문단(선서 인정·연회장·문자 삭제)
stack("meeks.jpg", [(410, 715, 1800, 885), (140, 1375, 1530, 1835)], "c_meeks.jpg")
# 뉴스핌: 제목 + FT 문단(11~12시간, 처음 시인, 그동안 일축)
stack("newspim.jpg", [(150, 630, 1420, 830), (190, 2266, 1700, 2488)], "c_np1.jpg")
# 뉴스핌: 물레나 '가짜뉴스' 철회 + 블룸버그 미크스 '어떻게든 어딘가에서 누군가가'
stack("newspim.jpg", [(190, 2516, 1700, 2892)], "c_np2.jpg")
# 뉴스웍스: 제목 + 매스트 '고의로 무시', 앨리스 황에게 기기
stack("newsworks.jpg", [(100, 745, 1340, 965), (130, 2340, 1360, 2700)], "c_nw.jpg")
