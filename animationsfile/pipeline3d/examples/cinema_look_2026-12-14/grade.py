"""Cinema-footage grade: natural desaturated colour, soft directional light + shadows,
shallow depth of field, subtle motion blur, gentle lens softness, 4% 35mm grain."""
import sys, numpy as np
from PIL import Image, ImageFilter
from scipy.ndimage import gaussian_filter, uniform_filter1d, zoom
src, dst, y0, y1 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])  # focus band rows
im = np.asarray(Image.open(src).convert('RGB')).astype(np.float32)/255
H, W, _ = im.shape
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
# 1. depth of field: blur grows with distance from the in-focus band; bg also gets a slight horizontal pan blur
d = np.clip(np.maximum(y0-yy, yy-y1)/450, 0, 1)[..., None]
bg = gaussian_filter(im, (6, 6, 0)); bg = uniform_filter1d(bg, 15, axis=1)
mid = gaussian_filter(im, (2.5, 2.5, 0))
out = np.where(d < .5, im*(1-2*d)+mid*(2*d), mid*(2-2*d)+bg*(2*d-1))
# subtle motion blur on the moving taxi (horizontal), blended lightly
out = out*.75 + uniform_filter1d(out, 9, axis=1)*.25
# 2. soft directional light: warm key from upper-left street lamps, falloff to lower-right, contact shadow under the cab
key = np.exp(-(((xx-W*.2)/(W*.9))**2 + ((yy-H*.28)/(H*.55))**2))
light = .72 + .45*key
shadow = 1 - .45*np.exp(-(((xx-W*.5)/(W*.55))**2 + ((yy-(y1+40))/90)**2))
out = out*(light*shadow)[..., None]
# 3. natural, slightly desaturated colour: lift blacks, roll off highlights, warm highlights / cool shadows
lum = (out@[.2126, .7152, .0722])[..., None]
out = lum + (out-lum)*.76
out = np.clip(out,0,1)
out = out*out*(3-2*out)*.55 + out*.45   # gentle S-curve, keeps real blacks
out = .015 + out*.97
lum = (out@[.2126, .7152, .0722])[..., None]
out = out + (lum-.45)*np.array([.05, .015, -.04]) * 1.0
# 4. lens: gentle softness, highlight halation, tiny edge chroma, soft natural vignette
out = gaussian_filter(out, (1.1, 1.1, 0))
hi = np.clip(out-.7, 0, 1); out = out + gaussian_filter(hi, (22, 22, 0))*np.array([.35, .22, .12])
r = np.sqrt(((xx-W/2)/(W/2))**2 + ((yy-H/2)/(H/2))**2)
out = out*(1-.22*np.clip(r-.55, 0, 1)**1.5)[..., None]
sh = 2
out[..., 0] = np.where(r > .7, np.roll(out[..., 0], sh, 1)*.5+out[..., 0]*.5, out[..., 0])
out[..., 2] = np.where(r > .7, np.roll(out[..., 2], -sh, 1)*.5+out[..., 2]*.5, out[..., 2])
# 5. 4% 35mm grain: luminance-weighted, slightly clumpy (generated at 1/1.6 size and upscaled)
rng = np.random.default_rng(35)
g = rng.normal(0, 1, (int(H/1.6), int(W/1.6))).astype(np.float32)
g = zoom(g, (H/g.shape[0], W/g.shape[1]), order=1)[:H, :W]
g = g/g.std()*.04
lum = out@[.2126, .7152, .0722]
out = out + (g*(.6+.8*lum*(1-lum)*2))[..., None]
Image.fromarray((np.clip(out, 0, 1)*255+.5).astype(np.uint8)).save(dst, quality=92)
