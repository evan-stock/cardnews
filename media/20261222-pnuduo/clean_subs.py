"""커뮤니티본(full.mp4)에 박힌 흰 자막을 프레임마다 주변 색으로 메운다 → full_clean.mp4. 저장소 루트에서 실행."""
import subprocess, numpy as np, cv2
V = "media/20261222-pnujun/video/"; W, H, Y0, Y1 = 938, 1192, 828, 972
r = subprocess.Popen(["ffmpeg", "-v", "error", "-i", V + "full.mp4", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
w = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-i", V + "full.mp4",
                      "-map", "0:v", "-map", "1:a", "-vf", "unsharp=5:5:0.6", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "copy", V + "full_clean.mp4"], stdin=subprocess.PIPE)
k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19))
while True:
    b = r.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    f = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy(); roi = f[Y0:Y1]
    m = cv2.dilate((cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY) > 125).astype(np.uint8), k)
    s = cv2.inpaint(cv2.resize(roi, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), cv2.resize(m, (W // 2, (Y1 - Y0) // 2), interpolation=cv2.INTER_NEAREST), 4, cv2.INPAINT_TELEA)
    s = cv2.GaussianBlur(cv2.resize(s, (W, Y1 - Y0)), (0, 0), 2)
    a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 2)[..., None]
    f[Y0:Y1] = (roi * (1 - a) + s * a).astype(np.uint8); w.stdin.write(f.tobytes())
w.stdin.close(); w.wait()
