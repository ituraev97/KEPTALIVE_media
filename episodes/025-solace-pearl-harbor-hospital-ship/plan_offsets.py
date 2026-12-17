#!/usr/bin/env python3
"""EP 25 footage plan: composite windows (film, src start, src end) and sequential allocation of lines -> composite offsets (PLAN ONLY, nothing built).
Prints per-line need and offsets, writes k25_offsets.json; `apply` patches the C("k25_*", offset) literals and _BGS in episode.py."""
import importlib.util, json, os, re, sys
EP = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("episode", EP + "/episode.py"); E = importlib.util.module_from_spec(sp); sp.loader.exec_module(E)
# composite -> ordered windows (film, start, end); bottom timecode bar of NPC films is cropped at build (top 82 %)
WIN = {
 "k25_dec7": [("NPC-1730", 36, 67), ("NPC-1730", 0, 27), ("NPC-1730", 90, 126), ("NPC-1730", 150, 166), ("NPC-1730", 72, 90), ("NPC-1730", 126, 140)],
 "k25_yard": [("NPC-16180", 0, 45), ("NPC-16180", 48, 88), ("NPC-16180", 96, 166), ("NPC-16136", 0, 36), ("NPC-16136", 108, 150), ("NPC-16136", 216, 260), ("NPC-16136", 396, 420), ("NPC-16136", 306, 324)],
 "k25_ship": [("NPC-8519", 36, 52), ("NPC-8519", 96, 150), ("NPC-7346", 6, 54), ("NPC-7346", 84, 96), ("NPC-7346", 120, 150), ("NPC-8519", 198, 216), ("NPC-7346", 198, 215)],
 "k25_navy": [("NPC-11588", 54, 78), ("NPC-11588", 96, 118), ("NPC-11588", 126, 136), ("NPC-11047", 0, 34), ("NPC-11047", 102, 136), ("NPC-1510", 231, 253), ("NPC-11047", 187, 240), ("NPC-11588", 192, 210), ("NPC-11047", 289, 306), ("NPC-1510", 352, 374)],
 "k25_oki": [("NPC-11180", 0, 80), ("NPC-11180", 90, 170), ("NPC-11180", 240, 330), ("NPC-7511", 105, 126), ("NPC-7511", 375, 392)],
}
BG_RESERVE = {"k25_dec7": 24, "k25_yard": 40, "k25_ship": 30, "k25_navy": 40, "k25_oki": 40}   # seconds at the END of the composite kept for card backgrounds
def need(t, gap): return len(t.split()) / 2.58 + gap + 0.3
tot = {k: sum(b - a for _, a, b in v) for k, v in WIN.items()}
pos = {k: 0.0 for k in WIN}; out = {}; rows = []
for i, (t, shots, o) in enumerate(E.LINES):
    for j, sh in enumerate(shots):
        if sh[0].startswith("k25_"):
            n = round(need(t, o.get("gap", 1.9)), 1); out[f"{sh[0]}|{i}"] = round(pos[sh[0]], 1); rows.append((i, sh[0], round(pos[sh[0]], 1), n)); pos[sh[0]] += n
for k in WIN:
    out[k + "|bg"] = round(pos[k] + 1.0, 1)
    print(f"{k}: windows {tot[k]} s, lines use {round(pos[k],1)} s, bg reserve from {round(pos[k]+1.0,1)} ({'OK' if pos[k] + BG_RESERVE[k] <= tot[k] else 'OVER'} vs {BG_RESERVE[k]} s)")
for r in rows: print("line", r[0], r[1], "offset", r[2], "need", r[3])
json.dump(out, open(EP + "/k25_offsets.json", "w"), indent=1)
if len(sys.argv) > 1 and sys.argv[1] == "apply":
    s = open(EP + "/episode.py").read()
    for i, (t, shots, o) in enumerate(E.LINES): pass
    # patch literals in order of appearance
    it = iter([r for r in rows]); 
    def sub(m):
        r = next(it); return f'C("{r[1]}", {r[2]})'
    s = re.sub(r'C\("k25_\w+", [0-9.]+\)', sub, s)
    bgs = ", ".join(f'("{k}", {out[k+"|bg"]})' for k in ["k25_dec7", "k25_navy", "k25_ship", "k25_yard", "k25_oki"])
    s = re.sub(r"_BGS = \[.*?\]\n", "_BGS = [" + bgs + "]\n", s, flags=re.S)
    open(EP + "/episode.py", "w").write(s); print("patched")
