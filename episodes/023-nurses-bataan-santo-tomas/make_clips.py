#!/usr/bin/env python3
"""EP 23 footage composites k23_* (1920x1080, 30p, silent AAC) -> /home/claude/clips/<id>.mp4, registered ({"cuts": []}) in clips.json.
OFFSET LOGIC: every footage line takes the NEXT `need` seconds of its composite (need = vo/durs.json[i] + gap + 0.3; no composite second is shown twice).
SPEC[composite] = [(line index, [windows])]; window = (film, start, end|None, limit). The LAST window of a line has end=None and is cut to the seconds
still missing for that line, so each line's slot is exactly filled and the window order = the line order. `limit` = last allowed source second (asserted).
`make_clips.py plan` prints needs/ends and writes k23_offsets.json; `apply` patches the C(...) offsets in episode.py from it; `make_clips.py [ids]` builds.
ALL footage ILLUSTRATIVE (chips in episode.py). Downloads: archive.org derivatives -> /home/claude/dl023 (PD-mark films, see footage_plan.md).
Films: lb=RescuePrisonersLosBanos hn=NursesInterviewedInHonolulu n11=NPC-11138 n86=NPC-8609(dropped: flat green haze) a33=ADC-3352 a19=ADC-1916b a53=ARC-39053 a51=ARC-39051
       un=1945-03-01_Santo_Tomas_Prisoners_Liberated(Universal newsreel) c3b=ADC-3491b s38=ARC-38909. Rejected after sheets: ARC-39051 mostly (street fighting/prisoners), NPC-7719 (burned TC, hazy), ADC-3491a, BPR-1083 (not needed).
Los Banos film: NOT the paratrooper drop; line 0 sits on the aerial of the camp area. Honolulu lines 34/35 sit on the seated-group wide shots, not close faces."""
import subprocess, sys, os, hashlib, json, re
DL = "/home/claude/dl023"; OUT = "/home/claude/clips"; TMP = DL + "/seg"; HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(TMP, exist_ok=True); os.makedirs(OUT, exist_ok=True); W, H = 1920, 1080
FILMS = {  # key: (file, active picture x,y,w,h)
 "lb": ("RescuePrisonersLosBanos.mp4", (0, 0, 640, 472)), "hn": ("NursesInterviewedInHonolulu.mp4", (26, 0, 686, 480)),
 "n11": ("NPC-11138.mp4", (0, 0, 640, 360)), "n86": ("NPC-8609.mp4", (0, 0, 640, 360)), "a33": ("ADC-3352.mp4", (0, 0, 640, 360)),
 "a19": ("ADC-1916b.mp4", (0, 0, 640, 360)), "a53": ("ARC-39053.mp4", (0, 0, 640, 360)), "a51": ("ARC-39051.mp4", (0, 0, 640, 360)),
 "un": ("Santo_Tomas_Univ.mp4", (0, 0, 600, 480)), "c3b": ("ADC-3491b.mp4", (0, 0, 640, 360)), "s38": ("ARC-38909.mp4", (0, 0, 640, 360))}
SPEC = {
 "k23_losbanos": [(0, [("lb", 550, 570, 0), ("lb", 586, None, 596)]),
                  (1, [("lb", 4, 30, 0), ("lb", 32, None, 36.5)]),
                  (28, [("lb", 36, 47, 0), ("lb", 88, None, 103)]),
                  (29, [("lb", 104, None, 131)]),
                  (30, [("lb", 123, 131, 0), ("lb", 626, None, 638)]),
                  (39, [("lb", 591, None, 598)])],
 "k23_honolulu": [(33, [("hn", 6, None, 34)]), (34, [("hn", 165, None, 182.5)]), (35, [("hn", 182, None, 215)]), (37, [("hn", 36, None, 70)])],
 "k23_manila": [(4, [("a51", 456, 476, 0), ("a51", 389, None, 397.2)]),
                (5, [("un", 0, 4, 0), ("un", 24, 36, 0), ("un", 40, 48, 0), ("a51", 416, None, 423)]),
                (27, [("un", 8, 20, 0), ("un", 76, 80, 0), ("un", 48, None, 51.9)])],
 "k23_camp": [(21, [("c3b", 0, 12, 0), ("c3b", 18, None, 36)]),
              (22, [("c3b", 34.5, 37.5, 0), ("c3b", 48, 56, 0), ("c3b", 66, None, 82)]),
              (23, [("c3b", 82, None, 112)]),
              (24, [("c3b", 114, 126, 0), ("c3b", 132, None, 150)]),
              (25, [("c3b", 150, None, 190)])],
 "k23_sea": [(14, [("s38", 24, 30, 0), ("s38", 36, None, 51)]), (36, [("s38", 128, 139, 0), ("s38", 112, None, 118)])],
 "k23_corr45": [(7, [("n11", 0, 5, 0), ("n11", 42, 58, 0), ("a53", 250, None, 262)]),
                (9, [("a53", 192, None, 215)]),
                (10, [("a53", 160, 168, 0), ("n11", 312, None, 323)]),
                (11, [("a33", 136, None, 160)]),
                (13, [("a19", 5, None, 30)]),
                (15, [("a53", 224, None, 240)]),
                (17, [("a53", 257, None, 286)]),
                (18, [("n11", 162, None, 186)]),
                (38, [("a53", 170, None, 182)])]}
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p"]
def run(c): subprocess.run(["nice", "-n", "10"] + c, check=True)

def lines():
    ns = {}; exec(open(HERE + "/episode.py").read().split("# ---- subtitle display")[0], ns); return ns["LINES"]
def need(i):
    d = json.load(open(HERE + "/vo/durs.json")); return round(d[i] + lines()[i][2].get("gap", 0.45) + 0.3, 2)

def windows(name):
    out = []; t = 0.0; offs = {}
    for li, ws in SPEC[name]:
        n = need(li); offs[li] = round(t, 2); got = 0.0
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
    wp = f"{OUT}/k23_windows.json"; w = json.load(open(wp)) if os.path.exists(wp) else {}; w[name] = wl; json.dump(w, open(wp, "w"), indent=1)
    print("made", name, round(t, 1), "s", flush=True)

def plan():
    allo = {}
    for n in SPEC:
        ws, offs, tot = windows(n); print(n, round(tot, 1), "s", offs, [(k, a, b) for k, a, b in ws])
        for li, o in offs.items(): allo[f"{n}|{li}"] = o
    json.dump(allo, open(HERE + "/k23_offsets.json", "w"), indent=1); return allo

def apply():
    allo = plan(); src = open(HERE + "/episode.py").read().split("\n"); L = lines(); out = []
    # map entries in file order to line indices: lines whose text starts at ' ("' ; C( calls appear on the line after the text
    idx = -1
    for ln in src:
        if re.match(r'^ \("', ln): idx += 1
        m = re.search(r'C\("(k23_\w+)", ([0-9.]+)\)', ln)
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
