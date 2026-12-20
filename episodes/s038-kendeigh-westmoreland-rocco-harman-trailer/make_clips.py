#!/usr/bin/env python3
"""s038 assets plan -> /home/claude/clips. Built 2026-12-20 by the builder run after the independent fact-check.
Cards card_s38_*, pages pg_s38_p104/p105/p106, composites k38_kend / k38_wm / k38_rocco / k38_harman.
Sources downloaded into /home/claude/dl038 (review copies + contact sheets were made in the research run at /home/claude/dl038, /home/claude/cs038):
  NPC-8916.mp4   = archive.org NPC-8916 'Iwo Jima Air Evacuation, 03/05/1945 - 03/10/1945' (U.S. Navy, PD mark, 1280x720, 508 s)
  LC-52426.mp4   = archive.org LC-52426 '1st Cavalry Division (Airmobile), Binh Dinh Province, 05/27-28/1967' (PD mark, 640x360 b/w, 581 s)
  LC-55745.mp4   = archive.org LC-55745 '101st Airborne Division In Cambodia, Parrot's Beak, 05/07-13/1970' (PD mark, 640x360 colour, ~1195 s)
  FC-150.mp4     = archive.org FC-150 'Helicopter Demonstration At Greenfield Village, Circa 1941' (NARA/Ford, PD mark, 640x360 b/w, 532 s)
  ADC-1663a.mp4  = archive.org ADC-1663a 'Parachute Use, Burma, 06/06/1944' (Army, PD mark, 640x360 b/w, 254 s)
  Dust Off page images: https://archive.org/download/dustoffarmyaerom00dorl_0/page/n<leaf>_w1600.jpg, leaf = printed page + 11 (n66 = p.55, n67 = p.56, n115 = p.104, n116 = p.105, n117 = p.106; checked by OCR header 2026-12-20)
Re-verify every window frame by frame at build (src_cuts.py / motion_check); chain ss values cumulatively (RUNBOOK_NOTES 2026-12-18); never run two builds at once."""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
CL = "/home/claude/clips"; DL = "/home/claude/dl038"; TMP = DL + "/seg"
os.makedirs(TMP, exist_ok=True); os.makedirs(DL + "/cards", exist_ok=True)
F = "/root/.fonts/"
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
CARDS = {
 "card_s38_kend": ("ENS. JANE KENDEIGH · 6 MARCH 1945 · NAVY HISTORY (NHHC)", [("22", 420), ("YEARS OLD", 100), ("FIRST NAVY FLIGHT NURSE SENT TO A PACIFIC BATTLEFIELD", 56)], "Naval History and Heritage Command"),
 "card_s38_2393": ("IWO JIMA · MARCH 1945 · 15 DAYS", [("2,393", 330), ("EVACUATED BY NAVY AIRCRAFT", 80), ("NHHC: 'SOME 2,393' · MUSEUM BLOG: 2,293 (VRE-1 ONLY)", 60)], "Naval History and Heritage Command"),
 "card_s38_16599": ("OKINAWA CAMPAIGN · 1945 · NAVY, MARINE CORPS AND ARMY AIR FORCES AIRCRAFT", [("16,599", 300), ("CASUALTIES EVACUATED BY AIR", 80), ("NEARLY 60% ON ONE NAVY SQUADRON'S PLANES (VRE-1)", 56)], "Naval History and Heritage Command"),
 "card_s38_120": ("U.S. ARMY, VIETNAM · MARCH 1967 · GEN. WESTMORELAND", [("120 vs 64", 300), ("AIR AMBULANCES NEEDED vs ON HAND", 70), ("ARMY CMH, DUST OFF, P.55", 56)], "Dorland and Nanney, Dust Off (1982)"),
 "card_s38_7short": ("EVEN WITH 49 MORE", [("64 + 49 = 113", 200), ("STILL 7 SHORT OF 120", 90), ("ARMY CMH, DUST OFF, P.55", 56)], "Dorland and Nanney, Dust Off (1982)"),
 "card_s38_45th": ("45TH MEDICAL COMPANY (AIR AMBULANCE) · 1967", [("12 PILOTS SHORT", 200), ("NO PILOTS FOR ONE ENTIRE FLIGHT PLATOON AT DEPARTURE", 60), ("ARMY CMH, DUST OFF, PP.55-56", 56)], "Dorland and Nanney, Dust Off (1982)"),
 "card_s38_20m": ("CMOHS CITATION · LOUIS R. ROCCO · 24 MAY 1970", [("ABOUT 20 M", 260), ("CARRIED EACH UNCONSCIOUS CREWMAN TO FRIENDLY LINES", 60), ("FRACTURED WRIST AND HIP", 66)], "Congressional Medal of Honor Society"),
 "card_s38_map": ("BURMA · APRIL 1944 · FOUR MEN BEHIND JAPANESE LINES", [("1 AT A TIME", 240), ("3 BRITISH SOLDIERS + THE AMERICAN PILOT · ONE PASSENGER PER TRIP", 60), ("SOURCES: USAF HISTORY OFFICE, DEFENSE MEDIA NETWORK", 48)], "Air Force AFLCMC history office"),
 "card_s38_4trips": ("SANDBAR · NIGHT AFTER THE SECOND TRIP (HARMAN'S ACCOUNT)", [("4 MEN", 220), ("4 TRIPS", 220), ("ENGINE OVERHEATED, WOULD NOT RESTART", 56)], "Defense Media Network; Air & Space Magazine"),
 "card_s38_dates": ("WHO SAYS WHEN · APRIL 1944", [("23 · 25 · 26-27", 200), ("DATES DIFFER BY SOURCE", 80), ("ARMY CMH 23 · USAF 25 · SIKORSKY ARCHIVES 26-27", 52)], "Sources disagree"),
}
PAGES = {  # name: (leaf, [(y0, y1) highlighted text rows from tesseract, 2598x4361 page image])
 "pg_s38_p104": ("n115", [(1580, 1966)]),   # printed p.104: Rocco fractured wrist and hip ... went back ... carried him across twenty meters
 "pg_s38_p105": ("n116", [(497, 1171), (2177, 2750)]),  # p.105: Medevac 12 and Medevac 21 hit
 "pg_s38_p106": ("n117", [(1385, 1606)])}   # p.106: nine pilots and crewmen ... Silver Stars; Rocco won a Medal of Honor

def cards():
    for name, (kicker, rows, foot) in CARDS.items():
        rows2 = [(t, s, ("#6CF29A", "#EEF2EF", "#F2B33D")[min(i, 2)]) for i, (t, s) in enumerate(rows)]
        card(name, kicker, rows2, foot)
def pages():
    for name, (leaf, ranges) in PAGES.items():
        page = Image.open(f"{DL}/pg/{leaf}.jpg").convert("RGB")
        hl = Image.new("RGB", page.size, (255, 225, 60)); mask = Image.new("L", page.size, 0)
        for y0, y1 in ranges: ImageDraw.Draw(mask).rectangle([150, y0 - 12, page.width - 130, y1 + 12], fill=255)
        page = Image.composite(ImageChops.multiply(page, hl), page, mask)
        yc = (ranges[0][0] + ranges[-1][1]) // 2; Hh = 2806; top = max(0, min(page.height - Hh, yc - Hh // 2))
        fg = page.crop((0, top, page.width, top + Hh)).resize((980, 1080), Image.LANCZOS)
        bg = page.resize((1920, int(page.height * 1920 / page.width))).crop((0, 200, 1920, 1280)).filter(ImageFilter.GaussianBlur(25)).point(lambda v: int(v * 0.35))
        bg.paste(fg, (470, 0)); bg = bg.resize((3840, 2160), Image.LANCZOS); out = f"{DL}/cards/{name}.jpg"; bg.save(out, quality=94); push(name, out)

def N(crop="crop=iw:ih:0:0", fr="fps=30"): return f"{crop},scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,setsar=1,{fr},format=yuv420p"
VF = N()
def S(f, a, d=8): return (f, VF, a, a + d)
# Windows re-verified frame by frame at 1 fps on 2026-12-20 (no litters/patients/blood/close faces; cuts at window edges trimmed).
COMP = {
 # NPC-8916 (Iwo Jima Navy film, colour 1280x720). qa_gate picture gate needs real motion: the static strip/taxi windows of the first build (76-82, 246-253, 366-376, 414-420, 466-477) gave picture 0 %; replaced by shots with taxiing C-47s and camera pans (scene cuts at 336.05, 352.6, 378.5, 399.35, 461.5, 477, 489.65; windows lie inside one shot). Aircraft and airstrip, men only small and far, no litters.
 "k38_kend": [S("NPC-8916.mp4", 337, 12), S("NPC-8916.mp4", 353, 12), S("NPC-8916.mp4", 379, 12), S("NPC-8916.mp4", 462, 12), S("NPC-8916.mp4", 490, 12)],
 # LC-52426 (1st Cav May 1967, b/w): air-to-air/aerial shots over the airfield and river valley (camera moving). Scene cuts at 10.7 (fade-in), 294, 303.5, 315, 320.4, 327.6, 349.4, 351.1. Slates at 6, 222, 354: avoided. The first build (parked UH-1 rows, 55-104) gave picture 0 %.
 "k38_wm": [S("LC-52426.mp4", 14, 10), S("LC-52426.mp4", 29, 10), S("LC-52426.mp4", 304, 10), S("LC-52426.mp4", 330, 10)],
 # LC-55745 (101st Abn Cambodia May 1970, colour). Cut at 948/949, 966/967, 912/913, 985/986. Men carrying supplies at a UH-1 + truck (972-980: crates/sandbags, NO litters), pad with men (949-957), refuelling wide (920-926), truck and UH-1 (903-911), pad wide (986-992). Avoid 926-938 (close faces), 1000-1100 (haze), 876-884.
 "k38_rocco": [S("LC-55745.mp4", 967, 13), S("LC-55745.mp4", 949, 8), S("LC-55745.mp4", 920, 6), S("LC-55745.mp4", 903, 8), S("LC-55745.mp4", 986, 6)],
 # ADC-1663a (Burma Jun 1944 b/w) + FC-150 (Sikorsky VS-300 demo b/w). ADC 191-196.6 windsock (cut at 190.5 and 197), 113-117.5 (cloth, dissolve at 118). FC 90-98, 104-108.8 hover (camera change at 109); 211-216.3 hover close (cut at 216.4); 179-187 hover wide. AVOID 176-178 (dignitaries), 88-89.
 "k38_harman": [("FC-150.mp4", VF, 104, 108.8), ("ADC-1663a.mp4", VF, 191, 196.6), ("FC-150.mp4", VF, 90, 98), ("ADC-1663a.mp4", VF, 113, 117.5), ("FC-150.mp4", VF, 211, 216.3), ("FC-150.mp4", VF, 179, 187)],
}
SRC = {"NPC-8916.mp4": "https://archive.org/download/NPC-8916/428-npc-8916%20Project%20no%202%2003_05_1945%20-%2003_10_1945.mp4",
       "LC-52426.mp4": "https://archive.org/download/LC-52426/LC-52426.mp4", "LC-55745.mp4": "https://archive.org/download/LC-55745/LC-55745.mp4",
       "FC-150.mp4": "https://archive.org/download/FC-150/FC-150.mp4", "ADC-1663a.mp4": "https://archive.org/download/ADC-1663a/ADC-1663a.mp4"}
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
        meta_add(name, {"cuts": []})  # composites: cuts [] (hard cuts between windows are chosen; RUNBOOK_NOTES 2026-12-18); print("made", name, round(t, 1), cuts, flush=True)
if __name__ == "__main__":
    a = sys.argv[1:] or ["download", "cards", "pages", "clips"]
    if "download" in a: download()
    if "cards" in a: cards()
    if "pages" in a: pages()
    if "clips" in a: clips([x for x in a if x.startswith("k38_")] or None)
