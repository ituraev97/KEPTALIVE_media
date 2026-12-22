#!/usr/bin/env python3
"""s039 assets (built 2026-12-22 on the s038 pattern). Cards card_s39_*, pages pg_s39_p111/p112 (Dust Off, leaves n122/n123, OCR-verified), composites k39_pen / k39_fujii / k39_okin / k39_pan -> /home/claude/clips.
Sources in /home/claude/dl039 (archive.org, PD marks): ADC-1589a (Army medics 1944), ADC-1589 (Medical Story, New Caledonia, undated), gov.dod.dimoc.30205 ('Screaming Eagles in Vietnam', 320x240), NPC-1533b (C-47 loading, burned-in RTC at the bottom: cropped), ADC-4473b (Mindanao 1945);
k39_pan = /home/claude/clips/src/LOC-FIN19.mp4 (LOC 'Panama Canal: Scenes of the Finished Canal', 1919) from spans NOT used by EP 28 (028 used 20-70, 76-170, 178-190, 218-232, 256-270, 636-700).
Windows verified on contact sheets + scene cuts 2026-12-22 (no litter close-ups, no blood, no title cards/maps). Never run twice at once; run with nice."""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
CL = "/home/claude/clips"; DL = "/home/claude/dl039"; TMP = DL + "/seg"
os.makedirs(TMP, exist_ok=True); os.makedirs(DL + "/cards", exist_ok=True)
F = "/root/.fonts/"
def run(c): subprocess.run(["nice", "-n", "19"] + c, check=True)
def meta_add(name, entry):
    p = f"{CL}/clips.json"; m = json.load(open(p)) if os.path.exists(p) else {}; m[name] = entry; json.dump(m, open(p + ".tmp", "w"), indent=1); os.replace(p + ".tmp", p)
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
CARDS = {
 "card_s39_4to40": ("PENICILLIN · ENGLISH MOLD vs PEORIA · BY CHRISTMAS 1941", [("ABOUT 4 TO 40", 300), ("UNITS PER ML · A SCIENTIST'S RECOLLECTION", 70), ("NOT A DOSE", 56)], "UW-Madison CALS news (K. Raper oral history)"),
 "card_s39_900": ("CANTALOUPE STRAIN, THEN THREE STEPS", [("100 · 250 · 500 · 900", 200), ("ABOUT, UNITS PER ML", 80), ("NATIVE · SELECTED · X-RAY · UV (UW-MADISON)", 52)], "USDA ARS Peoria; UW-Madison CALS news"),
 "card_s39_price": ("PENICILLIN PRICE PER DOSE · USDA", [("$20 TO $0.55", 240), ("JULY 1943 TO THREE YEARS LATER", 70), ("USDA ARS, PEORIA", 56)], "USDA Agricultural Research Service"),
 "card_s39_17h": ("FIRE BASE RANGER NORTH · LAOS · FEB 1971", [("17 HOURS", 300), ("ONE RADIO · CALL SIGN PAPA WHISKEY", 70), ("ARMY CMH, DUST OFF, P.111-112", 56)], "Dorland and Nanney, Dust Off (1982)"),
 "card_s39_122": ("ARMY HISTORY OF DUST OFF · P.112", [("122 RANGERS", 260), ("'HE HAD HELPED SAVE 122 RANGERS'", 70), ("100 HOURS AFTER HE WAS WOUNDED, BY THE BOOK'S CLOCK", 52)], "Dorland and Nanney, Dust Off (1982)"),
 "card_s39_45min": ("FIRST VRE-1 PLANE AT YONTAN · OKINAWA 1945", [("45 MIN", 300), ("32 LITTERS LOADED FOR GUAM", 80), ("SEVEN DAYS AFTER THE LANDINGS", 56)], "Navy NHHC, Battlefield Lifeline"),
 "card_s39_route": ("OKINAWA TO GUAM · NAVY HISTORY (NHHC)", [("1,200+ MILES", 250), ("12 FLIGHTS IN ONE DAY AT THE JUNE PEAK", 70), ("33 PLANES · 54 PILOTS", 56)], "Navy NHHC, Battlefield Lifeline"),
 "card_s39_62": ("PANAMA · JUNE 1905", [("62 CASES", 330), ("YELLOW FEVER · ONE MONTH", 80), ("ONE PHYSICIAN'S COUNT, QUOTED IN 1947", 56)], "Newcomen Society address, 1947"),
 "card_s39_gorgas": ("EP 28 · WAR MEDICINE", [("WILLIAM GORGAS", 200), ("ACCOUNTS DIFFER ON WHO TRIED TO REMOVE HIM", 60), ("FULL STORY ON THE CHANNEL", 56)], "KEPT ALIVE"),
}
PAGES = {  # name: (leaf, highlighted text rows in the 2598x4361 page image, OCR rows)
 "pg_s39_p111": ("n122", [(1033, 1200), (1704, 1870)]),   # printed p.111: mortar round, ship crashed; Fujii shrapnel in back and left shoulder
 "pg_s39_p112": ("n123", [(2302, 2552)])}   # printed p.112: 'Finally, at 1600 on 22 February, 100 hours after he was wounded ... He had helped save 122 Rangers'

def cards_():
    for name, (kicker, rows, foot) in CARDS.items():
        rows2 = [(t, s, ("#6CF29A", "#EEF2EF", "#F2B33D")[min(i, 2)]) for i, (t, s) in enumerate(rows)]
        card(name, kicker, rows2, foot)
def pages():
    os.makedirs(DL + "/pg", exist_ok=True)
    for name, (leaf, ranges) in PAGES.items():
        if not os.path.exists(f"{DL}/pg/{leaf}.jpg"): subprocess.run(["curl", "-sL", "-o", f"{DL}/pg/{leaf}.jpg", f"https://archive.org/download/dustoffarmyaerom00dorl_0/page/{leaf}_w1600.jpg"], check=True)
        page = Image.open(f"{DL}/pg/{leaf}.jpg").convert("RGB")
        hl = Image.new("RGB", page.size, (255, 225, 60)); mask = Image.new("L", page.size, 0)
        for y0, y1 in ranges: ImageDraw.Draw(mask).rectangle([150, y0 - 12, page.width - 130, y1 + 12], fill=255)
        page = Image.composite(ImageChops.multiply(page, hl), page, mask)
        yc = (ranges[0][0] + ranges[-1][1]) // 2; Hh = 2806; top = max(0, min(page.height - Hh, yc - Hh // 2))
        fg = page.crop((0, top, page.width, top + Hh)).resize((980, 1080), Image.LANCZOS)
        bg = page.resize((1920, int(page.height * 1920 / page.width))).crop((0, 200, 1920, 1280)).filter(ImageFilter.GaussianBlur(25)).point(lambda v: int(v * 0.35))
        bg.paste(fg, (470, 0)); bg = bg.resize((3840, 2160), Image.LANCZOS); out = f"{DL}/cards/{name}.jpg"; bg.save(out, quality=94); push(name, out)

END = "scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,setsar=1,format=yuv420p"
V30 = "fps=30," + END                                              # 29.97p sources
TEL = "decimate=cycle=5,setpts=N/(29*4/5)/TB,framerate=fps=30,"    # '29/1' telecined film (RUNBOOK_NOTES 102)
VNPC = "crop=iw:ih*0.78:0:0," + TEL + END                          # NPC-1533b: burned-in RTC at the bottom cropped
V4473 = TEL + END
VFIN = "crop=iw:iw*9/16:0:(ih-iw*9/16)*0.4,framerate=fps=30," + END  # LOC 1440x1080 24p, 4:3 -> 16:9 with top bias
VDOD = "crop=iw:iw*9/16:0:(ih-iw*9/16)*0.5,scale=1280:720:flags=lanczos,fps=30,setsar=1,format=yuv420p"
def S(f, vf, a, b): return (f, vf, a, b)
COMP = {
 # ADC-1589 dock (wide, ambulances/men moving, cut at 39.5; first 10 s white) + ADC-1589a Red Cross box, tent (cuts at 77.5-78.2, 96.5) + ADC-1589 ship/ambulance wide (cut 70.9-71.1, 84.7). Avoid close litters 60-70, 100+; patient 164+ of 1589a; slate 108 of 1589a.
 "k39_pen": [S("ADC-1589.mp4", V30, 10.5, 39.3), S("ADC-1589a.mp4", V30, 78.6, 96.3), S("ADC-1589.mp4", V30, 71.3, 84.6)],
 # dod30205 helicopters only (cuts 125.7/131.7/139.3/146.8/153.0; map overlays 490-497 and titles 86-100 avoided): ship-deck/air 126-131.5, deck hover 139.6-146.5, field landing 147-152.8, formation landing 456.8-463.3, landing 497.6-503.9, formation 519.8-523.6
 "k39_fujii": [S("dod30205.mp4", VDOD, 126, 131.5), S("dod30205.mp4", VDOD, 139.6, 146.5), S("dod30205.mp4", VDOD, 147, 152.8), S("dod30205.mp4", VDOD, 456.8, 463.3), S("dod30205.mp4", VDOD, 497.6, 503.9), S("dod30205.mp4", VDOD, 519.8, 523.6)],
 # NPC-1533b aircraft on the strip (cuts 0.1/13.3/22.8; 213.2-220.2 C-47 side) + ADC-4473b C-47 on the strip (cuts 90.9, 112.9). No litters (25-115, 135-200 avoided).
 "k39_okin": [S("NPC-1533b.mp4", VNPC, 0.5, 13.2), S("NPC-1533b.mp4", VNPC, 13.5, 22.7), S("NPC-1533b.mp4", VNPC, 213.5, 220.0), S("ADC-4473b.mp4", V4473, 91.5, 112.5)],
 # LOC-FIN19 ship-borne shots of the finished canal (1919); gradual dissolves at 305-307, 327, 336.5, 353, 363.8, 377.5, 402, 419, 434-447, 469
 "k39_pan": [S("/home/claude/clips/src/LOC-FIN19.mp4", VFIN, 307.6, 326.8), S("/home/claude/clips/src/LOC-FIN19.mp4", VFIN, 364.0, 377.0), S("/home/claude/clips/src/LOC-FIN19.mp4", VFIN, 402.6, 418.8), S("/home/claude/clips/src/LOC-FIN19.mp4", VFIN, 447.6, 468.8)],
}
def clips(only=None):
    for name, wins in COMP.items():
        if only and name not in only: continue
        parts = []; t = 0.0; cuts = []
        for src, vf, a, b in wins:
            o = f"{TMP}/{name}_{len(parts)}.mp4"; p = src if src.startswith("/") else f"{DL}/{src}"
            run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(a), "-i", p, "-t", f"{b - a:.3f}", "-vf", vf, "-r", "30", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", o])
            parts.append(o); t += b - a; cuts.append(round(t, 2))
        lst = f"{TMP}/{name}.txt"; open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
        run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest", "-c:v", "copy", "-c:a", "aac", "-b:a", "64k", f"{CL}/{name}.mp4"])
        meta_add(name, {"cuts": []}); print("made", name, round(t, 1), cuts, flush=True)
if __name__ == "__main__":
    a = sys.argv[1:] or ["cards", "pages", "clips"]
    if "cards" in a: cards_()
    if "pages" in a: pages()
    if "clips" in a: clips([x for x in a if x.startswith("k39_")] or None)
