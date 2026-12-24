"""Thumbnail compositor: supersampled base frame -> Full HD, punch-in crop, contrast/saturation, edge vignette,
bold outlined title text, red tag, then an unsharp-mask pass for crisp edges.
Usage: make_thumb.py base.png out.jpg W H zoom cx cy layout(v|h) font"""
import sys, os
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

base, out, W, H, zoom, cx, cy, layout, font = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6]), float(sys.argv[7]), sys.argv[8], sys.argv[9]
im = Image.open(base).convert("RGB")
bw, bh = im.size
# punch-in crop around (cx, cy) given as fractions of the base frame
cw, ch = bw / zoom, bh / zoom
x0 = min(max(cx * bw - cw / 2, 0), bw - cw); y0 = min(max(cy * bh - ch / 2, 0), bh - ch)
im = im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.LANCZOS)
im = ImageEnhance.Contrast(im).enhance(float(os.environ.get("CONTRAST", "1.18")))
im = ImageEnhance.Color(im).enhance(float(os.environ.get("COLOR", "1.22")))

# darken top and bottom so the text pops
shade = Image.new("L", (W, H), 0); d = ImageDraw.Draw(shade)
band = int(H * (0.36 if layout == "v" else 0.42))
for y in range(band):
    d.line([(0, y), (W, y)], fill=int(205 * (1 - y / band) ** 1.4))
    d.line([(0, H - 1 - y), (W, H - 1 - y)], fill=int(150 * (1 - y / band) ** 1.6))
im = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), im, shade)

dr = ImageDraw.Draw(im)
def text(s, x, y, size, fill, anchor="mm", stroke=None):
    f = ImageFont.truetype(font, size)
    while dr.textbbox((0, 0), s, font=f)[2] > W * 0.9 and size > 20:
        size -= 4; f = ImageFont.truetype(font, size)
    sw = stroke if stroke is not None else max(4, size // 14)
    dr.text((x + size * 0.04, y + size * 0.05), s, font=f, fill=(0, 0, 0), anchor=anchor, stroke_width=sw, stroke_fill=(0, 0, 0))
    dr.text((x, y), s, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=(0, 0, 0))
def tag(s, x, y, size, bg, fg, anchor="mm"):
    f = ImageFont.truetype(font, size)
    l, t, r, b = dr.textbbox((x, y), s, font=f, anchor=anchor)
    pad = size * 0.22
    dr.rectangle((l - pad, t - pad * 0.7, r + pad, b + pad * 0.7), fill=bg)
    dr.text((x, y), s, font=f, fill=fg, anchor=anchor)

YEL, WHITE, RED = (255, 214, 0), (255, 255, 255), (214, 24, 24)
import os
T1, T2, TAG = os.environ.get("T1", "ONE WRONG"), os.environ.get("T2", "SIGNAL"), os.environ.get("TAG", "290 ON BOARD")
if layout == "v":
    text(T1, W / 2, H * 0.095, int(H * 0.105), WHITE)
    text(T2, W / 2, H * 0.195, int(H * 0.13), YEL)
    tag(TAG, W / 2, H * 0.88, int(H * 0.05), RED, WHITE)
else:
    text("ONE WRONG SIGNAL", W / 2, H * 0.13, int(H * 0.15), YEL)
    tag("290 ON BOARD", W * 0.5, H * 0.88, int(H * 0.085), RED, WHITE)

im = im.filter(ImageFilter.UnsharpMask(radius=2.2, percent=140, threshold=2))
im.save(out, quality=95, subsampling=0)
print("wrote", out, im.size)
