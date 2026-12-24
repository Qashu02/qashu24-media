"""om_glitch.py <video> : finds single-frame glitches (a frame unlike both neighbours while the neighbours match). Must print 0."""
import sys, subprocess, numpy as np
W, H = 108, 192; r = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
f = np.frombuffer(r, np.uint8).reshape(-1, H, W).astype(np.float32); n = 0
for i in range(1, len(f) - 1):
    a, b, c = np.abs(f[i] - f[i - 1]).mean(), np.abs(f[i] - f[i + 1]).mean(), np.abs(f[i + 1] - f[i - 1]).mean()
    if min(a, b) > 5 and c < min(a, b) * 0.6: n += 1; print("glitch frame", i, "t=%.2f" % (i / 30), round(a, 1), round(b, 1), round(c, 1))
print("glitches:", n, "of", len(f), "frames")
sd = f[:, 40:140].std(axis=(1, 2)); flat = [i for i in range(len(f)) if sd[i] < 0.45 * np.median(sd[max(0, i - 45):i + 45])]; print("flat frames:", flat)
