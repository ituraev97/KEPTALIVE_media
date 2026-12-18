#!/usr/bin/env python3
"""EP 25 footage composites k25_* (1920x1080, 30p, silent AAC) -> /home/claude/clips/<id>.mp4, registered ({"cuts": []}) in clips.json (clips dir AND repo root).
OFFSET LOGIC (as EP 23/24): every footage line takes the NEXT `need` seconds of its composite (need = vo/durs.json[i] + gap + 0.3; no composite second is shown twice).
WIN[composite] = ordered source windows (film, start, end); the composite is their concatenation (lines consume it sequentially, a line may span a splice).
Whatever remains after the last line is the spare tail: the card backgrounds (_BGS in episode.py) get DIFFERENT offsets in it (BG_STEP apart).
Brief white film-flicker frames (periodic ~9.6 s in NPC-16180/16136 etc.) are detected on the 30p stream and replaced by the previous frame (select + fps=30 refills the gap).
ALL footage ILLUSTRATIVE (chips in episode.py). Downloads: archive.org derivative mp4s -> /home/claude/dl025 (PD mark, see footage_plan.md).
Window changes vs plan_offsets.py (contact sheets 2026-12-18): see CHANGES below.
`make_clips.py plan` prints needs/offsets, writes k25_offsets.json; `apply` patches episode.py (C offsets + _BGS); `make_clips.py [ids]` builds one composite after the other."""
import subprocess, sys, os, hashlib, json, re
import numpy as np
DL = "/home/claude/dl025"; OUT = "/home/claude/clips"; TMP = DL + "/seg"; HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(HERE + "/../..")
os.makedirs(TMP, exist_ok=True); os.makedirs(OUT, exist_ok=True); W, H = 1920, 1080
# film: (file, active picture x,y,w,h): top 82 % kept (or less) where a burned-in timecode bar sits at the bottom
FILMS = {
 "NPC-1730": ("NPC-1730.mp4", (0, 0, 640, 280)), "NPC-7346": ("NPC-7346.mp4", (0, 0, 640, 315)), "NPC-7511": ("NPC-7511.mp4", (0, 0, 640, 315)),
 "NPC-16180": ("NPC-16180.mp4", (0, 0, 640, 360)), "NPC-16136": ("NPC-16136.mp4", (0, 0, 640, 360)), "NPC-8519": ("NPC-8519.mp4", (0, 0, 640, 360)),
 "NPC-11588": ("NPC-11588.mp4", (0, 0, 640, 360)), "NPC-11047": ("NPC-11047.mp4", (0, 0, 640, 360)), "NPC-11180": ("NPC-11180.mp4", (0, 0, 640, 360)),
 "NPC-1510": ("NPC-1510.mp4", (0, 0, 640, 360))}
WIN = {
 "k25_dec7": [("NPC-1730", 35.0, 67.0), ("NPC-1730", 0.4, 27.0), ("NPC-1730", 108.0, 126.0), ("NPC-1730", 67.0, 79.0), ("NPC-1730", 157.0, 166.0)],
 "k25_yard": [("NPC-16180", 3.0, 45.0), ("NPC-16180", 48.0, 62.0), ("NPC-16180", 70.0, 88.0), ("NPC-16180", 96.0, 166.0), ("NPC-16136", 217.0, 251.0),
              ("NPC-16136", 252.0, 278.0), ("NPC-16136", 301.0, 322.5), ("NPC-16136", 1.2, 36.0)],
 "k25_ship": [("NPC-8519", 37.5, 54.0), ("NPC-8519", 96.0, 146.0), ("NPC-7346", 21.0, 45.0), ("NPC-8519", 198.0, 216.0), ("NPC-7346", 84.0, 98.0), ("NPC-7346", 133.0, 150.0)],
 "k25_navy": [("NPC-11588", 94.9, 118.0), ("NPC-11047", 7.0, 31.0), ("NPC-11588", 196.0, 209.5), ("NPC-11047", 168.0, 210.0), ("NPC-11047", 290.0, 322.0)],
 "k25_oki": [("NPC-11180", 1.8, 82.0), ("NPC-11180", 91.0, 128.0), ("NPC-7511", 109.5, 127.0)]}
CHANGES = """dec7: start 35.0 (textured plane/rigging frame), 0.4 (not 0), smoke 108-126 moved up so line 6 ends on it, 90-105 flat haze dropped; bg = gun barrel 67-79 + flag 157-166.
yard: NPC-16180 starts 3 (0-3 black bar band), 62-70 dropped (rowboat, white lens flare), NPC-16136 0-36 (static wreck) moved to spare tail, lines continue on Navy Yard gate traffic 217-251; bg = gate 252-278, 301-322, wreck 1-36.
ship: 8519 37.5-54 (ship on blue, 36-37.4 flat yellow), 96-146 (147-150 flat haze dropped), 198-216 troops in landing craft (not patients); NPC-7346 6-54 dropped except 21-45 (white frame at 17, black at 0-3); 7346 84-98 / 133-150 spare.
navy: NPC-11588 54-78 / 84-96 dropped (dark deck, single Marine portrait), 94.9-118 ships, 196-209.5 dive bombers; NPC-11047 7-31, 168-210 (SC-504 boats), 290-322 lookouts spare; NPC-1510 not needed (not downloaded for composites).
oki: 11180 1.8-82 and 91-128 (0-1.7 black, 82-91 haze, 128+ haze); NPC-7511 109.5-127 cruisers only (gun crews with faces dropped).
Flash frames (film flicker) replaced by freezeframes. NPC-8519 54-84 black, 150-198 flat haze, NPC-7346 0-18 black/white, NPC-16136 36-90 crowd/hula, 325+ crowds, NPC-1510 casualty basket: all unused."""
CARD_SPAN = 7.5   # spacing of the card-background offsets inside the spare tail
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p"]
def run(c): subprocess.run(["nice", "-n", "10"] + c, check=True)

def lines():
    ns = {}; exec(open(HERE + "/episode.py").read().split("# ---- subtitle display")[0], ns); return ns["LINES"]
def needs():
    d = json.load(open(HERE + "/vo/durs.json")); L = lines(); out = {}
    for i, (t, shots, o) in enumerate(L):
        for sh in shots:
            if sh[0].startswith("k25_"): out.setdefault(sh[0], []).append((i, round(d[i] + o.get("gap", 0.45) + 0.3, 2)))
    return out

def plan():
    nd = needs(); allo = {}
    for name, ws in WIN.items():
        tot = sum(b - a for _, a, b in ws); t = 0.0
        for i, n in nd[name]: allo[f"{name}|{i}"] = round(t, 1); t += n
        assert t <= tot, (name, t, tot)
        base = round(t + 0.5, 1); allo[name + "|bg"] = base
        print(name, "composite", round(tot, 1), "s, lines use", round(t, 1), "s, spare", round(tot - t, 1), "s, bg base", base, "fits cards:", int((tot - base) // CARD_SPAN))
    json.dump(allo, open(HERE + "/k25_offsets.json", "w"), indent=1); return allo

def apply():
    allo = plan(); s = open(HERE + "/episode.py").read(); L = lines()
    seq = [(i, sh[0]) for i, (t, shots, o) in enumerate(L) for sh in shots if sh[0].startswith("k25_")]; it = iter(seq)
    def sub(m):
        i, c = next(it); assert c == m.group(1), (c, m.group(1)); return f'C("{c}", {allo[f"{c}|{i}"]})'
    s = re.sub(r'C\("(k25_\w+)", [0-9.]+\)', sub, s)
    bgs = ", ".join(f'("{k}", {allo[k + "|bg"]})' for k in ["k25_dec7", "k25_navy", "k25_ship", "k25_yard", "k25_oki"])
    s = re.sub(r"_BGS = \[.*?\]\n", "_BGS = [" + bgs + f"]  # per-card spare offsets: base + {CARD_SPAN} s * (use number of that composite)\n", s, flags=re.S)
    open(HERE + "/episode.py", "w").write(s); print("patched episode.py")

def flashes(k, ss, d):
    """frame ranges (n0, n1) on the 30p stream (relative to the segment start) that are short white flicker spikes"""
    p = subprocess.run(["nice", "-n", "10", "ffmpeg", "-nostdin", "-v", "error", "-ss", f"{ss}", "-i", f"{DL}/{FILMS[k][0]}", "-t", f"{d}", "-vf", "fps=30,scale=80:45,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    m = np.frombuffer(p, np.uint8).reshape(-1, 45, 80).astype(float).mean((1, 2)); n = len(m); out = []; i = 6
    while i < n - 1:
        base = np.median(m[max(0, i - 7):i - 2])
        if m[i] > base + 28 and m[i] > 150:
            j = i
            while j < n and m[j] > base + 18 and j - i < 9: j += 1
            if j < n and j - i <= 8 and m[min(n - 1, j + 1)] < base + 22: out.append((max(1, i - 1), j)); i = j + 2; continue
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
    for p in (f"{OUT}/clips.json", f"{REPO}/clips.json"):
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
    wp = f"{OUT}/k25_windows.json"; w = json.load(open(wp)) if os.path.exists(wp) else {}; w[name] = wl; json.dump(w, open(wp, "w"), indent=1)
    print("made", name, round(t, 1), "s", flush=True)

if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "plan": plan(); sys.exit()
    if a and a[0] == "apply": apply(); sys.exit()
    for n in (a or list(WIN)): build(n)
