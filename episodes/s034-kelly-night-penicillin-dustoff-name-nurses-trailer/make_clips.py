#!/usr/bin/env python3
"""s034 assets -> /home/claude/clips (SPEC ONLY, NOT RUN in the s034 research run: build agent runs it after the owner's go, with nice -n 19, in the background).
Cards card_s34_* (number cards, same look as s033 card()), page crops pg_s34_p25/p29/p30 (Dust Off page images, archive.org leaves n36/n40/n41 = printed 25/29/30, +11),
timeline cards tl_s34_pby / tl_s34_lb, composites k34_kel / k34_pen / k34_name / k34_nur.
Sources downloaded to /home/claude/dl_s034/f/<id>.mp4 :
  gov.archives.arc.2569820_512kb.mp4 (Big Picture: U.S. Army Advisor in Vietnam, 1683 s, CC0)   -> k34_kel
  111-adc-2684.mp4 (55th General Hospital, Great Malvern, England, Oct 1944, 519 s, NARA)       -> k34_pen
  LC-51874.mp4 (11th Armored Cavalry Regiment, 1967, 1144 s, PD mark)                          -> k34_name
  111-adc-2176.mp4 (Action around Filipino University, Manila, 21 Feb 1945, 563 s, NARA)       -> k34_nur
  111-adc-3334.mp4 (Rice line in Manila, 5 Feb 1945, 565 s, NARA)                              -> k34_nur
Window plan = contact-sheet-checked at 10-20 s steps (stamps = source seconds); re-verify each window with fine sheets + motion_check at build (RUNBOOK Lessons 3, 6, 11).
usage: make_clips.py [cards|pages|clips]"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
CL = "/home/claude/clips"; DL = "/home/claude/dl_s034"; F = "/root/.fonts/"; TMP = DL + "/seg"
os.makedirs(TMP, exist_ok=True); os.makedirs(DL + "/cards", exist_ok=True); os.makedirs(DL + "/img", exist_ok=True)
def run(c): subprocess.run(["nice", "-n", "19"] + c, check=True)
def meta_add(name, entry):
    p = f"{CL}/clips.json"; m = json.load(open(p)) if os.path.exists(p) else {}; m[name] = entry; json.dump(m, open(p, "w"), indent=1)
NIGHT, GAUZE, SCRUB, MON, IOD, STEEL, PANEL = "#0A1214", "#EEF2EF", "#2BB3A3", "#6CF29A", "#F2B33D", "#8A9AA0", "#13242A"
W, H = 3840, 2160; CX = W // 2; COL = int(H * 9 / 16)
def font(n, s): return ImageFont.truetype(F + n, s)
def card(name, kicker, rows, foot):   # identical to s033 make_assets.card()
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
def push(name, jpg):   # 20 s push-in of a still, same recipe as s033
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", jpg, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
         "-filter_complex", "[0:v]scale=7680:-2,zoompan=z='1+0.0003*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=600:s=1920x1080:fps=30,format=yuv420p[v]",
         "-map", "[v]", "-map", "1:a", "-t", "20", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-c:a", "aac", f"{CL}/{name}.mp4"])
    meta_add(name, {"cuts": [], "card": 1})
def cards():
    card("card_s34_720", "MAJ. CHARLES KELLY · SOC TRANG · 1964", [("720 KM", 300, MON), ("NIGHT CIRCUIT, DELTA", 90, GAUZE), ("74 HOURS IN MARCH", 110, IOD)], "Army CMH, Dust Off (1982), p.35")
    card("card_s34_patrol", "OXFORD · 1941 · 'P PATROL'", [("URINE", 220, MON), ("BY BICYCLE", 200, MON), ("BACK TO THE LAB", 80, GAUZE)], "Museum of the History of Science, Oxford")
    card("card_s34_2000", "OXFORD · EARLY PENICILLIN", [("2,000 L", 300, MON), ("OF CULTURE FLUID", 90, GAUZE), ("FOR ONE CASE OF SEPSIS", 90, IOD)], "Museum of the History of Science, Oxford")
    card("card_s34_197", "10 SEPT 1963 · THE DELTA", [("197", 400, MON), ("VIETNAMESE EVACUATED", 90, GAUZE), ("IN ONE DAY", 100, IOD)], "Army CMH, Dust Off (1982), p.30")
    card("card_s34_77", "AMERICAN MILITARY NURSES · PHILIPPINES", [("ALL 77", 340, MON), ("SURVIVED CAPTIVITY", 100, GAUZE)], "National WWII Museum count (Army + Navy)")
    card("tl_s34_pby", "29 APRIL 1942 · CORREGIDOR", [("2 PBYS", 260, MON), ("20 NURSES IN ALL", 120, GAUZE), ("1 REACHED AUSTRALIA", 100, IOD)], "Army CMH; Parameters 22(1), 1992")
    card("tl_s34_lb", "23 FEB 1945 · LOS BANOS", [("'DO YOU HAVE", 150, GAUZE), ("ANY FOOD?'", 190, MON), ("NAVY NURSE MARGARET NASH", 70, IOD)], "Navy NHHC")
LEAF = {"pg_s34_p25": (36, (0.00, 0.31, 1.00, 0.46)),   # printed p.25: 'By the end of June ... twelve American and fourteen ARVN personnel' paragraph (fractions of page: x0,y0,x1,y1 - adjust to the image at build)
        "pg_s34_p29": (40, (0.00, 0.80, 1.00, 0.96)),   # p.29 bottom: 'For the past year ... Army 12345 ...'
        "pg_s34_p30": (41, (0.00, 0.05, 1.00, 0.25))}   # p.30 top: 'Signal Operations Instructions book ... Dust Off'
def pages():
    for name, (leaf, (a, b, c, d)) in LEAF.items():
        src = f"{DL}/img/n{leaf}.jpg"
        if not os.path.exists(src): run(["curl", "-sL", "-o", src, f"https://archive.org/download/dustoffarmyaerom00dorl_0/page/n{leaf}.jpg"])
        im = Image.open(src).convert("RGB"); w, h = im.size
        cr = im.crop((int(a * w), int(b * h), int(c * w), int(d * h)))
        fg_h = 1080; fg = cr.resize((int(cr.width * fg_h / cr.height * 0.6), int(fg_h * 0.6)))
        pg = Image.new("RGB", (3840, 2160), NIGHT); pg.paste(fg.resize((fg.width * 2, fg.height * 2)), ((3840 - fg.width * 2) // 2, 500))
        out = f"{DL}/cards/{name}.jpg"; pg.save(out, quality=94); push(name, out)   # tag 'BOOK PAGE · ARMY CMH' is drawn by the HUD label
def N(crop, fr="framerate=fps=30"): return f"{crop},scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,setsar=1,{fr},format=yuv420p"
ID = N("crop=iw:ih:0:0")   # crops to be set per source after reading its size at build (NARA ADC files: top ~ 8 % carries no timecode; check)
def S(f, a, b): return (f"f/{f}.mp4", ID, a, b)
COMP = {
 "k34_kel": [S("gov.archives.arc.2569820_512kb", a, a + 8) for a in (0, 572, 720, 726, 1058)],   # FACT-CHECK s034: old 56/218/1334 = face close-ups / binoculars / crouching men beside a stretcher; replaced by H-21 (0, 572), river patrol boat (720, 726), river at dusk (1058); re-check with fine sheets
 "k34_pen": [S("111-adc-2684", a, a + 7) for a in (10, 30, 50, 220, 240)],   # FACT-CHECK s034: 180 (open ambulance rear, stretcher racks) dropped; avoid 100-200, 270 slate
 "k34_pen2": [S("111-adc-2684", a, a + 7) for a in (334, 344, 360, 472, 480, 490)],   # s034 s2 variety fix: PT drills + march (no ground-fighting 400-440, no 100-200)
 "k34_name": [S("LC-51874", a, a + 7) for a in (19, 78, 104, 117, 128)],            # FACT-CHECK s034: hand-written "Sept 67" slate runs to ~18 s, so start at 19; avoid slate at 143, civilians/MEDCAP from ~160
 "k34_nur": [S("111-adc-3334", 10, 17), S("111-adc-2176", 210, 217), S("111-adc-3334", 30, 37), S("111-adc-2176", 310, 317), S("111-adc-3334", 80, 86)],  # 3334: wide queues only, never past 120; 2176: ruins, no interiors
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
    if "clips" in a: clips()
