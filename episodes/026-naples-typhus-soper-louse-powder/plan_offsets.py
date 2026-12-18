#!/usr/bin/env python3
"""EP 26 footage plan: composite windows (film, src start, src end) and sequential allocation of lines -> composite offsets (PLAN ONLY, nothing built).
Prints per-line need and offsets, writes k26_offsets.json; `apply` patches the C("k26_*", offset) literals and _BGS in episode.py."""
import importlib.util, json, os, re, sys
EP = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("episode", EP + "/episode.py"); E = importlib.util.module_from_spec(sp); sp.loader.exec_module(E)
# composite -> ordered windows (film, start, end) in SOURCE seconds (review copies, contact sheets in /home/claude/w26/cs; +-step/2 precision: re-check frame by frame at build)
# bottom burned-in timecode bars (NPC-4931/4934/4935/4933/1144b, NPC-1533a) are cropped at build (crop-fill to 16:9, top ~84 %)
WIN = {
 "k26_naples": [("NPC-4931", 180, 330), ("NPC-4934", 12, 110), ("NPC-4935", 17, 120), ("NPC-4931", 340, 500), ("NPC-4934", 150, 260), ("NPC-4935", 150, 300), ("NPC-4935", 340, 450)],
 "k26_civ":    [("NPC-1533a", 11, 75), ("ARC-38981", 40, 100), ("NPC-1533a", 160, 190), ("NPC-1533a", 320, 345)],
 "k26_port":   [("NPC-1144b", 9, 60), ("ARC-24348", 288, 302), ("NPC-1144b", 62, 130), ("NPC-4933", 13, 60), ("ARC-24348", 374, 386), ("FB-168", 56, 90), ("NPC-1144b", 135, 200), ("FB-168", 140, 170)],
}
BG_RESERVE = {"k26_naples": 40, "k26_civ": 40, "k26_port": 55}   # seconds at the END of the composite kept for card backgrounds
def need(t, gap): return len(t.split()) / 2.58 + gap + 0.3
tot = {k: sum(b - a for _, a, b in v) for k, v in WIN.items()}
pos = {k: 0.0 for k in WIN}; out = {}; rows = []
for i, (t, shots, o) in enumerate(E.LINES):
    for j, sh in enumerate(shots):
        if sh[0].startswith("k26_"):
            n = round(need(t, o.get("gap", 1.9)), 1); out[f"{sh[0]}|{i}"] = round(pos[sh[0]], 1); rows.append((i, sh[0], round(pos[sh[0]], 1), n)); pos[sh[0]] += n
for k in WIN:
    out[k + "|bg"] = round(pos[k] + 1.0, 1)
    print(f"{k}: windows {tot[k]} s, lines use {round(pos[k],1)} s, bg reserve from {round(pos[k]+1.0,1)} ({'OK' if pos[k] + BG_RESERVE[k] <= tot[k] else 'OVER'} vs {BG_RESERVE[k]} s)")
for r in rows: print("line", r[0], r[1], "offset", r[2], "need", r[3])
json.dump(out, open(EP + "/k26_offsets.json", "w"), indent=1)
if len(sys.argv) > 1 and sys.argv[1] == "apply":
    s = open(EP + "/episode.py").read()
    it = iter(rows)
    def sub(m):
        r = next(it); return f'C("{r[1]}", {r[2]})'
    s = re.sub(r'C\("k26_\w+", [0-9.]+\)', sub, s)
    bgs = ", ".join(f'("{k}", {out[k+"|bg"]})' for k in ["k26_naples", "k26_civ", "k26_port"])
    s = re.sub(r"_BGS = \[.*?\]\n", "_BGS = [" + bgs + "]\n", s, flags=re.S)
    open(EP + "/episode.py", "w").write(s); print("patched")
