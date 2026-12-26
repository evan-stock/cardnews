"""표지: 배경·옷만 복원본, 사람 얼굴은 원본 영상 그대로(앞뒤 프레임을 맞춰 겹쳐 노이즈만 줄임). 인자: 원본 영상."""
import sys, cv2, numpy as np
D = "media/20261226-akmu/cand/"
r = cv2.imread(D + "cover_src.png")[262:1612]; g = cv2.imread(D + "cover_gemini.png")
c = cv2.VideoCapture(sys.argv[1]); f = c.get(5); fr = []; c.set(1, int(30.63 * f) - 5)
for _ in range(11): fr.append(c.read()[1][262:1612])
def stack(x0, y0, x1, y1, sh):
    P = 30; ref = r[y0:y1, x0:x1]; rg = cv2.cvtColor(ref, 6).astype("float32"); H, W = rg.shape; got = []
    X0, Y0, X1, Y1 = max(x0 - P, 0), y0 - P, min(x1 + P, 1080), y1 + P
    for im in fr:
        s = im[Y0:Y1, X0:X1]; M = np.float32([[1, 0, x0 - X0], [0, 1, y0 - Y0]])
        try: cc, M = cv2.findTransformECC(rg, cv2.cvtColor(s, 6).astype("float32"), M, cv2.MOTION_AFFINE, (3, 80, 1e-5), None, 5)
        except cv2.error: continue
        got.append((cc, cv2.warpAffine(s, M, (W, H), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)))
    got.sort(key=lambda t: -t[0]); got = got[:5]; print([round(t[0], 4) for t in got])
    a = np.mean([t[1].astype("float32") for t in got], 0)
    return np.clip(a + sh * (a - cv2.GaussianBlur(a, (0, 0), 2.2)), 0, 255)
def put(box, ells, feather, sh=0.9):
    x0, y0, x1, y1 = box; a = stack(*box, sh); b = g[y0:y1, x0:x1].astype("float32"); m = np.zeros(a.shape[:2], np.uint8)
    for x, y, p, q, t in ells: cv2.ellipse(m, (x - x0, y - y0), (p, q), t, 0, 360, 255, -1)
    i = m > 0; a += (b[i].mean(0) - a[i].mean(0)) * 0.2
    a += cv2.GaussianBlur(np.random.default_rng(1).normal(0, 5, a.shape[:2]), (0, 0), 0.7)[..., None]
    w = cv2.GaussianBlur(m, (0, 0), feather)[..., None] / 255.
    g[y0:y1, x0:x1] = np.clip(a * w + b * (1 - w), 0, 255)
put((440, 270, 680, 470), [(558, 372, 52, 60, -8)], 6)
put((900, 170, 1080, 370), [(1045, 268, 42, 62, 0)], 6)
put((900, 230, 1000, 350), [(948, 292, 26, 34, 0)], 7, 0.2)
cv2.imwrite(D + "cover_face.png", g)
