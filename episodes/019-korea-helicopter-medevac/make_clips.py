#!/usr/bin/env python3
"""Builds the EP 19 composite clips k19_* (1920x1080, 30p, silent AAC via anullsrc) -> /home/claude/clips/<id>.mp4
and writes /home/claude/clips/k19_offsets.json (start second of each use inside each clip; apply_offsets.py patches episode.py).
ALL footage is ILLUSTRATIVE (see labels.md / sources.md ## Footage). Downloads: python3 make_clips.py fetch  -> /home/claude/dl019 (not in git).
usage: make_clips.py [fetch] [clip ids...]
Film keys: u=22154 USMC&Helicopter  m=42954 Korean War color medevac raw  v=24074 Hospital Ship USS Haven
 w=Wright 1909  nw=ARC-38979 newsreel 1943  a9=ADC-9445  cb=CB-108  bk=Big Picture Korean War  hu=81322 UH-1 1963  sx=84284 H-13K  k=NARA 36696 H-19 training
 h=111-adc-9535 MASH 1951  n=428-npc-156 Inchon 1950  cep=CEP478 map  rc=yt_OifYcadH7FM Red Cross ambulances 1917-18; stills: Photographic History of the Civil War v7"""
import subprocess, sys, os, hashlib, json, math
DL = "/home/claude/dl019"; OUT = "/home/claude/clips"; TMP = DL + "/seg"; STILL = DL + "/stills"
os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True); os.makedirs(STILL, exist_ok=True)
W, H = 1920, 1080
A = "https://archive.org/download/"
FETCH = {
 "usmc.mov": A+"22154USMCAndTheHelicopter/22154%20USMC%20And%20The%20Helicopter.mov",
 "medivac.mov": A+"42954KoreanWarColorMedivacMos/42954%2BKorean%2BWar%2BColor%2BMedivac_mos.mov",
 "haven.mov": A+"24074HospitalShip/24074%20Hospital%20Ship.mov",
 "wright.mp4": A+"WrightBrothersFlight1909/Wright%20Brothers%20Flight%201909.mp4",
 "newsreel43.mp4": A+"ARC-38979/ARC-38979.mp4",
 "adc9445.mp4": A+"111-adc-9445/111-adc-9445.mp4",
 "cb108.mp4": A+"CB108CombatActivitiesInKorea1951/CB-108%20Combat%20Activities%20In%20Korea%201951.mp4",
 "bigkorea.mp4": A+"KoreanWar/KoreanWar.mp4",
 "orient52.mp4": A+"US_Army_Helicopter_Orientation_Introduction_to_Rotary_Wing_Flight_web/US_Army_Helicopter_Orientation_Introduction_to_Rotary_Wing_Flight_web_512kb.mp4",
 "huey63.mp4": A+"81322HelicopterOperationsInVietnam/81322%20Helicopter%20Operations%20in%20Vietnam.mp4",
 "sioux.mp4": A+"84284TheArmyDozenAndTheH13kSiouxOnTheWarpath/84284%20The%20Army%20Dozen%20And%20The%20H%2013k%20Sioux%20On%20The%20Warpath.mp4",
 "h19.mp4": A+"gov.archives.arc.36696/gov.archives.arc.36696_512kb.mp4",
 "mash9535.mp4": A+"111-adc-9535/111-adc-9535.mp4",
 "npc156.mp4": A+"428-npc-156/428-npc-156.mp4",
 "map478.mpg": A+"CEP478/CEP478.mpg",
 "redcross.mp4": A+"yt_OifYcadH7FM/OifYcadH7FM.mp4",
}
# film -> file, pre (square-pixel/rate prep), active crop (x,y,w,h), bias (0 = top of the 16:9 window: keeps the burned-in Periscope timecode out)
FILMS = {
 "u": ("usmc.mov", "", (120, 0, 720, 540), 0.0), "m": ("medivac.mov", "", (120, 0, 720, 540), 0.0),
 "v": ("haven.mov", "", (120, 0, 720, 540), 0.0),
 "w": ("wright.mp4", "", (0, 0, 706, 460), 0.3), "nw": ("newsreel43.mp4", "", (0, 0, 640, 360), 0.2),
 "a9": ("adc9445.mp4", "fps=24,scale=656:480,setsar=1,", (0, 0, 656, 480), 0.2), "cb": ("cb108.mp4", "fps=24,", (0, 2, 624, 472), 0.2),
 "bk": ("bigkorea.mp4", "", (0, 0, 598, 480), 0.25), "hu": ("huey63.mp4", "", (80, 0, 480, 360), 0.0),
 "sx": ("sioux.mp4", "", (80, 0, 480, 360), 0.0), "k": ("h19.mp4", "", (2, 0, 316, 240), 0.3),
 "h": ("mash9535.mp4", "fps=24,scale=656:480,setsar=1,", (0, 0, 656, 480), 0.2), "n": ("npc156.mp4", "fps=24,scale=656:480,setsar=1,", (0, 0, 656, 480), 0.2),
 "or": ("orient52.mp4", "", (0, 0, 320, 240), 0.3),
 "cep": ("map478.mpg", "scale=640:480,setsar=1,", (0, 0, 640, 480), 0.3), "rc": ("redcross.mp4", "", (150, 0, 980, 718), 0.3),
}
def f(k, a, d, slow=1.0): return ("film", k, a, d, slow)
def s(name, d): return ("still", name, d)
# PLAN[clip] = ordered groups (line id, windows). A group starts at the offset episode.py uses for that line (apply_offsets.py).
# Group length >= seconds the line (or card background) shows + margin; windows are 5-9 s so the picture changes every few seconds.
PLAN = {
 "k19_open": [("L1", [f("u", 245, 7), f("u", 255, 6), f("u", 300, 7)])],
 "k19_heli": [
  ("L2", [f("k", 912, 6), f("k", 919, 7), f("k", 926, 6)]), ("BG5", [f("or", 436, 7)]),
  ("L15", [f("k", 934, 6), f("k", 958, 6), f("k", 965, 5)]), ("L16", [f("or", 460, 7), f("k", 972, 7), f("k", 979, 6), f("k", 986, 7)]),
  ("L17", [f("or", 524, 7), f("k", 993, 7)]), ("L19", [f("k", 1056, 6), f("k", 1062, 6), f("or", 532, 7)]),
  ("BG22", [f("k", 1069, 6), f("k", 1076, 6), f("k", 1083, 5)]), ("L27", [f("or", 564, 6), f("k", 1090, 6), f("k", 1119, 6)]),
  ("L31", [f("k", 1126, 6), f("or", 574, 6), f("k", 1133, 6), f("k", 1160, 5)]), ("L36", [f("k", 1167, 7), f("or", 1192, 6), f("k", 1174, 7)]),
  ("L38", [f("k", 1188, 6), f("k", 1195, 6), f("or", 1200, 7)]), ("L44", [f("k", 1202, 6), f("k", 1209, 6), f("k", 1216, 6), f("or", 1208, 5)]),
  ("BG46", [f("k", 1223, 7)])],
 "k19_field": [
  ("L3", [f("u", 150, 6), f("u", 155, 6), f("u", 176, 6)]), ("BG4", [f("u", 290, 7), f("u", 320, 8)]), ("BG11", [f("u", 345, 6)]),
  ("L13", [f("m", 165, 7), f("u", 160, 5), f("m", 60, 6)]), ("L23", [f("u", 200, 5), f("u", 210, 5), f("u", 215, 5), f("u", 225, 7)]),
  ("L25", [f("u", 65, 6), f("u", 72, 8)]), ("L33", [f("m", 207, 7), f("u", 385, 7), f("u", 392, 6), f("m", 480, 5)]),
  ("L35", [f("u", 399, 6), f("u", 405, 6), f("u", 411, 7)]), ("L37", [f("m", 100, 7), f("m", 150, 7), f("m", 125, 7)]),
  ("L39", [f("u", 450, 7), f("u", 430, 8)]), ("BG42", [f("u", 172, 6), f("u", 185, 6), f("u", 355, 6), f("u", 136, 4)]),
  ("BG52", [f("u", 146, 6), f("u", 600, 7), f("u", 610, 7), f("m", 40, 7)])],
 "k19_hosp": [
  ("L12", [f("h", 200, 7), f("h", 207, 6), f("h", 213, 6), f("h", 220, 6)]), ("BG18", [f("h", 228, 7)]),
  ("L20", [f("h", 236, 7), f("h", 243, 9)]), ("L24", [f("h", 252, 7), f("h", 259, 8)]),
  ("L47", [f("h", 266, 6), f("h", 370, 7), f("h", 390, 7)]), ("L51", [f("h", 400, 6), f("h", 410, 6), f("h", 420, 5), f("h", 440, 5), f("h", 456, 6)]),
  ("BG54", [f("h", 480, 5), f("h", 488, 5)])],
 "k19_maint": [
  ("L21", [f("k", 50, 7), f("k", 75, 7)]), ("L29", [f("k", 350, 7), f("k", 375, 6), f("k", 475, 7)]),
  ("L30", [f("k", 275, 7), f("k", 300, 7), f("k", 325, 8)]), ("BG32", [f("k", 500, 7)]),
  ("L41", [f("k", 450, 6), f("k", 525, 6), f("k", 550, 6)]), ("L43", [f("k", 425, 7), f("k", 600, 7), f("k", 625, 7), f("k", 650, 7)]),
  ("L50", [f("k", 207, 6), f("k", 225, 6), f("k", 250, 7)])],
 "k19_map": [("L14", [f("bk", 561.8, 10, 1.39), f("bk", 1238, 10)]), ("BG26", [f("bk", 1423.7, 7)]), ("L34", [f("bk", 587.5, 10.9, 1.15), f("cep", 0, 9, 1.2)])],
 "k19_ship": [("L28", [f("n", 218, 9), f("n", 88, 8)]), ("L45", [f("v", 132, 7), f("v", 636, 6), f("v", 66, 5), f("n", 30, 6)])],
 "k19_early": [
  ("L6", [s("civ292b", 9), s("civ292a", 9)]), ("L7", [s("civ286", 9), s("civ303", 9)]),
  ("L8", [f("w", 24, 8), f("w", 48, 8), f("w", 64, 9)]), ("L9", [f("nw", 351, 7.2, 1.3), f("nw", 359, 10.4, 1.3)]),
  ("L10", [f("rc", 362, 7), f("rc", 430, 8), f("rc", 444, 7)]), ("L48", [f("or", 450, 6), f("or", 570, 7), f("or", 660, 7)])],
 "k19_end": [("BG40", [f("hu", 274, 6)]), ("L49", [f("hu", 701, 6.5), f("sx", 240, 6), f("sx", 252, 6), f("sx", 264, 6), f("sx", 300, 6)]), ("L53", [f("sx", 312, 5), f("sx", 324, 5)])],
}
STILL_BOX = {  # name: (page leaf, x, y, w, h) 16:9 crops of Photographic History of the Civil War vol. 7 (1911, PD), archive.org millersphotographic07franrich
 "civ292b": (292, 400, 2250, 2178, 1225), "civ292a": (292, 480, 190, 1813, 1020), "civ286": (286, 0, 420, 2560, 1440), "civ303": (303, 180, 1850, 1520, 855)}
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p"]
def run(c): subprocess.run(c, check=True)

def fetch():
    for fn, url in FETCH.items():
        if not os.path.exists(f"{DL}/{fn}"): run(["curl", "-sL", "-o", f"{DL}/{fn}", url])
    for n in {v[0] for v in STILL_BOX.values()}:
        p = f"{DL}/civ{n}.jpg"
        if not os.path.exists(p): run(["curl", "-sL", "-o", p, f"{A}millersphotographic07franrich/page/n{n}_w1600.jpg"])

def prep_still(name):
    from PIL import Image
    n, x, y, w, h = STILL_BOX[name]
    Image.open(f"{DL}/civ{n}.jpg").convert("RGB").crop((x, y, x + w, y + h)).resize((3840, 2160), Image.LANCZOS).save(f"{STILL}/{name}.jpg", quality=92)

def seg_film(k, ss, d, out, slow=1.0):
    fn, pre, (ax, ay, aw, ah), bias = FILMS[k]
    ch = aw * 9 / 16
    if ch > ah: cw, ch2, by = ah * 16 / 9, ah, 0
    else: cw, ch2, by = aw, ch, bias * (ah - ch)
    sp = f"setpts={slow}*PTS," if slow != 1.0 else ""
    vf = (f"{pre}{sp}crop={aw}:{ah}:{ax}:{ay},crop={int(cw)//2*2}:{int(ch2)//2*2}:0:{int(by)},framerate=fps=30,scale={W}:{H}:flags=lanczos,setsar=1,format=yuv420p")
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{ss}", "-i", f"{DL}/{fn}", "-t", f"{d}", "-vf", vf, "-r", "30", "-an"] + ENC + [out])

def seg_still(name, d, out):
    if not os.path.exists(f"{STILL}/{name}.jpg"): prep_still(name)
    n = int(round(d * 30))
    vf = f"zoompan=z='1+0.10*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s={W}x{H}:fps=30,format=yuv420p,setsar=1"
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-i", f"{STILL}/{name}.jpg", "-vf", vf, "-frames:v", str(n), "-an"] + ENC + [out])

def build(name):
    segs, t, offs = [], 0.0, {}
    for gid, wins in PLAN[name]:
        offs[gid] = round(t + 0.2, 1)
        for x in wins:
            key = hashlib.md5(repr(x).encode()).hexdigest()[:8]; o = f"{TMP}/{name}_{len(segs)}_{key}.mp4"
            if not os.path.exists(o): (seg_film(x[1], x[2], x[3], o, x[4]) if x[0] == "film" else seg_still(x[1], x[2], o))
            segs.append(o); t += x[3] if x[0] == "film" else x[2]
    lst = f"{TMP}/{name}.txt"; open(lst, "w").write("".join(f"file '{p}'\n" for p in segs))
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
         "-shortest", "-c:v", "copy", "-c:a", "aac", "-b:a", "64k", f"{OUT}/{name}.mp4"])
    json.dump(offs, open(f"{TMP}/{name}.offsets.json", "w")); print("made", name, round(t, 1), "s", offs, flush=True)

if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "fetch": fetch(); a = a[1:]
    for n in (a or list(PLAN)): build(n)
    allo = {}
    for n in PLAN:
        p = f"{TMP}/{n}.offsets.json"
        if os.path.exists(p): allo[n] = json.load(open(p))
    json.dump(allo, open(f"{OUT}/k19_offsets.json", "w"), indent=1)
