#!/usr/bin/env python3
"""EP 24 footage composites k24_* (1920x1080, 30p, silent AAC) -> /home/claude/clips/<id>.mp4, registered ({"cuts": []}) in clips.json.
OFFSET LOGIC (same as EP 23): every footage line takes the NEXT `need` seconds of its composite (need = vo/durs.json[i] + gap + 0.3; no composite second is shown twice).
SPEC[composite] = [(line index, [windows])]; window = (film, start, end|None, limit). The LAST window of a line has end=None and is cut to the seconds
still missing for that line; `limit` = last allowed source second (asserted). A "bg" entry = spare footage (explicit windows only) appended AFTER the lines:
its offset is where the card backgrounds (_BGS in episode.py, blurred under graphics cards) should point, so they never reuse a line's seconds.
`make_clips.py plan` prints needs/ends, writes k24_offsets.json; `apply` patches the C("k24_*", offset) offsets in episode.py; `make_clips.py [ids]` builds.
ALL footage ILLUSTRATIVE (chips in episode.py). Downloads: archive.org derivative mp4s -> /home/claude/dl024 (PD-mark / CC0 films, see footage_plan.md).
Films: lab=Malaria1944 (NARA 13292, 1944 US Public Health Service, 4:3 with film-edge bars + barcode corner: crop-fill, NOT the Pacific)
       hm=HealthEducationAgainstMalaria (1944 PHS, 4:3, US) n35=ARC-38935 n29=ARC-38929 (United News 1942-43, 320x240) a164=ADC-164 (New Georgia 1943)
       p12=NPC-1210a p18=NPC-1840 p42=NPC-4222 (burned-in timecode bar at the bottom: crop the top 280 px) bp=BPR-1130 l67=ARC-657291 (1967 Army, colour)
Rejected after sheets: Malaria1944 190-196 and 222+ (porch family / patients), 224-500 (sick family), 540-558 (examining), HEAM 286-293 and 310+ (children/porch), ARC-38929 98-130 (men tending a casualty), 138-152 (burning hut, body),
 172-222 (stretchers, arm in sling), ARC-38929 63.8-69.4 (burning aircraft), NPC-4222 110-142 (close faces/interviews), BPR-1130 shell bursts 16-34, ARC-657291 130-132 leader, 170-500 dark."""
import subprocess, sys, os, hashlib, json, re
DL = "/home/claude/dl024"; OUT = "/home/claude/clips"; TMP = DL + "/seg"; HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(TMP, exist_ok=True); os.makedirs(OUT, exist_ok=True); W, H = 1920, 1080
FILMS = {  # key: (file, active picture x,y,w,h)
 "lab": ("Malaria1944.mp4", (24, 10, 542, 448)), "hm": ("HEAM.mp4", (6, 0, 632, 480)),
 "n35": ("ARC-38935.mp4", (4, 0, 314, 240)), "n29": ("ARC-38929.mp4", (4, 0, 314, 240)), "a164": ("ADC-164.mp4", (0, 0, 640, 360)),
 "p12": ("NPC-1210a.mp4", (0, 0, 640, 360)), "p18": ("NPC-1840.mp4", (0, 0, 640, 280)), "p42": ("NPC-4222.mp4", (0, 0, 640, 280)),
 "bp": ("BPR-1130.mp4", (16, 0, 608, 360)), "l67": ("ARC-657291.mp4", (6, 0, 630, 480))}
SPEC = {
 "k24_lab": [(0, [("lab", 150.1, 165.0, 0), ("lab", 176.2, None, 188.5)]),
             (13, [("lab", 505.0, None, 534.7)]),
             (15, [("lab", 574.4, 588.6, 0), ("lab", 588.9, 596.4, 0), ("lab", 597.0, None, 604.0)]),
             (16, [("lab", 196.2, 205.0, 0), ("lab", 205.3, 220.5, 0), ("lab", 639.3, None, 646.2)]),
             (19, [("lab", 534.9, 539.74, 0), ("lab", 557.1, None, 569.1)]),
             (28, [("lab", 606.5, 621.8, 0), ("lab", 622.2, None, 639.0)]),
             ("bg", [("lab", 642.3, 646.2, 0), ("lab", 646.4, 657.4, 0)])],
 "k24_news": [(4, [("n35", 59.6, None, 126.0)]),
              (6, [("n35", 91.0, None, 126.0)]),
              (7, [("n29", 47.6, 63.7, 0), ("n29", 69.4, None, 94.7)]),
              (11, [("n29", 153.5, None, 177.7)]),
              (12, [("n29", 224.0, None, 252.9)]),
              (17, [("a164", 0.2, 17.0, 0), ("a164", 30.0, None, 48.4)]),
              (21, [("a164", 36.5, None, 62.5)]),
              (33, [("a164", 63.4, None, 95.8)]),
              (37, [("a164", 84.7, None, 95.8)]),
              ("bg", [("n29", 256.1, 266.0, 0), ("a164", 96.0, 101.5, 0), ("a164", 114.5, 124.5, 0)])],
 "k24_base": [(8, [("p42", 142.2, 160.0, 0), ("p42", 160.7, None, 164.4)]),
              (9, [("p18", 66.0, None, 91.0)]),
              (22, [("p18", 84.5, 101.4, 0), ("p18", 108.95, None, 125.0)]),
              (32, [("p12", 20.3, 31.3, 0), ("bp", 42.1, None, 54.5)]),
              (36, [("p18", 52.7, 58.7, 0), ("p18", 125.2, None, 131.8)]),
              ("bg", [("p12", 0.2, 16.4, 0), ("p42", 165.1, 172.4, 0), ("p18", 59.0, 65.8, 0)])],
 "k24_home": [(23, [("hm", 152.6, 172.3, 0), ("hm", 172.9, None, 177.6)]),
              (26, [("hm", 260.0, 268.0, 0), ("hm", 310.3, 314.7, 0), ("hm", 275.0, 283.0, 0), ("hm", 283.1, None, 287.4)]),
              (29, [("hm", 178.0, 191.2, 0), ("hm", 220.8, None, 229.5)]),
              ("bg", [("hm", 196.8, 201.0, 0), ("hm", 203.3, 208.7, 0), ("hm", 208.8, 219.7, 0), ("hm", 229.6, 245.3, 0)])],
 "k24_later": [(34, [("l67", 132.6, None, 168.8)]),
               (35, [("l67", 156.0, 168.8, 0), ("l67", 510.0, None, 528.9)]),
               ("bg", [("l67", 545.0, 548.9, 0)])]}
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p"]
def run(c): subprocess.run(["nice", "-n", "10"] + c, check=True)

def lines():
    ns = {}; exec(open(HERE + "/episode.py").read().split("# ---- subtitle display")[0], ns); return ns["LINES"]
def need(i):
    d = json.load(open(HERE + "/vo/durs.json")); return round(d[i] + lines()[i][2].get("gap", 0.45) + 0.3, 2)

def windows(name):
    out = []; t = 0.0; offs = {}
    for li, ws in SPEC[name]:
        if li == "bg":
            n = sum(b - a for k, a, b, lim in ws)
        else:
            n = need(li)
        offs[li] = round(t, 2); got = 0.0
        for k, a, b, lim in ws:
            if b is None: b = round(a + n - got, 3); assert b <= lim + 1e-6, (name, li, k, a, b, lim)
            out.append((k, a, b)); got += b - a
        assert abs(got - n) < 0.01, (name, li, got, n)
        t += n
    return out, offs, t

def seg_film(k, ss, d, out):
    fn, (ax, ay, aw, ah) = FILMS[k]
    cw = aw; ch = cw * 9 / 16
    if ch > ah: ch = ah; cw = ch * 16 / 9
    cw = int(cw) // 2 * 2; ch = int(ch) // 2 * 2
    x = int(ax + 0.5 * (aw - cw)); y = int(ay + 0.5 * (ah - ch))
    vf = f"framerate=fps=30,crop={cw}:{ch}:{x}:{y},scale={W}:{H}:flags=lanczos,unsharp=5:5:0.5,setsar=1,format=yuv420p"
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{ss}", "-i", f"{DL}/{FILMS[k][0]}", "-t", f"{d}", "-vf", vf, "-r", "30", "-an"] + ENC + [out])

def register(name):
    p = f"{OUT}/clips.json"; m = json.load(open(p)); m[name] = {"cuts": []}; json.dump(m, open(p, "w"), indent=1)

def build(name):
    ws, offs, tot = windows(name); segs = []; t = 0.0; wl = []
    for k, a, b in ws:
        d = round(b - a, 3); key = hashlib.md5(repr((k, a, b)).encode()).hexdigest()[:8]; out = f"{TMP}/{name}_{len(segs)}_{key}.mp4"
        if not os.path.exists(out): seg_film(k, a, d, out)
        segs.append(out); wl.append([round(t, 2), k, a, b]); t += d
    lst = f"{TMP}/{name}.txt"; open(lst, "w").write("".join(f"file '{p}'\n" for p in segs))
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
         "-shortest", "-c:v", "copy", "-c:a", "aac", "-b:a", "64k", f"{OUT}/{name}.mp4"])
    register(name)
    wp = f"{OUT}/k24_windows.json"; w = json.load(open(wp)) if os.path.exists(wp) else {}; w[name] = wl; json.dump(w, open(wp, "w"), indent=1)
    print("made", name, round(t, 1), "s", flush=True)

def plan():
    allo = {}
    for n in SPEC:
        ws, offs, tot = windows(n); print(n, round(tot, 1), "s", offs, [(k, a, b) for k, a, b in ws])
        for li, o in offs.items(): allo[f"{n}|{li}"] = o
    json.dump(allo, open(HERE + "/k24_offsets.json", "w"), indent=1)
    bgs = {n: allo[f"{n}|bg"] for n in SPEC if f"{n}|bg" in allo}; print("SPARE (card background) start offsets:", bgs); return allo

def apply():
    allo = plan(); src = open(HERE + "/episode.py").read().split("\n"); out = []
    idx = -1
    for ln in src:
        if re.match(r'^ \("', ln): idx += 1
        m = re.search(r'C\("(k24_\w+)", ([0-9.]+)\)', ln)
        if m:
            key = f"{m.group(1)}|{idx}"; assert key in allo, key
            ln = ln.replace(m.group(0), f'C("{m.group(1)}", {allo[key]})')
        out.append(ln)
    open(HERE + "/episode.py", "w").write("\n".join(out))

if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "plan": plan(); sys.exit()
    if a and a[0] == "apply": apply(); sys.exit()
    for n in (a or list(SPEC)): build(n)
