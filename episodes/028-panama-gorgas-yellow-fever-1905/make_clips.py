#!/usr/bin/env python3
"""EP 28 footage composites k28_dig / k28_town / k28_people / k28_san (1920x1080, 30p, silent AAC) -> /home/claude/clips/<id>.mp4, registered ({"cuts": []}) in clips.json (clips dir only).
Offset logic as EP 27: every footage line takes the NEXT `need` seconds of its composite (need = vo/durs.json[i] + max(gap,1.9) + 0.3). Spare tail = card backgrounds (_BGS in episode.py).
`make_clips.py plan` prints needs/offsets, writes k28_offsets.json; `apply` patches episode.py ONCE (never after the build); `make_clips.py [ids]` builds composites one after the other.
ALL footage ILLUSTRATIVE (chips in episode.py). Windows = plan_offsets.py / footage_plan.md (fact-checked 2026-12-20). 4:3 LOC films are cropped to 16:9 with a top bias (YB) so faces stay in frame."""
import subprocess, sys, os, hashlib, json, re
import numpy as np
DL = "/home/claude/clips/src"; OUT = "/home/claude/clips"; TMP = OUT + "/seg"; HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(HERE + "/../..")
os.makedirs(TMP, exist_ok=True); os.makedirs(OUT, exist_ok=True); W, H = 1920, 1080
# film: (file, active picture x,y,w,h, y-bias 0=top .. 1=bottom of the 4:3 -> 16:9 crop)
FILMS = {
 "LOC-GORGAS": ("LOC-GORGAS.mp4", (0, 0, 1440, 1080), 0.0), "LOC-TAFT": ("LOC-TAFT.mp4", (0, 0, 1440, 1080), 0.3), "LOC-TRARR": ("LOC-TRARR.mp4", (0, 0, 1440, 1080), 0.3),
 "LOC-TRSPK": ("LOC-TRSPK.mp4", (0, 0, 1440, 1080), 0.3), "LOC-S27": ("LOC-S27.mp4", (0, 0, 1440, 1080), 0.4), "LOC-FIN19": ("LOC-FIN19.mp4", (0, 0, 1440, 1080), 0.4),
 "THRU1912": ("THRU1912.mp4", (0, 0, 640, 480), 0.4), "PAIR1914": ("PAIR1914.mp4", (0, 0, 640, 480), 0.4), "NWS21": ("NWS21.mp4", (0, 0, 654, 480), 0.4)}
WIN = {
 "k28_people": [("LOC-GORGAS", 14, 48.6), ("LOC-TAFT", 18, 103.5), ("LOC-TRARR", 18, 88.5), ("LOC-TRSPK", 20, 100), ("LOC-S27", 556, 600)],
 "k28_dig":    [("THRU1912", 24, 70), ("LOC-S27", 830, 846), ("LOC-S27", 859.5, 878), ("LOC-S27", 886, 895.5), ("THRU1912", 112, 232), ("LOC-S27", 896, 918.5), ("LOC-S27", 924.5, 949), ("LOC-S27", 952, 959),
                ("THRU1912", 240, 308), ("LOC-S27", 1004.5, 1068.5), ("LOC-S27", 1111.5, 1153), ("LOC-S27", 1165.5, 1179.5), ("LOC-S27", 1186, 1208), ("LOC-S27", 1211, 1220.5), ("LOC-S27", 1225.5, 1244), ("LOC-S27", 1255, 1266.5), ("PAIR1914", 60, 200)],
 "k28_town":   [("LOC-FIN19", 636, 700), ("LOC-FIN19", 20, 70), ("NWS21", 24, 37.5), ("LOC-FIN19", 76, 170), ("LOC-FIN19", 178, 190), ("LOC-FIN19", 218, 232), ("LOC-FIN19", 256, 270), ("NWS21", 84, 102.5), ("NWS21", 120, 131)],
 "k28_san":    [("LOC-S27", 453.5, 458.8), ("LOC-S27", 468.2, 471.3), ("LOC-S27", 478, 488.2), ("LOC-S27", 498.3, 505.3), ("LOC-S27", 513.3, 527.2), ("LOC-S27", 534.3, 539.3)]}
CHANGES = """people: Gorgas film ends 48.6 (black at 48.8-49), TRARR ends 88.5 (black at ~89 and ~108.6 in that film); town: NWS21 windows cut before the Pathe intertitles (24-37.5, 84-102.5, 120-131; Goethals title card at ~38 s, Gatun card ~103 s, Aden card ~133 s); people: LOC-TAFT window ends 103.5 (jungle ruins start ~104 s, not 108); 4:3 LOC/NARA films cropped 16:9 with a top bias (Gorgas 0.0)"""
CARD_SPAN = 7.5   # spacing of the card-background offsets inside the spare tail
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p"]
def run(c): subprocess.run(["nice", "-n", "10"] + c, check=True)

def lines():
    ns = {}; exec(open(HERE + "/episode.py").read().split("# ---- subtitle display")[0], ns); return ns["LINES"]
def needs():
    d = json.load(open(HERE + "/vo/durs.json")); L = lines(); out = {}
    for i, (t, shots, o) in enumerate(L):
        for sh in shots:
            if sh[0].startswith("k28_"): out.setdefault(sh[0], []).append((i, round(d[i] + max(o.get("gap", 0.45), 1.9) + 0.3, 2)))
    return out

def plan(verbose=False):
    nd = needs(); allo = {}
    for name, ws in WIN.items():
        tot = sum(b - a for _, a, b in ws); t = 0.0
        for i, n in nd[name]: allo[f"{name}|{i}"] = round(t, 1); t += n
        assert t <= tot, (name, t, tot)
        base = round(t + 0.5, 1); allo[name + "|bg"] = base
        print(name, "composite", round(tot, 1), "s, lines use", round(t, 1), "s, spare", round(tot - t, 1), "s, bg base", base, "fits cards:", int((tot - base) // CARD_SPAN))
    json.dump(allo, open(HERE + "/k28_offsets.json", "w"), indent=1)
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
    seq = [(i, sh[0]) for i, (t, shots, o) in enumerate(L) for sh in shots if sh[0].startswith("k28_")]; it = iter(seq)
    def sub(m):
        i, c = next(it); assert c == m.group(1), (c, m.group(1)); return f'C("{c}", {allo[f"{c}|{i}"]})'
    s = re.sub(r'C\("(k28_\w+)", [0-9.]+\)', sub, s)
    bgs = ", ".join(f'("{k}", {allo[k + "|bg"]})' for k in ["k28_dig", "k28_town", "k28_people"])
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
    fn, (ax, ay, aw, ah), yb = FILMS[k]
    cw = aw; ch = cw * 9 / 16
    if ch > ah: ch = ah; cw = ch * 16 / 9
    cw = int(cw) // 2 * 2; ch = int(ch) // 2 * 2
    x = int(ax + 0.5 * (aw - cw)); y = int(ay + yb * (ah - ch)) // 2 * 2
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
    wp = f"{OUT}/k28_windows.json"; w = json.load(open(wp)) if os.path.exists(wp) else {}; w[name] = wl; json.dump(w, open(wp, "w"), indent=1)
    print("made", name, round(t, 1), "s", flush=True)

if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "plan": plan(True); sys.exit()
    if a and a[0] == "apply": apply(); sys.exit()
    for n in (a or list(WIN)): build(n)
