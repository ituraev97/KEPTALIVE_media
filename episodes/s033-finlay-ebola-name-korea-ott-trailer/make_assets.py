#!/usr/bin/env python3
"""s033 assets -> /home/claude/clips: number cards card_s33_*, quote-card page pg_s33_name (typeset text of Breman et al. 2016, tagged QUOTED TEXT), composites k33_fin/k33_cng/k33_kor/k33_ott.
Sources downloaded to /home/claude/dl_s033/f/<id>.mp4 from archive.org/download/<id>/<id>.mp4 (see sources.md).  usage: make_assets.py [cards|clips]"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
CL = "/home/claude/clips"; DL = "/home/claude/dl_s033"; F = "/root/.fonts/"; TMP = DL + "/seg"
os.makedirs(TMP, exist_ok=True); os.makedirs(DL + "/cards", exist_ok=True)
def run(c): subprocess.run(["nice", "-n", "19"] + c, check=True)
def meta_add(name, entry):
    p = f"{CL}/clips.json"; m = json.load(open(p)) if os.path.exists(p) else {}; m[name] = entry; json.dump(m, open(p, "w"), indent=1)
NIGHT, GAUZE, SCRUB, MON, IOD, STEEL, PANEL = "#0A1214", "#EEF2EF", "#2BB3A3", "#6CF29A", "#F2B33D", "#8A9AA0", "#13242A"
W, H = 3840, 2160; CX = W // 2; COL = int(H * 9 / 16)
def font(n, s): return ImageFont.truetype(F + n, s)
def card(name, kicker, rows, foot):
    im = Image.new("RGB", (W, H), NIGHT); d = ImageDraw.Draw(im); d.rectangle([CX - COL // 2, 0, CX + COL // 2, H], fill=PANEL)
    tot = sum(int(sz * 1.02) for _, sz, _ in rows); y = 950 - tot // 2
    for txt, size, col in rows:
        fnt = font("SairaCondensed-ExtraBold.ttf", size)
        while d.textlength(txt, font=fnt) > COL - 90: size -= 4; fnt = font("SairaCondensed-ExtraBold.ttf", size)
        d.text((CX, y + size // 2), txt, font=fnt, fill=col, anchor="mm"); y += int(size * 1.02)
    d.rectangle([CX - 160, 1600, CX + 160, 1614], fill=SCRUB)
    for txt, yy, fn, sz, col in ((foot, 1690, "SourceSans3-SemiBold.ttf", 56, GAUZE), (kicker, 1790, "MartianMono-Medium.ttf", 40, STEEL)):
        fnt = font(fn, sz)
        while d.textlength(txt, font=fnt) > COL - 200: sz -= 2; fnt = font(fn, sz)
        d.text((CX, yy), txt, font=fnt, fill=col, anchor="mm")
    im.save(f"{DL}/cards/{name}.jpg", quality=94)
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", f"{DL}/cards/{name}.jpg", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
         "-filter_complex", "[0:v]scale=7680:-2,zoompan=z='1+0.0003*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=600:s=1920x1080:fps=30,format=yuv420p[v]",
         "-map", "[v]", "-map", "1:a", "-t", "20", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-c:a", "aac", f"{CL}/{name}.mp4"])
    meta_add(name, {"cuts": [], "card": 1})
def quote_page():
    """typeset quote of the Breman et al. paragraph (a rendering of the published text, labelled QUOTED TEXT), key phrases highlighted"""
    name = "pg_s33_name"; PW, PH = 1960, 2160
    pg = Image.new("RGB", (PW, PH), "#F1EBDD"); d = ImageDraw.Draw(pg)
    f = ImageFont.truetype(F + "SourceSans3-SemiBold.ttf", 78); fh = ImageFont.truetype(F + "MartianMono-Medium.ttf", 46)
    d.text((110, 150), "BREMAN ET AL., J INFECT DIS 2016;214(S3):S93-S101", font=fh, fill="#6B6454")
    d.text((110, 215), "QUOTED TEXT", font=fh, fill="#9A3B2E")
    text = ("The Ebola river is 250 km in length and part of the Congo River network, about 60 km from Yambuku and not in the area of the epidemic. "
            "During the 1976 field investigations, Karl Johnson, the International Commission scientific director, suggested the name “Ebola” virus to ensure that the Yambuku community was not stigmatized.")
    hl = ["about 60 km from Yambuku", "suggested the name", "was not stigmatized"]
    words = text.split(" "); lines = []; cur = ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) > PW - 220: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur); y = 380; LH = 112
    for ln in lines:
        d.text((110, y), ln, font=f, fill="#1C1A16"); y += LH
    # highlight phrases (multiply yellow)
    over = Image.new("RGB", pg.size, (255, 255, 255)); od = ImageDraw.Draw(over)
    y = 380
    for ln in lines:
        for ph in hl:
            i = ln.find(ph)
            if i >= 0:
                x0 = 110 + d.textlength(ln[:i], font=f); x1 = x0 + d.textlength(ph, font=f); od.rectangle([x0 - 6, y + 4, x1 + 6, y + LH - 8], fill=(255, 225, 60))
        y += LH
    from PIL import ImageChops
    pg = ImageChops.multiply(pg, over)
    fg = pg.resize((980, 1080), Image.LANCZOS)
    bg = pg.resize((1920, 2112)).crop((0, 200, 1920, 1280)).filter(ImageFilter.GaussianBlur(25)).point(lambda v: int(v * 0.35))
    bg.paste(fg, (470, 0)); bg = bg.resize((3840, 2160), Image.LANCZOS); bg.save(f"{DL}/cards/{name}.png")
    vf = "zoompan=z='min(zoom+0.0004,1.3)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=600:s=1920x1080:fps=30,format=yuv420p"
    out = f"{CL}/{name}.mp4"
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-loop", "1", "-i", f"{DL}/cards/{name}.png", "-vf", vf, "-frames:v", "600", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-t", "20", out])
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", out, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-c:v", "copy", "-c:a", "aac", "-shortest", out + ".a.mp4"]); os.replace(out + ".a.mp4", out)
    meta_add(name, {"cuts": [], "card": 1})
def cards():
    card("card_s33_1881", "HAVANA ACADEMY OF SCIENCES · 14 AUG 1881", [("1881", 340, MON), ("MET WITH SILENCE", 110, GAUZE)], "PBS American Experience timeline")
    card("card_s33_462", "HAVANA · YELLOW FEVER DEATHS", [("462 A YEAR", 200, MON), ("1890-1900 AVERAGE", 80, GAUZE), ("12 DEATHS", 200, IOD), ("JAN-FEB 1901", 80, GAUZE)], "James Lind Library (2016)")
    card("card_s33_zero", "HAVANA · SEPT 1901 - JULY 1902", [("0", 380, MON), ("YELLOW FEVER CASES", 90, GAUZE)], "PBS American Experience timeline")
    card("card_s33_ott", "2ND LT ELSIE OTT · JANUARY 1943", [("5 PATIENTS", 230, MON), ("~11,000 MILES", 170, MON), ("IN LESS THAN A WEEK", 80, GAUZE)], "Air Force Medical Service")
    card("card_s33_15k", "TUNISIA · BY 29 MAY 1943", [("15,000", 300, MON), ("PATIENTS FLOWN", 100, GAUZE), ("1 DIED IN FLIGHT", 110, IOD)], "Nanney, AAF Medical Services (1998), p.11")
    card("card_s33_46", "AN AIR FORCE ARTICLE · WWII", [("46", 340, IOD), ("DIED EN ROUTE", 100, GAUZE), ("OF 1,176,048 PATIENTS", 90, GAUZE)], "af.mil (courtesy Air Force Museum)")
    quote_page()
def N(crop, fr="framerate=fps=30"): return f"{crop},scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,setsar=1,{fr},format=yuv420p"
A8 = N("crop=720:405:0:38"); A3 = N("crop=720:405:0:38"); LC = N("crop=720:405:0:30")
NP = N("crop=640:270:0:0"); G = ",eq=contrast=1.5:brightness=-0.13:gamma=1.2,unsharp=5:5:1.3"
N90 = N("crop=560:315:40:10") .replace(",format=yuv420p", G + ",format=yuv420p"); N89 = N("crop=600:338:20:0").replace(",format=yuv420p", G + ",format=yuv420p")
def S(i, f, a, b): return (f"f/{i}.mp4", f, a, b)
COMP = {
 "k33_fin": [S("NPC-1474", NP, 415, 422), S("111-adc-3999", A3, 160, 168), S("NPC-1474", NP, 428, 436), S("111-adc-3999", A3, 210, 218), S("NPC-1474", NP, 440, 446), S("111-adc-3999", A3, 255, 263)],
 "k33_cng": [S("111-lc-44268", LC, a, b) for a, b in [(20, 27), (50, 56), (80, 87), (92, 98), (108, 114), (130, 136), (230, 236), (340, 346)]],
 "k33_kor": [S("111-adc-8761", A8, 20, 26), S("111-adc-8744", A8, 10, 18), S("111-adc-8761", A8, 80, 86), S("111-adc-8744", A8, 50, 56), S("111-adc-8761", A8, 98, 105), S("111-adc-8744", A8, 160, 166), S("111-adc-8761", A8, 140, 147), S("111-adc-8761", A8, 250, 256)],
 "k33_ott": [S("NPC-90", N90, 0, 6), S("NPC-8943", N89, 170, 176), S("NPC-90", N90, 10, 16), S("NPC-90", N90, 50, 56), S("NPC-90", N90, 60, 66), S("NPC-8943", N89, 230, 236), S("NPC-90", N90, 40, 46), S("NPC-90", N90, 80, 86)],
}
def clips(only=None):
    for name, wins in COMP.items():
        if only and name not in only: continue
        parts = []; t = 0.0; cuts = []
        for src, vf, a, b in wins:
            o = f"{TMP}/{name}_{len(parts)}.mp4"
            run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(a), "-i", f"{DL}/{src}", "-t", f"{b - a:.3f}", "-vf", vf, "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", o])
            parts.append(o); t += b - a; cuts.append(round(t, 2))
        lst = f"{TMP}/{name}.txt"; open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
        run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest", "-c:v", "copy", "-c:a", "aac", "-b:a", "64k", f"{CL}/{name}.mp4"])
        meta_add(name, {"cuts": cuts[:-1]}); print("made", name, round(t, 1), cuts, flush=True)
if __name__ == "__main__":
    a = sys.argv[1:] or ["cards", "clips"]
    if "cards" in a: cards()
    if "clips" in a: clips()
