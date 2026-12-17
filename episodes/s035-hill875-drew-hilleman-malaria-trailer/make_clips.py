#!/usr/bin/env python3
"""s035 assets -> /home/claude/clips. Cards card_s35_*, timeline tl_s35_flu, text page pg_s35_adb, composites k35_hill / k35_blood / k35_flu / k35_mal.
Sources in /home/claude/dl_s035/f/ (downloaded from archive.org):
  LC-53066.mp4 (173d Airborne, Hill 875, 22 Nov 1967)            -> k35_hill
  111-adc-8648.mp4, 111-adc-8647.mp4 (Blood bank story, Tokyo 1950) -> k35_blood
  arc2569858.ogv (Army Medical Research, undated)                -> k35_flu
  navy_malaria.mp4 (Medicine in Action no.1, Navy 1944), NPC-1310.mp4 (Lae 1943) -> k35_mal
usage: make_clips.py [cards|pages|clips] [composite names]; run niced in the background, never two at once."""
import json, os, subprocess, sys, textwrap
from PIL import Image, ImageDraw, ImageFont
CL = "/home/claude/clips"; DL = "/home/claude/dl_s035"; F = "/root/.fonts/"; TMP = DL + "/seg"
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
    im.save(f"{DL}/cards/{name}.jpg", quality=94); push(name, f"{DL}/cards/{name}.jpg")
def push(name, jpg):
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", jpg, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
         "-filter_complex", "[0:v]scale=7680:-2,zoompan=z='1+0.0003*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=600:s=1920x1080:fps=30,format=yuv420p[v]",
         "-map", "[v]", "-map", "1:a", "-t", "20", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-c:a", "aac", f"{CL}/{name}.mp4"])
    meta_add(name, {"cuts": [], "card": 1})
def cards():
    card("card_s35_60", "DAK TO · HILL 875 · NOV 1967", [("60 HOURS", 300, MON), ("ONLY A FEW AIRCRAFT", 90, GAUZE), ("COULD REACH THE HILL", 90, IOD)], "Army CMH, Dust Off (1982), pp.60-61")
    card("card_s35_14556", "BLOOD FOR BRITAIN · 1940 TO JAN 1941", [("14,556", 340, MON), ("BLOOD DONATIONS", 100, GAUZE)], "NLM, Profiles in Science (C. R. Drew)")
    card("card_s35_5000", "BLOOD FOR BRITAIN · SHIPPED TO ENGLAND", [("5,000+ L", 300, MON), ("OF PLASMA SOLUTION", 90, GAUZE)], "NLM, Profiles in Science (C. R. Drew)")
    card("card_s35_40m", "ARMY MUSEUM ESTIMATE · SEPT 1957", [("40 MILLION", 280, MON), ("DOSES (ESTIMATED)", 100, GAUZE), ("AVAILABLE IN THE U.S.", 80, IOD)], "Natl. Museum of Health and Medicine")
    card("card_s35_quote", "AS REPORTED BY NMHM (ARMY MUSEUM)", [("'THIS IS THE", 170, GAUZE), ("PANDEMIC.", 210, MON), ("IT'S HERE.'", 170, GAUZE), ("MAURICE HILLEMAN, 1957", 70, IOD)], "Natl. Museum of Health and Medicine, 2022")
    card("tl_s35_flu", "ASIAN FLU, H2N2 · CDC + ARMY MUSEUM", [("FEB 1957 EMERGES, EAST ASIA", 76, GAUZE), ("APR 1957 FIRST REPORTED, HONG KONG", 66, GAUZE), ("SUMMER 1957 U.S. COASTAL CITIES", 66, GAUZE), ("SEPT 1957: 40M DOSES (EST.)", 76, MON)], "CDC; Natl. Museum of Health and Medicine")
    card("card_s35_2496", "AUSTRALIAN ARMY · EARLY PAPUAN CAMPAIGN TO NOV 1944", [("2,496 TO 26", 260, MON), ("MALARIA, PER 1,000 A YEAR", 80, GAUZE), ("ANNUALISED · AS HIGH AS", 70, IOD)], "Australian Dictionary of Biography")
def pages():
    im = Image.new("RGB", (W, H), NIGHT); d = ImageDraw.Draw(im); d.rectangle([CX - COL // 2, 0, CX + COL // 2, H], fill="#EEF2EF")
    y = 520
    def para(txt, fn, sz, col, gap):
        nonlocal y
        f = font(fn, sz); lines = []
        for ln in textwrap.wrap(txt, 15 if sz > 80 else (26 if sz > 60 else 34)):
            lines.append(ln)
        for ln in lines: d.text((CX - COL // 2 + 70, y), ln, font=f, fill=col); y += int(sz * 1.25)
        y += gap
    para("AUSTRALIAN DICTIONARY OF BIOGRAPHY", "MartianMono-Medium.ttf", 44, "#8A9AA0", 10)
    para("Fairley, Sir Neil Hamilton (1891-1966)", "SairaCondensed-ExtraBold.ttf", 100, "#0A1214", 40)
    para("\"...several hundred volunteers ... without a single death\"", "SourceSans3-SemiBold.ttf", 76, "#13242A", 40)
    para("\"...the malaria rate had been as high as 2496 per thousand per annum, it fell to 740 per thousand in December 1943 and to 26 per thousand by November 1944\"", "SourceSans3-SemiBold.ttf", 76, "#13242A", 0)
    out = f"{DL}/cards/pg_s35_adb.jpg"; im.save(out, quality=94); push("pg_s35_adb", out)
def N(crop, fr="framerate=fps=30"): return f"{crop},scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,setsar=1,{fr},format=yuv420p"
NORM = N("crop=iw:ih:0:0")
TC = N("crop=iw:ih*0.86:0:0")                                   # NPC-1310: burned-in timecode at the bottom
F60 = N("fps=24,scale=656:480,setsar=1,crop=iw:ih:0:0", "framerate=fps=30")  # NARA ADC 60p bobbed film: pick 24, blend to 30
def S(f, a, vf=NORM, d=8): return (f"f/{f}", vf, a, a + d)
COMP = {
 "k35_hill": [S("LC-53066.mp4", a) for a in (720, 736, 776, 560, 976, 1000)],
 "k35_blood": [S("111-adc-8648.mp4", 13.5, F60), S("111-adc-8648.mp4", 162.5, F60), S("111-adc-8648.mp4", 209, F60), S("111-adc-8648.mp4", 240, F60), S("111-adc-8647.mp4", 210, F60)],   # contact-sheet checked at 2-3 s steps 2026-12-17: sign 13-21, centrifuge 161-169, technicians; AVOID 5-11 slate/black, 27-63 + 120-140 bottles
 "k35_flu": [S("arc2569858.ogv", a) for a in (746, 755, 763, 800, 788)],   # lab+turntable, plate counter, electron microscope, aerial institute x2; AVOID presenter, 30-120 paintings, 240-290 test subjects, 330+ patients, mosquito board ~1530
 "k35_mal": [S("NPC-1310.mp4", 45, TC), S("navy_malaria.mp4", 81), S("navy_malaria.mp4", 190), S("navy_malaria.mp4", 392), S("NPC-1310.mp4", 300, TC), S("NPC-1310.mp4", 180, TC)],   # bay, mosquito macro 81-86, map 190-208, Seabee spraying raft 392-400, landing craft, jetty; AVOID 61-79 + 105-120 children, 87-91 blood-sample hands, 160 beds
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
    a = sys.argv[1:] or ["cards", "pages", "clips"]
    if "cards" in a: cards()
    if "pages" in a: pages()
    if "clips" in a: clips([x for x in a if x.startswith("k35_")] or None)
