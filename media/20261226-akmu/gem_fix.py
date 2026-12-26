"""크롬 제미나이 복원 결과(화면 캡처 2장)를 이어 붙여 1080x1350 표지 바탕으로. 별 표시는 지우고, 뒤 안내판의 깨진 글자는 흐리게. 인자: 위 캡처, 아래 캡처."""
import sys, cv2, numpy as np
D = "media/20261226-akmu/cand/"
a, b = cv2.imread(sys.argv[1]), cv2.imread(sys.argv[2])
s = a.shape[1] / 1600; w = round(1296 * s) - 1; off = round(760 * s)
o = np.zeros((off + 800, w, 3), np.uint8); o[off:] = b[:800, :w]; o[:800] = a[:800, :w]
m = np.zeros(o.shape[:2], np.uint8); y = off + 640
cv2.fillPoly(m, [np.array([[1045, y - 36], [1056, y - 9], [1082, y], [1056, y + 9], [1045, y + 36], [1034, y + 9], [1008, y], [1034, y - 9]])], 255)
o = cv2.inpaint(o, cv2.dilate(m, np.ones((5, 5))), 5, cv2.INPAINT_TELEA)
p = o[282:338, 676:808].copy(); o[282:338, 676:808] = np.where((p.max(2) > 45)[..., None] & (np.ogrid[:56, :132][1] < 75 + 60)[..., None], cv2.GaussianBlur(p, (0, 0), 7), p)
cv2.imwrite(D + "cover_gemini.png", cv2.resize(o, (1080, 1350), interpolation=cv2.INTER_AREA))
