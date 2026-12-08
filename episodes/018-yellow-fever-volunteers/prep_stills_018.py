#!/usr/bin/env python3
"""Crops the Kelly 1906 plates (PD) of paper margins/captions and pads each onto a 3840x2160 blurred, darkened copy of itself (RUNBOOK lesson 14)."""
from PIL import Image, ImageFilter, ImageEnhance
import sys
SRC="/home/claude/dl018/stills/kelly1906_%s.jpg"; OUT="/home/claude/dl018/prep/%s.jpg"
BOX={ # fractions x0,y0,x1,y1 of the plate
 "finlay":(0.14,0.12,0.92,0.78),"carroll":(0.04,0.15,0.88,0.86),"lazear":(0.03,0.07,0.94,0.74),
 "reed1882":(0.03,0.12,0.89,0.64),"reed1901":(0.05,0.06,0.88,0.58),"reed_bust":(0.05,0.075,0.88,0.73),
 "agramonte":(0.06,0.11,0.93,0.69),"camplazear_field":(0.04,0.29,0.90,0.54),"camplazear_building":(0.04,0.20,0.86,0.51)}
for n,(a,b,c,d) in BOX.items():
    im=Image.open(SRC%n).convert("RGB"); W,H=im.size
    p=im.crop((int(a*W),int(b*H),int(c*W),int(d*H)))
    bg=p.resize((480,270)) if False else p
    s=max(3840/p.width,2160/p.height); bg=p.resize((int(p.width*s),int(p.height*s)),Image.BILINEAR)
    l=(bg.width-3840)//2; t=(bg.height-2160)//2; bg=bg.crop((l,t,l+3840,t+2160)).filter(ImageFilter.GaussianBlur(40))
    bg=ImageEnhance.Brightness(bg).enhance(0.45)
    f=min(3500/p.width,2000/p.height); fg=p.resize((int(p.width*f),int(p.height*f)),Image.LANCZOS)
    bg.paste(fg,((3840-fg.width)//2,(2160-fg.height)//2)); bg.save(OUT%n,quality=93); print(n,fg.size)
