# Person+product cutout with white sticker outline over a blurred, zoomed background.
# usage: python3 cutout.py in.jpg out.png zoom cx cy
import sys
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
from rembg import remove, new_session

src, dst, zoom, cx, cy = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
im = Image.open(src).convert("RGB")
W, H = im.size
m1 = np.array(remove(im, session=new_session("u2net_human_seg"), only_mask=True), dtype=np.float32)
m2 = np.array(remove(im, session=new_session("isnet-general-use"), only_mask=True), dtype=np.float32)
m = np.maximum(m1, m2)
mask = Image.fromarray(((m > 90) * 255).astype(np.uint8))
# close small holes, keep edges smooth
if len(sys.argv) > 6:  # optional erase rect x0,y0,x1,y1 (fractions of original frame), e.g. table edge
    x0, y0, x1, y1 = [float(v) for v in sys.argv[6].split(",")]
    a = np.array(mask); a[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)] = 0; mask = Image.fromarray(a)
mask = mask.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9))
mask = mask.filter(ImageFilter.GaussianBlur(2)).point(lambda v: 255 if v > 128 else 0)
from scipy import ndimage
lab, n = ndimage.label(np.array(mask) > 0)
if n > 1:
    sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
    keep = 1 + int(np.argmax(sizes))
    a = ((lab == keep) * 255).astype(np.uint8)
    a = ndimage.binary_fill_holes(a > 0).astype(np.uint8) * 255
    mask = Image.fromarray(a)
outline = mask.filter(ImageFilter.MaxFilter(21)).filter(ImageFilter.GaussianBlur(1.5))

def zoomed(img):
    nw, nh = int(W * zoom), int(H * zoom)
    big = img.resize((nw, nh), Image.LANCZOS)
    x = int(min(max(cx * nw - W / 2, 0), nw - W)); y = int(min(max(cy * nh - H / 2, 0), nh - H))
    return big.crop((x, y, x + W, y + H))

bg = im.filter(ImageFilter.GaussianBlur(18))
bg = ImageEnhance.Brightness(bg).enhance(1.03)
fg = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.12)).enhance(1.06)
out = zoomed(bg)
white = Image.new("RGB", (W, H), "#ffffff")
out.paste(white, (0, 0), zoomed(outline))
out.paste(zoomed(fg), (0, 0), zoomed(mask))
out.save(dst)
