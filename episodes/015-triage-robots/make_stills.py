#!/usr/bin/env python3
"""Rebuilds the 015 stills (public-domain scans via archive.org, downloaded to WORK) into 3840x2160 JPEGs in WORK/img.
Sources: millersphotographic07franrich (Photographic History of the Civil War vol. 7, 1911; pages n<leaf>), memoirsmilitary00wallgoog (Larrey, Memoirs of Military Surgery, 1815 ed.),
portrait-of-dominique-jean-larrey-endlos (painting), napoleon-on-the-battlefield-of-eylau-endlos (Gros painting, 1808)."""
import os, subprocess
from PIL import Image, ImageFilter, ImageEnhance
W = "/home/claude/work/s015"; OUT = W + "/img"; os.makedirs(OUT, exist_ok=True)
def get(url, f):
    if not os.path.exists(f) or os.path.getsize(f) < 1000: subprocess.run(["curl", "-sL", "-o", f, url], check=True)
for l in (224, 302, 304, 314, 316, 318, 268, 272, 306, 312, 220): get(f"https://archive.org/download/millersphotographic07franrich/page/n{l}_w1600.jpg", f"{W}/pg_{l}.jpg")
for l in (6, 251, 16, 20): get(f"https://archive.org/download/memoirsmilitary00wallgoog/page/n{l}_w1600.jpg", f"{W}/mem_{l}.jpg")
def frame(im, name, bright=1.0):
    im = im.convert("RGB"); w, h = im.size; a = w / h
    if a >= 1.62:   # wide: cover 16:9
        nw = int(h * 16 / 9) if a > 16 / 9 else w; nh = h if a > 16 / 9 else int(w * 9 / 16)
        x0 = (w - nw) // 2; y0 = (h - nh) // 2; im = im.crop((x0, y0, x0 + nw, y0 + nh)).resize((3840, 2160), Image.LANCZOS)
    else:           # pad on a blurred, darkened copy of itself
        bg = im.resize((3840, 2160), Image.LANCZOS).filter(ImageFilter.GaussianBlur(60)); bg = ImageEnhance.Brightness(bg).enhance(0.35)
        s = 2000 / h if h * 3840 / 2000 > w else 3600 / w
        s = min(2000 / h, 3600 / w); fg = im.resize((int(w * s), int(h * s)), Image.LANCZOS)
        bg.paste(fg, ((3840 - fg.width) // 2, (2160 - fg.height) // 2)); im = bg
    if bright != 1.0: im = ImageEnhance.Brightness(im).enhance(bright)
    im.save(f"{OUT}/{name}.jpg", quality=92)
def pg(l, x0, y0, x1, y1, name, src="pg"):
    im = Image.open(f"{W}/{src}_{l}.jpg"); w, h = im.size; frame(im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h))), name)
# Civil War (Photographic History of the Civil War, vol. 7, 1911)
pg(224, .03, .505, .97, .885, "let_staff"); pg(224, .50, .02, .99, .48, "let_text")
pg(302, .20, .50, .79, .80, "bearers"); pg(304, .01, .42, .98, .80, "amb57"); pg(314, .01, .035, .98, .51, "amb_front")
pg(316, .25, .03, .77, .40, "amb_types"); pg(316, .03, .48, .97, .88, "amb_shop"); pg(318, .0, .02, .97, .29, "amb_train")
pg(318, .0, .39, .97, .62, "amb_parked"); pg(318, .0, .68, .97, .92, "amb_citypt"); pg(268, .03, .60, .97, .87, "antietam_farm")
pg(272, .03, .50, .97, .91, "field_hosp"); pg(306, .0, .03, 1, .80, "corps_hosp"); pg(312, .0, .02, 1, .42, "red_rover"); pg(220, .0, .03, 1, .42, "hosp_barracks")
# Larrey
lp = Image.open(f"{W}/larrey.png"); w, h = lp.size
frame(lp, "larrey_pt"); frame(lp.crop((int(.15 * w), int(.0 * h), int(.85 * w), int(.55 * h))), "larrey_face"); frame(lp.crop((0, int(.40 * h), w, h)), "larrey_uni")
ey = Image.open(f"{W}/eylau_s.jpg"); w, h = ey.size
frame(ey.crop((0, 0, w, int(.46 * h))), "eylau_a"); frame(ey.crop((int(.25 * w), int(.08 * h), int(.75 * w), int(.46 * h))), "eylau_b")
m6 = Image.open(f"{W}/mem_6.jpg"); w, h = m6.size; frame(m6.crop((int(.05 * w), 0, int(.95 * w), int(.60 * h))), "memo_title")
m = Image.open(f"{W}/mem_251.jpg"); w, h = m.size; frame(m.crop((int(.15 * w), int(.0 * h), int(.95 * w), int(.50 * h))), "memo_fa"); frame(m.crop((int(.15 * w), int(.28 * h), int(.95 * w), int(.40 * h))), "memo_fa_line")
for l in (16, 20):
    m = Image.open(f"{W}/mem_{l}.jpg"); w, h = m.size; frame(m.crop((int(.1 * w), int(.05 * h), int(.95 * w), int(.5 * h))), f"memo_p{l}")
