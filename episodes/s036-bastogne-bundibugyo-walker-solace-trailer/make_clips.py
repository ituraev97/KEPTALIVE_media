#!/usr/bin/env python3
"""s036 assets -> /home/claude/clips. Cards card_s36_*, page pg_s36_walker, composites k36_snow / k36_ugl / k36_moh / k36_pearl.
Sources in /home/claude/dl036/ (downloaded from archive.org by `make_clips.py download`; already fetched during the research run):
  111-adc-3090.mp4 (NARA/Signal Corps, Libramont/Foy, Belgium, Jan 1945; 720x480 SAR 10:11, 60p bobbed/dup)  -> k36_snow
  yt_F6M-ZPSM84g.mp4 (CDC, 'CDC and Uganda Work Together to Strengthen Laboratories - Part 1', 2021)        -> k36_ugl
  bigpic_moh.mp4 (gov.archives.arc.2569833 'Big Picture: Medal of Honor', 320x240, CC0)                      -> k36_moh
  sacred.mp4 (26-0008-457-dod-112190896 'Navy Medicine Sacred Dates: Dec. 7, 1941', BUMED 2026-12-04) + NPC-1731.mp4 (Navy film, Pearl Harbor 8 Dec 1941) -> k36_pearl
usage: make_clips.py [download|cards|pages|clips] [composite names]; run niced in the background, never two at once (another job may use the 2 cores).
NOT RUN by the research run (instruction: no composite build before the independent fact-check)."""
import json, os, subprocess, sys, textwrap, urllib.parse
from PIL import Image, ImageDraw, ImageFont
CL = "/home/claude/clips"; DL = "/home/claude/dl036"; F = "/root/.fonts/"; TMP = DL + "/seg"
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
    # s1 (AMEDD 326th Abn Med Co report)
    card("card_s36_143", "NEAR BASTOGNE · 19 DEC 1944 · AFTER-ACTION REPORT", [("143", 380, MON), ("MEDICAL MEN LOST", 100, GAUZE), ("ALL BUT ONE CAPTURED", 80, IOD)], "326th Abn Med Co report (AMEDD)")
    card("card_s36_943", "BASTOGNE · SIEGE TO 27 DEC 1944", [("943 + 125", 300, MON), ("AMERICAN + GERMAN CASUALTIES", 80, GAUZE), ("CARED FOR IN TOWN", 90, IOD)], "326th Abn Med Co report (AMEDD)")
    # s2 (CDC EID 2010 / MMWR 2026)
    card("card_s36_5th", "BUNDIBUGYO, UGANDA · NOV 2007", [("4 + 1", 360, MON), ("EBOLA VIRUS SPECIES", 90, GAUZE), ("A FIFTH IDENTIFIED", 80, IOD)], "CDC, Emerg. Infect. Dis. (2010)")
    card("card_s36_17of43", "BUNDIBUGYO 2007 · CONFIRMED DURING ACUTE ILLNESS", [("17 OF 43", 300, MON), ("PATIENTS DIED (ABOUT 40%)", 80, GAUZE), ("LARGE ZAIRE OUTBREAKS: 80-90%", 80, IOD)], "CDC, Emerg. Infect. Dis. (2010)")
    card("card_s36_2026", "DRC + UGANDA · 15 MAY 2026", [("MAY 2026", 260, MON), ("NEW BUNDIBUGYO OUTBREAKS", 80, GAUZE), ("DECLARED BY BOTH HEALTH MINISTRIES", 70, IOD)], "CDC MMWR 75(22), June 2026")
    # s3 (Army CMH + AMEDD ACHH)
    card("card_s36_911", "MEDAL OF HONOR · BOARD OF MEDAL AWARDS · 1917", [("911", 420, MON), ("MEDALS RESCINDED", 100, GAUZE), ("SHE KEPT WEARING HERS", 80, IOD)], "U.S. Army Center of Military History")
    card("card_s36_1977", "DR. MARY E. WALKER · RESTORED 10 JUNE 1977", [("1865 · 1917 · 1977", 170, MON), ("AWARDED · REVOKED · RESTORED", 70, GAUZE), ("ARMY LISTS HER AS ONLY WOMAN RECIPIENT", 66, IOD)], "Army CMH; AMEDD Center of History")
    # s4 (USS Solace action report, 12 Dec 1941)
    card("card_s36_3dozen", "USS SOLACE ACTION REPORT · 12 DEC 1941", [("OVER 3 DOZEN", 250, MON), ("MEN PICKED UP BY ONE BOAT", 80, GAUZE), ("SURFACE COVERED WITH FLAMES", 70, IOD)], "USS Solace (AH-5) action report")
def pages():
    im = Image.new("RGB", (W, H), NIGHT); d = ImageDraw.Draw(im); d.rectangle([CX - COL // 2, 0, CX + COL // 2, H], fill="#EEF2EF")
    y = 520
    def para(txt, fn, sz, col, gap):
        nonlocal y
        f = font(fn, sz)
        for ln in textwrap.wrap(txt, 15 if sz > 80 else (26 if sz > 60 else 34)):
            d.text((CX - COL // 2 + 70, y), ln, font=f, fill=col); y += int(sz * 1.25)
        y += gap
    para("U.S. ARMY CENTER OF MILITARY HISTORY", "MartianMono-Medium.ttf", 44, "#8A9AA0", 10)
    para("Dr. Mary Edwards Walker", "SairaCondensed-ExtraBold.ttf", 100, "#0A1214", 40)
    para("\"A Board of Medal Awards rescinded her Medal of Honor, along with 910 others, in 1917, determining it was 'unwarranted' due to her status as a civilian employee, and not a member of the armed forces.\"", "SourceSans3-SemiBold.ttf", 76, "#13242A", 0)
    out = f"{DL}/cards/pg_s36_walker.jpg"; im.save(out, quality=94); push("pg_s36_walker", out)
def N(crop, fr="framerate=fps=30"): return f"{crop},scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,setsar=1,{fr},format=yuv420p"
NORM = N("crop=iw:ih:0:0")
NOBAN = N("crop=iw*0.88:ih:0:0")   # sacred.mp4 197-205: crops the right 12% (banner 'FILMED FROM USS SOLACE' top-right, NOT claimed); do NOT use sacred 175-177 (surgery photo + '313 DEAD') nor the Solace photo (video text 'COMMISSIONED IN OCTOBER 1941' is wrong: commissioned 9 Aug 1941)
TC = N("crop=iw:ih*0.76:0:0")                       # NPC-1731: burned-in timecode at the bottom
CAP = N("crop=iw:ih*0.84:0:0")                      # CDC Uganda film: burned-in subtitles at the bottom
ADC = N("scale=654:480,setsar=1,fps=30,crop=iw:ih:0:0", "framerate=fps=30")  # 111-adc-3090: 720x480 SAR 10:11, 60p -> 30p; if motion_check flags REPEAT use fieldmatch,yadif=deint=interlaced,decimate (Lesson 4)
def S(f, a, vf=NORM, d=8): return (f"{f}", vf, a, a + d)
# Windows chosen on contact sheets (2026-12-18). stamps = source seconds; re-verify frame by frame at build (src_cuts.py / motion_check).
COMP = {
 # 111-adc-3090 'FIELD COMMISSIONS, LIBRAMONT; CIVILIANS FLEE...; 101ST AIRBORNE, NEAR FOY' (Jan 1945). 280-300 snow field + soldiers, 296-310 jeep and men, 320 snowy landscape, 420-445 men walking in file. AVOID 0-140 slates/officers' faces, 150-270 refugees (children, faces), 350-410 coat-clad group (possible prisoners), 450-470 faces
 "k36_snow": [S("111-adc-3090.mp4", 286, ADC, 6), S("111-adc-3090.mp4", 296, ADC), S("111-adc-3090.mp4", 320, ADC, 7), S("111-adc-3090.mp4", 420, ADC), S("111-adc-3090.mp4", 436, ADC)],
 # CDC Uganda labs 2021 (burned subtitles at the bottom cropped): 16-24 technician at a bench, 44-51 biosafety cabinet, 100-107 microscopes, 24-31 lab hall. AVOID interviews (12-14, 32-42, 60-96, 116-126) and 0-10 logos
 "k36_ugl": [S("yt_F6M-ZPSM84g.mp4", 108, CAP, 7), S("yt_F6M-ZPSM84g.mp4", 24, CAP, 4), S("yt_F6M-ZPSM84g.mp4", 102, CAP, 5), S("yt_F6M-ZPSM84g.mp4", 18, CAP, 6), S("yt_F6M-ZPSM84g.mp4", 46.5, CAP, 4.5), S("yt_F6M-ZPSM84g.mp4", 54, CAP, 6), S("yt_F6M-ZPSM84g.mp4", 96, CAP, 5)],
 # Big Picture: Medal of Honor (4:3, 320x240, soft): 30-38 gallery corridor, 58-66 medal on a ribbon, 88-96 two medals, 1676-1684 corridor with medal. AVOID the host (150-200, 450-780...), battle reenactments, faces
 "k36_moh": [S("bigpic_moh.mp4", 30), S("bigpic_moh.mp4", 58), S("bigpic_moh.mp4", 88), S("bigpic_moh.mp4", 1676)],
 # sacred.mp4 (BUMED 2026 video, 1080p): 197-205 planes + smoke (Dec 7 archival film as inserted by the video; its own banner top-right 'FILMED FROM USS SOLACE' is cropped by the 9:16 window or must be checked), 175-180 photo of USS Solace AH-5 (caption bar), 226-230 hospital ship at anchor '0820'; NPC-1731 harbour 126-134 + 138-146 (8 Dec 1941). AVOID 181-188 crew portrait, 190-196 'voice dramatization' lower third, 205-225 wards/patients, 232+ burned/bandaged men, interviews 90-140 s, 2300+ memorial lists
 "k36_pearl": [S("sacred.mp4", 197, NOBAN, 8), S("NPC-1731.mp4", 126, TC, 8), S("NPC-1731.mp4", 180, TC, 5), S("NPC-1731.mp4", 138, TC, 8), S("sacred.mp4", 226, NORM, 4)],
}
SRC = {"111-adc-3090.mp4": "https://archive.org/download/111-adc-3090/111-adc-3090.mp4",
       "yt_F6M-ZPSM84g.mp4": "https://archive.org/download/yt_F6M-ZPSM84g/F6M-ZPSM84g.mp4",
       "bigpic_moh.mp4": "https://archive.org/download/gov.archives.arc.2569833/gov.archives.arc.2569833_512kb.mp4",
       "sacred.mp4": "https://archive.org/download/26-0008-457-dod-112190896/" + urllib.parse.quote("26-0008-457 (DOD_112190896).mp4"),
       "NPC-1731.mp4": "https://archive.org/download/NPC-1731/NPC-1731.mp4"}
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
    if "clips" in a: clips([x for x in a if x.startswith("k36_")] or None)
