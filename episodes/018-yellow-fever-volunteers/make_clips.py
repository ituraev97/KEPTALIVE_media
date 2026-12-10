#!/usr/bin/env python3
"""Builds the 018 composite clips k18_* (1920x1080, 30p, silent + anullsrc) -> /home/claude/clips/<id>.mp4.
NO FILM OF THE 1900 YELLOW FEVER BOARD EXISTS: every shot is ILLUSTRATIVE (see labels.md for the on-screen label of each window).
Sources (all in /home/claude/dl018/film, stills in /home/claude/dl018/prep made by prep_stills_018.py):
  tampa=loc-film-00694246 (Military camp at Tampa, 1898)      supplies=loc-film-98500973 (Cavalry supplies unloading at Tampa, 1898)
  wyckoff=loc-film-98500537 (71st Regiment, Camp Wyckoff 1898) morro=loc-film-00694250 (Morro Castle, Havana harbor, 1898)
  lee=loc-film-00694214 (Gen. Lee's procession, Havana 1899)    evac=loc-film-00694322 (Troops at evacuation of Havana, 1899)
  daiq=loc-film-98501058 (Troops landing at Daiquiri, 1898)     strail=loc-film-98501077 (Pack mules, Santiago trail, 1898)
  riders=loc-film-98501035 (Rough Riders embarking, 1898)       mules=loc-film-98501059 (Packing ammunition on mules, 1898)
  road=loc-film-98501080 (Troops making military road, Santiago, 1898)   disemb=loc-film-00694179 (Colored troops disembarking, 1898)
  ellis=loc-film-00694367 (Immigrants landing at Ellis Island, 1903)     coptic=loc-film-00694292 (S.S. Coptic in the harbor, 1897)
  whitney=loc-film-98500975 (Transport Whitney leaving dock, 1898)
  ccc=TheCCCAtWorkMosquitoControl (USDA, 1936)  mosq=life_cycle_of_the_mosquito (1940s)  nih=hmdvid-7600280A (NIH, 1966)
LOC films: first ~14 s are a slate + title card -> every window starts at >= 13 s. Stills: Kelly, 'Walter Reed and Yellow Fever' (1906), PD."""
import subprocess, sys, os, hashlib
DL = "/home/claude/dl018/film"; PREP = "/home/claude/dl018/prep"; OUT = "/home/claude/clips"; TMP = "/home/claude/dl018/seg"
os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True)
W, H = 1920, 1080
FILMS = {k: dict(file=k + ".mp4") for k in ("tampa supplies wyckoff morro lee evac daiq strail riders mules road disemb ellis coptic whitney ccc mosq nih_lab").split()}
LOC = set("tampa supplies wyckoff morro lee evac daiq strail riders mules road disemb ellis coptic whitney".split())

CROP = {"riders": "crop=iw*0.78:ih*0.96:iw*0.105:ih*0.02,", "evac": "crop=iw*0.85:ih*0.95:iw*0.12:ih*0.03,",
        "ccc": "crop=iw*0.90:ih*0.97:iw*0.02:ih*0.01,", "mosq": "crop=iw*0.96:ih*0.96,"}
def f(src, a, b): return ("film", src, a, b - a)
def s(name, d): return ("still", name, d)

PLAN = {
 "k18_open": [s("camplazear_field", 12), f("mosq", 53, 69), f("mosq", 116, 124)],
 "k18_mosq": [f("mosq", 149, 197)],
 "k18_havana": [f("morro", 15, 35), f("lee", 15, 35), f("evac", 15, 35)],
 "k18_war": [f("daiq", 15, 39), f("strail", 15, 40), f("riders", 15, 39)],
 "k18_hosp": [s("camplazear_building", 11), f("disemb", 15, 40), f("road", 13, 45), f("mules", 13, 35)],
 "k18_lab": [],  # filled below (NIH 1966 lab film windows, chosen after contact sheets)
 # offsets 0.5 Finlay | 12 Reed 1901 | 24 Lazear | 36 Reed 1882 | 44 Finlay | 52 Reed bust ; Carroll and Agramonte sit inside the 12-24 s run (line 12 names Reed, Carroll, Agramonte, Lazear in that order)
 "k18_portraits": [s("finlay", 12), s("reed1901", 4), s("carroll", 4), s("agramonte", 4), s("lazear", 12), s("reed1882", 8), s("finlay", 8), s("reed_bust", 24)],
 "k18_camp": [f("tampa", 15, 40), f("supplies", 15, 38), f("wyckoff", 15, 47)],
 "k18_ship": [f("ellis", 17, 53), f("whitney", 15, 34)],
 "k18_clean": [f("ccc", 97, 117), f("ccc", 124, 136), f("ccc", 182, 199), f("ccc", 340, 366), f("ccc", 405, 421)],
 "k18_bg": [f("lee", 40, 90), f("evac", 49, 125), f("ellis", 60, 95)],  # dark moving background under cards (variety gate): fresh crowd footage not used elsewhere
 "k18_end": [f("morro", 38, 63), f("coptic", 15, 22.5), f("coptic", 26, 34)],
}
try:
    exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lab_windows.py")).read())  # optional: PLAN["k18_lab"] = [...]
except FileNotFoundError:
    pass

ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p"]
def run(cmd): subprocess.run(cmd, check=True)

def probe_fps(path):
    r = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0", path]).decode().strip()
    a, b = r.split("/"); return float(a) / float(b)

def seg_film(src, ss, d, out):
    path = f"{DL}/{src}.mp4"; fps = probe_fps(path)
    pre = CROP.get(src, "crop=iw*0.95:ih*0.95," if src in LOC else "")  # trims the black film-gate edge / vignette / sprocket line of the old prints
    if fps < 29.5:  # 24/25 p film: motion-interpolated to true 30p (same method as pipeline/build_ep.py), at <=960 px for speed
        rate = "scale=960:-2:flags=lanczos,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"
    else:
        rate = "fps=30"
    # 2026-12-10 variety gate: 4:3 films are cropped to fill 16:9 (no blurred pillarbox bars: every pillarboxed shot hashed alike)
    vf = (f"{pre}{rate},crop=iw:min(ih\\,iw*9/16):0:(ih-min(ih\\,iw*9/16))*0.3,scale={W}:{H}:flags=lanczos,setsar=1,format=yuv420p")
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{ss}", "-i", path, "-t", f"{d}", "-vf", vf, "-r", "30", "-an"] + ENC + [out])

def seg_still(name, d, out):
    n = int(round(d * 30))
    vf = (f"scale=7680:4320,zoompan=z='1+0.12*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s={W}x{H}:fps=30,format=yuv420p,setsar=1")  # slow linear push-in, no zoom cap (lesson 14)
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-i", f"{PREP}/{name}.jpg", "-vf", vf, "-frames:v", str(n), "-an"] + ENC + [out])

def build(name):
    segs = []
    for i, x in enumerate(PLAN[name]):
        key = hashlib.md5(repr(x).encode()).hexdigest()[:8]
        o = f"{TMP}/{name}_{i}_{key}.mp4"
        if not os.path.exists(o):
            (seg_film(x[1], x[2], x[3], o) if x[0] == "film" else seg_still(x[1], x[2], o))
        segs.append(o)
    lst = f"{TMP}/{name}.txt"; open(lst, "w").write("".join(f"file '{p}'\n" for p in segs))
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
         "-shortest", "-c:v", "copy", "-c:a", "aac", "-b:a", "64k", f"{OUT}/{name}.mp4"])
    print("made", name, flush=True)

if __name__ == "__main__":
    for n in (sys.argv[1:] or list(PLAN)):
        if PLAN[n]: build(n)
