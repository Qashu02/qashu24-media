# Time-stop test scene (5 s, 150 frames)
main.js replaces the parent folder's main.js (same lib/world2/lion). wt(f) = world clock: everything in the world uses wt(f); only the hero and the camera use f.
fz = cold grade while frozen. snd.py = sound: the world cuts out, low hum + ticks + the hero's own steps stay, hit on resume.
Measured: ~5 s/frame per process at 1080x1920 with two processes (a 45 s video = about 1 hour).
