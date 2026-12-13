#!/usr/bin/env python3
"""Find hidden hard cuts inside the k32_* composites (source films with internal seams) and add them to clips.json cuts."""
import json, subprocess, numpy as np, sys
CL = "/home/claude/clips"
def diffs(path):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", path, "-vf", "scale=192:108,format=gray", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    prev, d = None, []
    while True:
        b = p.stdout.read(192 * 108)
        if len(b) < 192 * 108: break
        f = np.frombuffer(b, np.uint8).astype(np.float32)
        if prev is not None: d.append(np.abs(f - prev).mean())
        prev = f
    return np.array(d)
m = json.load(open(f"{CL}/clips.json"))
for name in sys.argv[1:]:
    d = diffs(f"{CL}/{name}.mp4"); med = np.median(d) + 0.5
    idx = [i for i in range(1, len(d) - 1) if d[i] > 4 * med and d[i] > 7 and d[i] >= d[i - 1] and d[i] >= d[i + 1]]
    t = [round((i + 1) / 30.0, 2) for i in idx]
    cuts = sorted(set(m[name]["cuts"] + t))
    # merge cuts closer than 0.15 s
    out = []
    for c in cuts:
        if not out or c - out[-1] > 0.15: out.append(c)
    print(name, "found", t, "->", len(out), "cuts")
    m[name]["cuts"] = out
m2 = json.load(open(f"{CL}/clips.json")); m2.update({n: m[n] for n in sys.argv[1:]}); json.dump(m2, open(f"{CL}/clips.json", "w"), indent=1)
