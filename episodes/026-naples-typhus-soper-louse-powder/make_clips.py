#!/usr/bin/env python3
"""EP 26 footage composites k26_* (1920x1080, 30p, silent AAC) -> /home/claude/clips/<id>.mp4, registered ({"cuts": []}) in clips.json (clips dir only).
OFFSET LOGIC (as EP 23/24): every footage line takes the NEXT `need` seconds of its composite (need = vo/durs.json[i] + gap + 0.3; no composite second is shown twice).
WIN[composite] = ordered source windows (film, start, end); the composite is their concatenation (lines consume it sequentially, a line may span a splice).
Whatever remains after the last line is the spare tail: the card backgrounds (_BGS in episode.py) get DIFFERENT offsets in it (BG_STEP apart).
Brief white film-flicker frames (periodic ~9.6 s in NPC-16180/16136 etc.) are detected on the 30p stream and replaced by the previous frame (select + fps=30 refills the gap).
ALL footage ILLUSTRATIVE (chips in episode.py). Downloads: archive.org derivative mp4s -> /home/claude/clips/src (PD mark, see footage_plan.md).
Window changes vs plan_offsets.py (contact sheets 2026-12-18): see CHANGES below.
`make_clips.py plan` prints needs/offsets, writes k26_offsets.json; `apply` patches episode.py (C offsets + _BGS); `make_clips.py [ids]` builds one composite after the other."""
import subprocess, sys, os, hashlib, json, re
import numpy as np
DL = "/home/claude/clips/src"; OUT = "/home/claude/clips"; TMP = OUT + "/seg"; HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(HERE + "/../..")
os.makedirs(TMP, exist_ok=True); os.makedirs(OUT, exist_ok=True); W, H = 1920, 1080
# film: (file, active picture x,y,w,h): top 82 % kept (or less) where a burned-in timecode bar sits at the bottom
FILMS = {
 "NPC-4931": ("NPC-4931.mp4", (0, 0, 640, 262)), "NPC-4934": ("NPC-4934.mp4", (0, 0, 640, 262)), "NPC-4935": ("NPC-4935.mp4", (0, 0, 640, 262)),
 "NPC-4933": ("NPC-4933.mp4", (0, 0, 640, 262)), "NPC-1533a": ("NPC-1533a.mp4", (0, 0, 640, 280)), "NPC-1144b": ("NPC-1144b.mp4", (24, 0, 616, 360)),
 "FB-168": ("FB-168.mp4", (0, 0, 640, 360)), "ARC-38981": ("ARC-38981.mp4", (6, 0, 308, 240)), "ARC-24348": ("ARC-24348.mp4", (6, 0, 308, 240))}
WIN = {
 "k26_naples": [("NPC-4931", 180, 330), ("NPC-4934", 12, 110), ("NPC-4935", 17, 120), ("NPC-4931", 340, 500), ("NPC-4934", 150, 260), ("NPC-4935", 150, 300), ("NPC-4935", 340, 450)],
 "k26_civ":    [("NPC-1533a", 11, 76.5), ("ARC-38981", 42.2, 73), ("NPC-1533a", 168.2, 198.9), ("NPC-1533a", 304, 329.3)],
 "k26_port":   [("NPC-1144b", 9, 60), ("ARC-24348", 312, 315), ("NPC-1144b", 62, 130), ("NPC-4933", 13, 60), ("ARC-24348", 385, 400), ("ARC-24348", 447.2, 449.9), ("FB-168", 56, 90), ("NPC-1144b", 135, 200), ("FB-168", 140, 170)]}
CHANGES = """civ: NPC-1533a source ends at 329.9 s; windows 11-76.5 (76.5+ prisoners), 168.2-198.9 (160-168 white haze, 199+ smoke), 304-329.3 refugees; ARC-38981 42.2-73 only (40-42.1 title card) (73+ soldiers/invasion); crop 280 px (timecode bar 284-316).
port: ARC-24348 map/harbour windows were mislocated in the plan (288-302 = bombing, 374-386 = Foggia map): use 312-315 (Naples/Salerno map), 385-400 (Napoli sign, wrecked harbour), 447.2-449.9 (Naples relief map); 305-309 and 420-446 (bodies, white sheet) avoided. NPC-1144b left 24 px vignette cropped."""
CARD_SPAN = 7.5   # spacing of the card-background offsets inside the spare tail
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p"]
def run(c): subprocess.run(["nice", "-n", "10"] + c, check=True)

def lines():
    ns = {}; exec(open(HERE + "/episode.py").read().split("# ---- subtitle display")[0], ns); return ns["LINES"]
def needs():
    d = json.load(open(HERE + "/vo/durs.json")); L = lines(); out = {}
    for i, (t, shots, o) in enumerate(L):
        for sh in shots:
            if sh[0].startswith("k26_"): out.setdefault(sh[0], []).append((i, round(d[i] + max(o.get("gap", 0.45), 1.9) + 0.3, 2)))
    return out

def plan():
    nd = needs(); allo = {}
    for name, ws in WIN.items():
        tot = sum(b - a for _, a, b in ws); t = 0.0
        for i, n in nd[name]: allo[f"{name}|{i}"] = round(t, 1); t += n
        assert t <= tot, (name, t, tot)
        base = round(t + 0.5, 1); allo[name + "|bg"] = base
        print(name, "composite", round(tot, 1), "s, lines use", round(t, 1), "s, spare", round(tot - t, 1), "s, bg base", base, "fits cards:", int((tot - base) // CARD_SPAN))
    json.dump(allo, open(HERE + "/k26_offsets.json", "w"), indent=1); return allo

def apply():
    allo = plan(); s = open(HERE + "/episode.py").read(); L = lines()
    seq = [(i, sh[0]) for i, (t, shots, o) in enumerate(L) for sh in shots if sh[0].startswith("k26_")]; it = iter(seq)
    def sub(m):
        i, c = next(it); assert c == m.group(1), (c, m.group(1)); return f'C("{c}", {allo[f"{c}|{i}"]})'
    s = re.sub(r'C\("(k26_\w+)", [0-9.]+\)', sub, s)
    bgs = ", ".join(f'("{k}", {allo[k + "|bg"]})' for k in ["k26_naples", "k26_civ", "k26_port"])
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
    wp = f"{OUT}/k26_windows.json"; w = json.load(open(wp)) if os.path.exists(wp) else {}; w[name] = wl; json.dump(w, open(wp, "w"), indent=1)
    print("made", name, round(t, 1), "s", flush=True)

if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "plan": plan(); sys.exit()
    if a and a[0] == "apply": apply(); sys.exit()
    for n in (a or list(WIN)): build(n)
