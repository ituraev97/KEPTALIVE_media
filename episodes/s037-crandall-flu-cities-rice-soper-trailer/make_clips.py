#!/usr/bin/env python3
"""s037 assets -> /home/claude/clips. Cards card_s37_*, pages pg_s37_rice / pg_s37_bobay, composites k37_ia / k37_flu / k37_med.
s4 (trailer) reuses the EP 26 composite k26_naples (already built in /home/claude/clips by episodes/026-*/make_clips.py): windows 460-467, 508-513, 524-532, 564-573, 604-607 s of that composite
 = source windows NPC-4931 340-500 / NPC-4934 150-260 / NPC-4935 150-300 that EP 26's lines/card backgrounds do NOT use (EP 26 lines use composite 0-286 s, card bgs 286-~330 s). Check k26_offsets.json again at build time.
Sources in /home/claude/dl037/ (archive.org; review copies + contact sheets already made in /home/claude/w37):
  ft.mp4  = gov.archives.arc.2569862 'Big Picture: The New First Team' (NARA 111-TV-676, CC0, 320x240 29.97p colour, 1,711 s)      -> k37_ia, k37_med (other windows)
  d5.mp4  = gov.dod.dimoc.27005 'Staff Film Report 66-48A' (DoD PIN 27005, 1966, CC0, 320x240 colour, 1,420 s)                    -> k37_med
  lib4.mp4= loc-film-mp76000040 'President Wilson arrives in New York to lead fourth Liberty Loan parade' (LoC, 1918, PD mark, 1440x1080 24p, 161 s) -> k37_flu
  p49.jpg = https://archive.org/download/dustoffarmyaerom00dorl_0/page/n60_w1600.jpg (Dust Off printed p.49 = leaf n60; 2598x4361)
usage: make_clips.py [download|cards|pages|clips] [composite names]; run niced in the background, never two at once.
NOT RUN by the research run (instruction: no composite build before the independent fact-check)."""
import json, os, subprocess, sys, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
CL = "/home/claude/clips"; DL = "/home/claude/dl037"; F = "/root/.fonts/"; TMP = DL + "/seg"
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
    # s1 (CMOHS citation + army.mil MoH page)
    card("card_s37_22", "IA DRANG VALLEY · 14 NOV 1965 · MEDAL OF HONOR CITATION", [("22", 420, MON), ("FLIGHTS IN ONE DAY", 100, GAUZE), ("MOST UNDER FIRE · UNARMED HELICOPTER", 66, IOD)], "Bruce Crandall · CMOHS citation")
    card("card_s37_70", "ARMY.MIL · CRANDALL + FREEMAN · 14 NOV 1965", [("ABOUT 70", 300, MON), ("WOUNDED EVACUATED", 90, GAUZE), ("MEDAL OF HONOR, 2007", 80, IOD)], "U.S. Army (army.mil)")
    # s2 (PNAS 2007, Hatchett/Mecher/Lipsitch)
    card("card_s37_257", "PEAK WEEKLY ESTIMATED EXCESS PNEUMONIA + FLU DEATHS · PER 100,000", [("257 vs 31", 300, MON), ("PHILADELPHIA vs ST. LOUIS", 80, GAUZE), ("ST. LOUIS: PEAK WHILE MEASURES IN PLACE", 62, IOD)], "Hatchett et al., PNAS 2007")
    card("card_s37_dates", "PHILADELPHIA: PARADE ALLOWED, THEN CLOSURES · 1918", [("SEP 28 TO OCT 3", 190, MON), ("PARADE SEP 28 · CLOSURES OCT 3", 66, GAUZE), ("ST. LOUIS: CASES OCT 5, ACTED OCT 7", 62, IOD)], "Hatchett et al., PNAS 2007")
    card("card_s37_719", "ESTIMATED EXCESS PNEUMONIA + FLU DEATHS · SEP 8 - DEC 28 1918 · PER 100,000", [("719 vs 347", 280, MON), ("PHILADELPHIA vs ST. LOUIS", 80, GAUZE), ("CUMULATIVE: GAP SMALLER OVER 16 WEEKS", 62, IOD)], "Hatchett et al., PNAS 2007")
    # s4 (EP 26 rows; AJH 1947 Table 4 + text, NLM feature)
    card("card_s37_72622", "NAPLES · MONDAY 10 JAN 1944 · TYPHUS TEAMS", [("72,622", 330, MON), ("DUSTINGS IN ONE DAY", 90, GAUZE), ("APPLICATIONS OF POWDER, NOT PEOPLE", 62, IOD)], "Soper et al., Am. J. Hygiene (1947)")
    card("card_s37_700", "NAPLES · DEC 15 1943 TO JAN 10 1944 · 26 DAYS", [("700 TO 72,622", 200, MON), ("DUSTINGS PER DAY", 90, GAUZE), ("FIRST DAY: TRAIN PASSENGERS", 70, IOD)], "Soper et al., Am. J. Hygiene (1947)")
    card("card_s37_soper", "NLM PROFILES IN SCIENCE · FRED L. SOPER PAPERS", [("FRED SOPER", 200, MON), ("ROCKEFELLER FOUNDATION TYPHUS TEAM", 66, GAUZE), ("6 WEEKS IN HOSPITAL WITH TYPHUS (NLM)", 62, IOD)], "U.S.A. Typhus Commission")
    card("card_s37_3m", "NAPLES AND SURROUNDING TOWNS · DEC 15 1943 - MAY 31 1944", [("3,000,000+", 260, MON), ("DUSTINGS IN AND AROUND NAPLES", 80, GAUZE), ("FUORIGROTTA: 'CANNOT PROVE' DUSTING WHOLLY RESPONSIBLE", 52, IOD)], "Soper et al., Am. J. Hygiene (1947)")
def pages():
    # Dust Off printed p.49 (leaf n60, 2598x4361): rows from tesseract (research run, 2026-12-19): Rice paragraph y 1035-1860 ; Bobay quote y 1867-2274
    src = f"{DL}/p49.jpg"
    for name, y0, y1 in (("pg_s37_rice", 1035, 1860), ("pg_s37_bobay", 1867, 2274)):
        page = Image.open(src).convert("RGB")
        hl = Image.new("RGB", page.size, (255, 225, 60)); mask = Image.new("L", page.size, 0); ImageDraw.Draw(mask).rectangle([150, y0 - 12, page.width - 130, y1 + 12], fill=255)
        page = Image.composite(ImageChops.multiply(page, hl), page, mask)
        yc = (y0 + y1) // 2; Hh = 2806; top = max(0, min(page.height - Hh, yc - Hh // 2))
        fg = page.crop((0, top, page.width, top + Hh)).resize((980, 1080), Image.LANCZOS)
        bg = page.resize((1920, int(page.height * 1920 / page.width))).crop((0, 200, 1920, 1280)).filter(ImageFilter.GaussianBlur(25)).point(lambda v: int(v * 0.35))
        bg.paste(fg, (470, 0)); bg = bg.resize((3840, 2160), Image.LANCZOS); out = f"{DL}/cards/{name}.jpg"; bg.save(out, quality=94); push(name, out)
def N(crop, fr="framerate=fps=30"): return f"{crop},scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,setsar=1,{fr},format=yuv420p"
SD = N("crop=iw:ih:0:0")                       # 4:3 320x240 -> cover crop (soft: upscaled 4x; chipped ILLUSTRATIVE)
LIB = N("crop=iw:ih:0:0", "fps=30")             # 1440x1080 24p (blend not needed for a parade; use framerate=fps=30 if motion_check reports REPEAT)
def S(f, a, vf=SD, d=8): return (f, vf, a, a + d)
# Windows chosen on contact sheets (2026-12-19). stamps = source seconds; re-verify frame by frame at build (src_cuts.py / motion_check).
COMP = {
 # ft.mp4 'Big Picture: The New First Team' (colour, 1st Cav airmobile; stamps 3-s sheets viewed): 1414-1446 Hueys landing/at the LZ in a grass field, soldiers deplaning (NOT 1404-1410 door gun, NOT 1448-1460 soldiers in paddy, 1512 man on ground, 1620 litter team)
 #   1660-1676 Hueys landing in dust (fort training-type exercise: chip says nothing about place). 6 windows x 8 s = 48 s
 "k37_ia": [S("ft.mp4", 1414), S("ft.mp4", 1422), S("ft.mp4", 1430), S("ft.mp4", 1438, SD, 8), S("ft.mp4", 1660), S("ft.mp4", 1668)],
 # k37_med: AVOID armed/door-gun shots (the line says 'unarmed'): ft 1294-1302 (1st Cav patch, men leaving a landing ship), 1328-1336 (Chinook loading troops), 1360-1368 (Chinook, troops crossing a field); d5.mp4 (Staff Film Report 66-48A, Oct-Nov 1966) 145-153 Huey landing in a field, 250-258 Huey at a pad. NOT 175-185 (guns on skids), 200-215 (door gunner), 265 (armed Huey)
 "k37_med": [S("ft.mp4", 1294), S("d5.mp4", 145), S("ft.mp4", 1328), S("d5.mp4", 250), S("ft.mp4", 1360)],
 # lib4.mp4 (Hearst-Pathe, Fourth Liberty Loan parade NYC 1918): 62-76 Fifth Avenue 'canyon of flags', 78-92 troops marching + crowd, 108-124 crowd of men in hats. AVOID intertitles (0-18, 55-61, 95-104, 135-145), Wilson's car 20-52 (face close-ups)
 "k37_flu": [S("lib4.mp4", 62, LIB, 14), S("lib4.mp4", 78, LIB, 14), S("lib4.mp4", 108, LIB, 16)],
}
SRC = {"ft.mp4": "https://archive.org/download/gov.archives.arc.2569862/gov.archives.arc.2569862_512kb.mp4",
       "d5.mp4": "https://archive.org/download/gov.dod.dimoc.27005/gov.dod.dimoc.27005_512kb.mp4",
       "lib4.mp4": "https://archive.org/download/loc-film-mp76000040-president-wilson-arrives-in-new-york-to-lead-fourth-liberty-/00012970.mp4",
       "p49.jpg": "https://archive.org/download/dustoffarmyaerom00dorl_0/page/n60_w1600.jpg"}
def download():
    for n, u in SRC.items():
        if not os.path.exists(f"{DL}/{n}"): subprocess.run(["nice", "-n", "19", "curl", "-sL", "-o", f"{DL}/{n}", u], check=True)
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
    a = sys.argv[1:] or ["download", "cards", "pages", "clips"]
    if "download" in a: download()
    if "cards" in a: cards()
    if "pages" in a: pages()
    if "clips" in a: clips([x for x in a if x.startswith("k37_")] or None)
