#!/usr/bin/env python3
"""EP 27 footage composites k27_air / k27_jungle / k27_supply (1920x1080, 30p, silent AAC) -> /home/claude/clips/<id>.mp4, registered ({"cuts": []}) in clips.json (clips dir only).
OFFSET LOGIC (as EP 23/24/26): every footage line takes the NEXT `need` seconds of its composite (need = vo/durs.json[i] + max(gap,1.9) + 0.3; no composite second is shown twice).
WIN[composite] = ordered source windows (film, start, end); the composite is their concatenation (lines consume it sequentially, a line may span a splice).
Whatever remains after the last line is the spare tail: the card backgrounds (_BGS in episode.py) get DIFFERENT offsets in it (CARD_SPAN apart).
Brief white film-flicker frames are detected on the 30p stream and replaced by the previous frame (select + fps=30 refills the gap).
ALL footage ILLUSTRATIVE (chips in episode.py). Sources: archive.org (PD mark, see footage_plan.md / sources.md) in /home/claude/clips/src (ADC-*, FC-150: 720p .mov; CF-0576 720p mp4; ARC-39019/39046 360p mp4 and AN22 480p mp4 upscaled).
Window changes vs footage_plan.md / plan_offsets.py (contact sheets + shot cuts 2026-12-20): see CHANGES below.
`make_clips.py plan` prints needs/offsets/line sources, writes k27_offsets.json; `apply` patches episode.py (C offsets + _BGS); `make_clips.py [ids]` builds one composite after the other."""
import subprocess, sys, os, hashlib, json, re
import numpy as np
DL = "/home/claude/clips/src"; OUT = "/home/claude/clips"; TMP = OUT + "/seg"; HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(HERE + "/../..")
os.makedirs(TMP, exist_ok=True); os.makedirs(OUT, exist_ok=True); W, H = 1920, 1080
# film: (file, active picture x,y,w,h). No burned-in timecodes; AN22 (640x480) keeps y 20-400 so the 'MM-V' bug at the lower right (y ~ 415+) is cropped away.
FILMS = {
 "CF-0576": ("CF-0576.mp4", (0, 0, 1280, 720)), "FC-150": ("FC-150.mov", (0, 0, 1280, 720)), "ARC-39019": ("ARC-39019.mp4", (0, 0, 640, 360)), "ARC-39046": ("ARC-39046.mp4", (0, 0, 640, 360)),
 "AN22": ("AN22-BurmaOutpost.mp4", (0, 20, 640, 380)), "ADC-1663a": ("ADC-1663a.mov", (0, 0, 1280, 720)), "ADC-3224a": ("ADC-3224a.mov", (0, 0, 1280, 720)),
 "ADC-1686": ("ADC-1686.mov", (0, 0, 1280, 720)), "ADC-5144": ("ADC-5144.mov", (0, 0, 1280, 720)), "ADC-2731": ("ADC-2731.mov", (0, 0, 1280, 720))}
WIN = {
 "k27_air": [("CF-0576", 36.2, 46.3), ("CF-0576", 63.6, 100.0), ("CF-0576", 195.0, 206.2),                       # lines 4, 5 (57.7 s): Combat Film Report 576, gliders on the strip
             ("FC-150", 8.2, 16.9), ("FC-150", 27.5, 48.1), ("FC-150", 54.9, 60.2), ("FC-150", 280.0, 345.0), ("FC-150", 352.0, 367.9),   # lines 6, 7, 9, 10: Sikorsky demonstration
             ("AN22", 8.3, 35.4), ("ARC-39019", 72.7, 81.0),                                                       # line 14
             ("ARC-39019", 81.0, 107.2),                                                                           # line 21
             ("ARC-39019", 107.2, 114.3), ("ARC-39019", 122.9, 134.8), ("FC-150", 367.9, 372.8),                   # line 26
             ("FC-150", 372.8, 391.2),                                                                             # line 29
             ("FC-150", 391.2, 404.9), ("ARC-39046", 289.0, 303.0),                                                # line 30
             # ---- spare tail (card backgrounds)
             ("ARC-39046", 303.0, 319.0), ("CF-0576", 206.2, 247.8), ("CF-0576", 286.0, 324.3), ("CF-0576", 324.5, 345.2), ("FC-150", 405.0, 410.9)],
 "k27_jungle": [("ADC-1663a", 0.0, 60.16),                                                                          # lines 0, 12
                ("AN22", 146.8, 195.8),                                                                            # lines 13, 18 (airdrops)
                ("ADC-3224a", 73.5, 114.7),                                                                        # lines 28, 31
                # ---- spare tail (card backgrounds)
                ("ADC-1663a", 118.0, 135.3), ("ADC-1663a", 162.0, 190.5), ("ADC-3224a", 133.2, 184.0), ("AN22", 36.1, 60.0), ("ADC-1686", 160.7, 250.0), ("ADC-3224a", 194.0, 228.5),
                ("AN22", 80.5, 100.0), ("ADC-1686", 281.0, 338.3), ("AN22", 108.8, 125.0), ("ADC-1663a", 216.0, 231.0)],
 "k27_supply": [("ADC-5144", 194.4, 249.2),                                                                         # lines 17, 19
                ("ADC-5144", 321.2, 368.7), ("ADC-2731", 12.6, 22.6),                                              # lines 25, 32
                # ---- spare tail (card backgrounds)
                ("ADC-2731", 22.6, 39.8), ("ADC-2731", 264.0, 296.5), ("ADC-5144", 368.8, 378.2), ("ADC-2731", 311.2, 361.0), ("ADC-5144", 383.9, 429.8), ("ADC-2731", 384.9, 400.4),
                ("ADC-2731", 433.0, 470.0), ("ADC-5144", 436.4, 466.0), ("ADC-2731", 490.0, 531.5)]}
CHANGES = """Windows re-cut from the 2026-12-20 contact sheets (step 4-5 s) and shot cuts (all films), so the composites follow the REAL TTS durations (vo/durs.json), not the word estimates:
air: CF-0576 only 36.2-46.3 (gliders), 63.6-100, 195-247.8, 286-345.2 used (13-36 and 46-63: pilots / officers in close-up; 247-286: medics, man on the ground, litter carriers ~279-285; 351+ avoided);
 FC-150 8.2-16.9, 27.5-48.1, 54.9-60.2 (17-27.4: pilot in hat close; 48.2-54.8: close face of a man in a hat), 280-345, 352-411; ARC-39019 72.7-114.3 and 122.9-134.8 (70-72 empty sky, 114.4-122.8 helmeted men / officer close);
 ARC-39046 289-319 (title card 286-289; 319-322 two men embracing; 322+ title cards and map); AN22 'Burma Outpost' 8.3-35.4 (title/black before 8.1), crop y 20-400 (bug 'MM-V' lower right).
jungle: ADC-1663a 0-60.16 for lines 0 and 12; lines 13/18 (airdrops) on AN22 146.8-195.8 instead of more 1663a (variety: 1663a 60 s of 149 s, not 109 s); ADC-3224a 73.5-114.7 for lines 28/31 (52-56 black, 56-73 dark, 117.8-120.1 slate, 128-133 white-out skipped);
 ADC-1663a 210-216 (man lying) and 240-250 not used; ADC-1686 slates ~69-73, 0-6 and 338.4+ not used (47-70 close faces left out).
supply: ADC-5144 slates skipped (192-194.3 WASH-OUT board, 249.4-255.9, 320-321, 378.4-383.7, 430-436.3): windows 194.4-249.2, 321.2-368.7, 368.8-378.2, 383.9-429.8, 436.4-466; ADC-2731 slate 8-12.4 and market crowd 40-43 not used.
No film of the rescue, Harman or the YR-4B exists in the set: ILLUSTRATIVE only."""
CARD_SPAN = 7.5   # spacing of the card-background offsets inside the spare tail
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p"]
def run(c): subprocess.run(["nice", "-n", "10"] + c, check=True)

def lines():
    ns = {}; exec(open(HERE + "/episode.py").read().split("# ---- subtitle display")[0], ns); return ns["LINES"]
def needs():
    d = json.load(open(HERE + "/vo/durs.json")); L = lines(); out = {}
    for i, (t, shots, o) in enumerate(L):
        for sh in shots:
            if sh[0].startswith("k27_"): out.setdefault(sh[0], []).append((i, round(d[i] + max(o.get("gap", 0.45), 1.9) + 0.3, 2)))
    return out

def plan(verbose=False):
    nd = needs(); allo = {}
    for name, ws in WIN.items():
        tot = sum(b - a for _, a, b in ws); t = 0.0
        for i, n in nd[name]: allo[f"{name}|{i}"] = round(t, 1); t += n
        assert t <= tot, (name, t, tot)
        base = round(t + 0.5, 1); allo[name + "|bg"] = base
        print(name, "composite", round(tot, 1), "s, lines use", round(t, 1), "s, spare", round(tot - t, 1), "s, bg base", base, "fits cards:", int((tot - base) // CARD_SPAN))
    json.dump(allo, open(HERE + "/k27_offsets.json", "w"), indent=1)
    if verbose:
        for name, ws in WIN.items():
            cum = []; t = 0.0
            for k, a, b in ws: cum.append((t, t + b - a, k, a, b)); t += b - a
            for i, n in nd[name]:
                s0 = allo[f"{name}|{i}"]; s1 = s0 + n; src = [f"{k} {a + max(s0, c0) - c0:.1f}-{a + min(s1, c1) - c0:.1f}" for c0, c1, k, a, b in cum if c0 < s1 and c1 > s0]
                print(f"  line {i:2d} {name} {s0:6.1f}-{s1:6.1f}: " + "; ".join(src))
    return allo

def apply():
    allo = plan(); s = open(HERE + "/episode.py").read(); L = lines()
    seq = [(i, sh[0]) for i, (t, shots, o) in enumerate(L) for sh in shots if sh[0].startswith("k27_")]; it = iter(seq)
    def sub(m):
        i, c = next(it); assert c == m.group(1), (c, m.group(1)); return f'C("{c}", {allo[f"{c}|{i}"]})'
    s = re.sub(r'C\("(k27_\w+)", [0-9.]+\)', sub, s)
    bgs = ", ".join(f'("{k}", {allo[k + "|bg"]})' for k in ["k27_air", "k27_jungle", "k27_supply"])
    s = re.sub(r"_BGS = \[.*?\]  # per-card spare offsets[^\n]*\n", lambda m: "_BGS = [" + bgs + f"]  # per-card spare offsets: base + {CARD_SPAN} s * (use number of that composite)\n", s, count=1, flags=re.S)
    open(HERE + "/episode.py", "w").write(s); print("patched episode.py")

def flashes(k, ss, d):
    """frame ranges (n0, n1) on the 30p stream (relative to the segment start) that are short white flicker spikes"""
    p = subprocess.run(["nice", "-n", "10", "ffmpeg", "-nostdin", "-v", "error", "-ss", f"{ss}", "-i", f"{DL}/{FILMS[k][0]}", "-t", f"{d}", "-vf", "fps=30,scale=80:45,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    m = np.frombuffer(p, np.uint8).reshape(-1, 45, 80).astype(float).mean((1, 2)); n = len(m); out = []; i = 6
    while i < n - 1:
        base = np.median(m[max(0, i - 7):i - 2])
        if m[i] > base + 28 and m[i] > 150:
            j = i
            while j < n and m[j] > base + 18 and j - i < 16: j += 1
            if j < n and j - i <= 14 and m[min(n - 1, j + 1)] < base + 22: out.append((max(1, i - 1), j)); i = j + 2; continue
        i += 1
    return out

def seg_film(k, ss, d, out):
    fn, (ax, ay, aw, ah) = FILMS[k]
    cw = aw; ch = cw * 9 / 16
    if ch > ah: ch = ah; cw = ch * 16 / 9
    cw = int(cw) // 2 * 2; ch = int(ch) // 2 * 2
    x = int(ax + 0.5 * (aw - cw)); y = int(ay + 0.5 * (ah - ch))
    fl = flashes(k, ss, d); fz = ("select='" + "*".join(f"not(between(n\\,{a}\\,{b}))" for a, b in fl) + "',fps=30,") if fl else ""
    if fl: print("   flash frames", k, ss, fl, flush=True)
    vf = f"framerate=fps=30,{fz}crop={cw}:{ch}:{x}:{y},scale={W}:{H}:flags=lanczos,unsharp=5:5:0.5,setsar=1,format=yuv420p"
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{ss}", "-i", f"{DL}/{fn}", "-t", f"{d}", "-vf", vf, "-r", "30", "-an"] + ENC + [out])

def register(name):
    for p in (f"{OUT}/clips.json",):
        if os.path.exists(p): m = json.load(open(p))
        else: m = json.load(open(f"{REPO}/clips.json"))
        m[name] = {"cuts": []}; json.dump(m, open(p, "w"), indent=1)

def build(name):
    ws = WIN[name]; segs = []; t = 0.0; wl = []
    for k, a, b in ws:
        d = round(b - a, 3); key = hashlib.md5(repr((k, a, b, 2)).encode()).hexdigest()[:8]; out = f"{TMP}/{name}_{len(segs)}_{key}.mp4"
        if not os.path.exists(out): seg_film(k, a, d, out)
        got = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out]))
        assert abs(got - d) < 0.1, (out, got, d)
        segs.append(out); wl.append([round(t, 2), k, a, b]); t += d
    lst = f"{TMP}/{name}.txt"; open(lst, "w").write("".join(f"file '{p}'\n" for p in segs))
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
         "-shortest", "-c:v", "copy", "-c:a", "aac", "-b:a", "64k", f"{OUT}/{name}.mp4"])
    register(name)
    wp = f"{OUT}/k27_windows.json"; w = json.load(open(wp)) if os.path.exists(wp) else {}; w[name] = wl; json.dump(w, open(wp, "w"), indent=1)
    print("made", name, round(t, 1), "s", flush=True)

if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "plan": plan(True); sys.exit()
    if a and a[0] == "apply": apply(); sys.exit()
    for n in (a or list(WIN)): build(n)
