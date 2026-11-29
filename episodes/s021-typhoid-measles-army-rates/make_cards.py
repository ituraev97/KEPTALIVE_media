# s021 cards (Mon 2026-11-30): The Medical Department of the United States Army in the World War, vol. IX, Communicable and Other Diseases (GPO, 1928; U.S. Army, public domain)
#  Internet Archive item WW1ArmyMedDeptHistV9. Typhoid: printed p.22 = leaf 20 (leaf = printed - 2 in the front chapters). Measles: printed p.411 = leaf 406 (leaf = printed - 5).

import subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont
Image.MAX_IMAGE_PIXELS = None
F = "/root/.fonts/"; S = "/home/claude/work/stills"
CLIPS = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/clips"
def font(n, s): return ImageFont.truetype(F + n, s)
NIGHT, GAUZE, SCRUB, MON, IOD, STEEL, PANEL = "#0A1214", "#EEF2EF", "#2BB3A3", "#6CF29A", "#F2B33D", "#8A9AA0", "#13242A"
W, H = 3840, 2160; CX = W // 2; COL = int(H * 9 / 16)
os.makedirs("cards", exist_ok=True); os.makedirs(S, exist_ok=True); os.makedirs(CLIPS, exist_ok=True)
def scan(item, leaf, tag):
    f = f"{S}/{tag}{leaf}.jpg"
    if not os.path.exists(f) or os.path.getsize(f) < 50000:
        subprocess.run(["curl", "-sL", "-o", f, f"https://archive.org/download/{item}/page/n{leaf}_w1600.jpg"], check=True)
    return f
def pushin(name, jpg):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", jpg, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                    "-filter_complex", "[0:v]scale=7680:-2,zoompan=z='1+0.0003*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=600:s=1920x1080:fps=30,format=yuv420p[v]",
                    "-map", "[v]", "-map", "1:a", "-t", "20", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-c:a", "aac", f"{CLIPS}/{name}.mp4"], check=True)
def frame(d): d.rectangle([CX - COL // 2, 0, CX + COL // 2, H], fill=PANEL)
def tail(d, kicker, foot):
    d.rectangle([CX - 160, 1600, CX + 160, 1614], fill=SCRUB)
    for txt, yy, fn, sz, col in ((foot, 1690, "SourceSans3-SemiBold.ttf", 56, GAUZE), (kicker, 1790, "MartianMono-Medium.ttf", 40, STEEL)):
        fnt = font(fn, sz)
        while d.textlength(txt, font=fnt) > COL - 200: sz -= 2; fnt = font(fn, sz)
        d.text((CX, yy), txt, font=fnt, fill=col, anchor="mm")
def card(name, kicker, rows, foot):
    im = Image.new("RGB", (W, H), NIGHT); d = ImageDraw.Draw(im); frame(d)
    tot = sum(int(sz * 1.02) for _, sz, _ in rows); y = 950 - tot // 2
    for txt, size, col in rows:
        fnt = font("SairaCondensed-ExtraBold.ttf", size)
        while d.textlength(txt, font=fnt) > COL - 90: size -= 4; fnt = font("SairaCondensed-ExtraBold.ttf", size)
        d.text((CX, y + size // 2), txt, font=fnt, fill=col, anchor="mm"); y += int(size * 1.02)
    tail(d, kicker, foot); im.save(f"cards/{name}.jpg", quality=94); pushin(name, f"cards/{name}.jpg")
def page(name, path, fb, kicker, foot):
    src = Image.open(path).convert("RGB"); w, h = src.size
    im = src.crop((int(fb[0]*w), int(fb[1]*h), int(fb[2]*w), int(fb[3]*h)))
    tw = COL - 80; im = im.resize((tw, int(im.height * tw / im.width)), Image.LANCZOS)
    can = Image.new("RGB", (W, H), NIGHT); d = ImageDraw.Draw(can); frame(d)
    y0 = 300 + (1200 - im.height) // 2
    can.paste(im, (CX - tw // 2, max(y0, 360))); tail(d, kicker, foot)
    can.save(f"cards/{name}.jpg", quality=94); pushin(name, f"cards/{name}.jpg")

TYP = scan("WW1ArmyMedDeptHistV9", 20, "v9_")
MEA = scan("WW1ArmyMedDeptHistV9", 406, "v9_")
KICK_T = "ARMY TYPHOID RATES · CASES PER 1,000 MEN"
card("card_141", KICK_T, [("141.59", 330, MON), ("PER 1,000 MEN", 110, GAUZE), ("SPANISH-AMERICAN WAR", 82, IOD)], "Army Medical Dept., vol. IX")
card("card_037", KICK_T + " · 1917–19", [("0.37", 400, MON), ("PER 1,000 MEN", 110, GAUZE), ("WORLD WAR I", 90, IOD)], "Army Medical Dept., vol. IX")
page("pg_typ", TYP, (0.06, 0.665, 0.93, 0.826), "VOL. IX · TYPHOID · P. 22", "“approximately 382 to 1”")
page("pg_546", TYP, (0.06, 0.097, 0.93, 0.172), "VOL. IX · TYPHOID · P. 22", "546 enlisted-men cases, U.S. camps")
page("pg_france", TYP, (0.06, 0.170, 0.93, 0.388), "VOL. IX · TYPHOID · P. 22", "France: exposure “almost unlimited”")
page("pg_vacc", TYP, (0.06, 0.417, 0.93, 0.492), "VOL. IX · TYPHOID · P. 22", "men protected “in so far as it was possible”")
card("card_progress", "ARMY MEDICAL HISTORY · TYPHOID", [("141.59", 200, GAUZE), ("TO 0.37", 200, MON), ("PROGRESS MADE IN THE CONTROL", 70, IOD)], "Army Medical Dept., vol. IX")
def bars(name, kicker, items, foot):
    im = Image.new("RGB", (W, H), NIGHT); d = ImageDraw.Draw(im); frame(d)
    mx = max(v for _, v, _ in items); x0 = CX - COL // 2 + 60; full = COL - 120; y = 610
    for lab, v, col in items:
        f1 = font("SourceSans3-SemiBold.ttf", 46); d.text((x0, y), lab, font=f1, fill=GAUZE, anchor="ls")
        bl = max(14, int(full * 0.62 * v / mx))
        d.rectangle([x0, y + 16, x0 + bl, y + 80], fill=col)
        f2 = font("SairaCondensed-ExtraBold.ttf", 84); d.text((x0 + bl + 26, y + 48), f"{v:.2f}", font=f2, fill=col, anchor="lm")
        y += 150
    tail(d, kicker, foot); im.save(f"cards/{name}.jpg", quality=94); pushin(name, f"cards/{name}.jpg")
bars("bars_measles", "MEASLES · DEATHS PER 1,000 STRENGTH · ARMY HISTORY", [("CIVIL WAR (WHITE + COLORED TROOPS)", 2.02, IOD), ("SPAN.-AMER. WAR + PHILIPPINES", 0.32, GAUZE), ("WORLD WAR I (U.S. + EUROPE)", 0.63, MON)], "Army Medical Dept., vol. IX")
page("pg_mrates", MEA, (0.03, 0.139, 0.88, 0.368), "VOL. IX · MEASLES · P. 411", "“less than one-third as high”")
page("pg_mop", MEA, (0.03, 0.767, 0.88, 0.876), "VOL. IX · MEASLES · P. 411", "“complications and concurrent diseases”")
page("pg_mmeth", MEA, (0.03, 0.8735, 0.88, 0.909), "VOL. IX · MEASLES · P. 411", "“method of computation”")
card("card_mend", "ARMY MEASLES TABLES · WORLD WAR I", [("MEASLES", 170, MON), ("DEATHS", 170, GAUZE), ("CHARGED TO CAUSE OF ADMISSION", 62, IOD)], "Army Medical Dept., vol. IX")
print("cards ok")
