from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

SRC = "downloads/sundaychrome"
OUT = "work/sunday-chrome-site/assets"
FONTS = "work/sunday-chrome-site/fonts"
BOLD = f"{FONTS}/SpaceGrotesk-3.ttf"
MED = f"{FONTS}/SpaceGrotesk-2.ttf"
REG = f"{FONTS}/SpaceGrotesk-1.ttf"

def hexc(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i+2], 16) for i in (0, 2, 4)], dtype=np.uint8)

# ---------- cover ----------
cover = Image.open(f"{SRC}/Rearview_amber.png").convert("RGB")
print("cover", cover.size)
web = cover.resize((1400, 1400), Image.LANCZOS)
web.save(f"{OUT}/rearview-amber.jpg", quality=88, optimize=True, progressive=True)
print("cover jpg saved")

# ---------- light wordmark png (recolour dark -> chrome, keep coral) ----------
logo = Image.open(f"{SRC}/SUNDAY_CHROME.png").convert("RGBA")
arr = np.array(logo)
r, g, b, a = arr[..., 0].astype(int), arr[..., 1].astype(int), arr[..., 2].astype(int), arr[..., 3]
coral = (r > 180) & (g < 160) & (b < 140)
light = arr.copy()
light[..., 0] = np.where(coral, 255, 216)
light[..., 1] = np.where(coral, 107, 222)
light[..., 2] = np.where(coral, 74, 230)
Image.fromarray(light).save(f"{OUT}/sunday-chrome-logo-light.png", optimize=True)
print("light logo saved", logo.size)

# trim bbox of the logo for icon work
bbox = logo.split()[-1].getbbox()
print("logo bbox", bbox)

# ---------- apple touch icon: the O of CHROME on a chrome tile ----------
# O path bbox in svg units: x 998..1428, y 373..642 ; png = (x+32, y-50) * (3200/2248)
k = 3200 / 2248
box = (int((998 + 32) * k) - 4, int((373 - 50) * k) - 4, int((1428 + 32) * k) + 4, int((642 - 50) * k) + 4)
print("crop box", box)
o = logo.crop(box)
ow, oh = o.size
S = 180
icon = Image.new("RGB", (S, S), tuple(hexc("D8DEE6")))
idr = ImageDraw.Draw(icon)
# subtle chrome sheen
for y in range(S):
    t = y / S
    c = tuple(int(c1 + (c2 - c1) * t) for c1, c2 in zip(hexc("EEF2F6"), hexc("C3CBD6")))
    idr.line([(0, y), (S, y)], fill=c)
target_h = int(S * 0.56)
scale = target_h / oh
o2 = o.resize((int(ow * scale), target_h), Image.LANCZOS)
icon.paste(o2, ((S - o2.width) // 2, (S - o2.height) // 2 - 2), o2)
# rounded corners mask
mask = Image.new("L", (S, S), 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, S - 1, S - 1], radius=int(S * 0.22), fill=255)
rounded = Image.new("RGB", (S, S), (22, 27, 38))
rounded.paste(icon, (0, 0), mask)
rounded.save(f"{OUT}/apple-touch-icon.png", optimize=True)
print("icon saved")

# ---------- og image 1200x630 ----------
W, H = 1200, 630
bg_top = hexc("10275F")
bg_bot = hexc("070C18")
arr = np.zeros((H, W, 3), dtype=np.float32)
for y in range(H):
    t = y / (H - 1)
    arr[y, :, :] = bg_top.astype(np.float32) * (1 - t) + bg_bot.astype(np.float32) * t
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
# warm glow behind cover
glow = np.clip(1 - np.sqrt((xx - 900) ** 2 + (yy - 330) ** 2) / 520, 0, 1) ** 2.4
arr += glow[..., None] * np.array([255., 120., 70.]) * 0.32
img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))

# cover on the right
CS = 440
cv = cover.resize((CS, CS), Image.LANCZOS)
shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(shadow)
sd.rectangle([690 + 10, 95 + 14, 690 + 10 + CS, 95 + 14 + CS], fill=(0, 0, 0, 170))
shadow = shadow.filter(ImageFilter.GaussianBlur(26))
img = Image.alpha_composite(img.convert("RGBA"), shadow).convert("RGB")
img.paste(cv, (690, 95))

d = ImageDraw.Draw(img, "RGBA")

# wordmark light
lw = Image.open(f"{OUT}/sunday-chrome-logo-light.png")
lw = lw.crop(lw.split()[-1].getbbox())
lw_h = 92
lw = lw.resize((int(lw.width * lw_h / lw.height), lw_h), Image.LANCZOS)
img.paste(lw, (80, 74), lw)

def tracked(draw, xy, text, font, fill, tracking=0.0):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + tracking
    return x

f_label = ImageFont.truetype(MED, 20)
f_title = ImageFont.truetype(BOLD, 66)
f_sub = ImageFont.truetype(MED, 25)
f_url = ImageFont.truetype(REG, 19)

tracked(d, (80, 200), "FROSTLUNE", f_label, (216, 222, 230, 150), 5.0)
d.line([(80 + 158, 213), (80 + 184, 213)], fill=(255, 107, 74, 230), width=2)
tracked(d, (80 + 200, 200), "FL\u2013SC01", f_label, (216, 222, 230, 150), 5.0)

# title, shrink to fit 560px
size = 66
while True:
    f = ImageFont.truetype(BOLD, size)
    if d.textlength("Rearview Amber", font=f) <= 560 or size <= 40:
        break
    size -= 2
f_title = f
d.text((78, 252), "Rearview Amber", font=f_title, fill=(243, 246, 250, 255))

tracked(d, (80, 352), "DEBUT ALBUM \u00b7 8 TRACKS", f_sub, (216, 222, 230, 205), 1.2)
tracked(d, (80, 394), "COMING THIS WEEK", f_sub, (255, 139, 110, 245), 1.2)

d.line([(80, 470), (560, 470)], fill=(216, 222, 230, 45), width=1)
tracked(d, (80, 496), "GOLDEN HOUR DRIVES, BRUSHED CHROME,", f_url, (216, 222, 230, 130), 2.2)
tracked(d, (80, 522), "AND ANALOG STATIC.", f_url, (216, 222, 230, 130), 2.2)

tracked(d, (80, H - 62), "SUNDAYCHROME.GITHUB.IO", f_url, (216, 222, 230, 150), 3.4)

arr = np.asarray(img).astype(np.float32)
rng = np.random.default_rng(5)
arr += rng.normal(0, 3.0, (H, W, 1))
img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
img.save(f"{OUT}/og-rearview-amber.jpg", quality=90, optimize=True, progressive=True)
print("og saved")
