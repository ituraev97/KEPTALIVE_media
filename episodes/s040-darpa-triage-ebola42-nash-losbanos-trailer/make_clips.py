#!/usr/bin/env python3
"""s040 assets (2026-12-24, s039 pattern). Cards card_s40_*, composites k40_darpa / k40_ebola / k40_nash -> /home/claude/clips.
Sources in /home/claude/dl040: darpa.mp4 = DVIDS 1033869 (DARPA Triage Challenge Championship B-roll, 1080p, 617 s, PD); eb420240.mp4 = DVIDS 420240 (Ebola Medical Evacuation Units at Dobbins ARB, 2015-08, 489 s); eb375379.mp4 = DVIDS 375379 (Army Engineers Complete 1st Ebola Treatment Unit, Liberia, 2014-11, 117 s); losbanos.mp4 = archive.org RescuePrisonersLosBanos (NARA CS-3274, 1945, PD mark, 640x472).
Windows chosen on contact sheets 2026-12-24 (sheet stamps = source seconds x step). VERIFY every window with src_cuts.py / a frame check at build. Never run twice at once; run with nice."""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
CL = "/home/claude/clips"; DL = "/home/claude/dl040"; TMP = DL + "/seg"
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
 "card_s40_doss": ("PFC DESMOND DOSS · OKINAWA 1945 · EP 29", [("50 · 75 · 100", 230), ("THREE NUMBERS FOR ONE ESCARPMENT", 66), ("WE CANNOT CHECK THE COUNT", 56)], "Dictionary of Virginia Biography (Library of Virginia); Medal of Honor citation"),
 "card_s40_4gates": ("DARPA TRIAGE CHALLENGE · SYSTEMS LANE 1", [("4 GATES", 330), ("LOCATE · ASSESS · TRAUMA · VITALS", 70), ("EACH SCORED SEPARATELY", 56)], "DARPA Triage Challenge finals; DVIDS 1033869"),
 "card_s40_15m": ("DARPA TRIAGE CHALLENGE FINALS · 13 NOV 2026", [("$1.5 MILLION", 250), ("ROBOSCOUT · SYSTEMS COMPETITION", 70), ("DISASTER CITY, TEXAS · SIMULATED CASUALTIES", 52)], "DARPA news, 16 Nov 2026"),
 "card_s40_42": ("EBOLA · KENYA · 2026", [("42 DAYS", 330), ("COUNTDOWN BEGAN 12 NOV 2026", 70), ("LAST PATIENT DISCHARGED 11 NOV", 56)], "Standard Media, 14 Dec 2026; AP via Al Jazeera"),
 "card_s40_135": ("KENYA MINISTRY OF HEALTH COUNT", [("9 CASES · 135 CONTACTS", 200), ("2 DEATHS · DECLARED OVER 23 DEC 2026", 70), ("EACH CONTACT MONITORED 21 DAYS", 52)], "Standard Media, 14 Dec; Kenya MoH, 23 Dec 2026"),
 "card_s40_nash": ("LOS BANOS · 23 FEB 1945 · NAVY NHHC", [("3 DAYS OLD", 300), ("THE BABY NASH SHIELDED ON THE BEACH", 70), ("BEACH TWO MILES FROM THE CAMP", 56)], "U.S. Navy NHHC"),
}
def cards_():
    for name, (kicker, rows, foot) in CARDS.items():
        rows2 = [(t, s, ("#6CF29A", "#EEF2EF", "#F2B33D")[min(i, 2)]) for i, (t, s) in enumerate(rows)]
        card(name, kicker, rows2, foot)
END = "scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,setsar=1,format=yuv420p"
V30 = "fps=30," + END
VLB = "crop=640:472:0:0,fps=30," + END      # 640x472 60p film (EP 23 used the same crop)
def S(f, vf, a, b): return (f, vf, a, b)
COMP = {
 # ok37453.mp4 = NARA 127-MH-6197B Okinawa Bulletin No.2 (USMC, color 1945, 320x240): 200-209 howitzer crew, 210-218 field gun + smoke, 45-53 tank + smoke wide, 56-64 rocket truck in smoke. AVOID flamethrower 100-130, men in hand-held close shots 85-98, 140-190 (men/bodies at ~180-190).
 "k40_ok": [S("ok37453.mp4", V30, 200, 209), S("ok37453.mp4", V30, 210, 218), S("ok37453.mp4", V30, 45, 53), S("ok37453.mp4", V30, 56, 64)],
 # darpa.mp4: 40-52 team tent + robots, 80-92 robot dogs + drone, 97-112 robot on trailer, 140-150 helmeted team + tablet, 160-172 overturned car + smoke (wide), 260-272 tent team.
 # AVOID 108-125, 150-195 (simulated casualty lying on the ground, even small in wide shots); 588-600 = RoboScout sign on the awards stage (last window, line 4).
 "k40_darpa": [S("darpa.mp4", V30, 40, 44), S("darpa.mp4", V30, 48, 52), S("darpa.mp4", V30, 80, 92), S("darpa.mp4", V30, 97, 107), S("darpa.mp4", V30, 140, 150), S("darpa.mp4", V30, 200, 210), S("darpa.mp4", V30, 230, 240), S("darpa.mp4", V30, 260, 272), S("darpa.mp4", V30, 588, 600)],
 # eb420240 (2015 Transport Isolation System, Dobbins): 0-10 unit exterior, 95-105 biohazard sign, 180-200 C-17, AVOID 55-75 and 135-150 (mannequin patient).
 # eb375379 (Liberia ETU construction, 2014): 25-31 hard-hat workers, 40-44 tarp, 55-60 timber frame, 65-70 clothes line. AVOID lower thirds ~18-23 and ~48-53.
 "k40_ebola": [S("eb375379.mp4", V30, 25, 29), S("eb420240.mp4", V30, 98, 101), S("eb375379.mp4", V30, 40, 44), S("eb420240.mp4", V30, 105, 108), S("eb375379.mp4", V30, 55, 59), S("eb420240.mp4", V30, 194, 200), S("eb375379.mp4", V30, 65, 69), S("eb420240.mp4", V30, 190, 193)],
 # losbanos.mp4: 100-122 amtracs at sea + beach, 130-137 amtrac on the beach (frames after ~138 show seated men near a box: avoid), 440-452 aerial barracks, 458-468 aerial buildings. AVOID babies/mothers/close crowds (~830-850), dark 270-370.
 "k40_nash": [S("losbanos.mp4", VLB, 100, 122), S("losbanos.mp4", VLB, 130, 137), S("losbanos.mp4", VLB, 440, 452), S("losbanos.mp4", VLB, 458, 468)],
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
    a = sys.argv[1:] or ["cards", "clips"]
    if "cards" in a: cards_()
    if "clips" in a: clips([x for x in a if x.startswith("k40_")] or None)
