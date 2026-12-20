#!/usr/bin/env python3
"""EP 28 footage plan: composite windows (film, src start, src end) and sequential allocation of lines -> composite offsets (PLAN ONLY, nothing built).
Prints per-line need and offsets, writes k28_offsets.json; `apply` patches the C("k28_*", offset) literals and _BGS in episode.py.
Word-count estimate only: re-run with the real TTS durations (vo/durs.json) before the build (see make_clips.py of ep 026/027 for the pattern; never rerun `apply` after the build)."""
import importlib.util, json, os, re, sys
EP = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("episode", EP + "/episode.py"); E = importlib.util.module_from_spec(sp); sp.loader.exec_module(E)
# composite -> ordered windows (film, src start, src end) in SOURCE seconds of the archive.org files (see footage_plan.md for ids; contact sheets in /home/claude/w28/cs).
# Stamps on the sheets = real source seconds; tile = step seconds (gorgas 3, TR/Taft 6, story27 30 and 6, thru 8, pair 15, fin19 20, nws21 12): every window is +-(step/2): re-check frame by frame at build (src_cuts.py / motion_check).
WIN = {
 # people and politics: line 5 (Gorgas) must start on the LOC Gorgas film (portrait ~14-17 s, then a train ride)
 "k28_people": [("LOC-GORGAS", 14, 49), ("LOC-TAFT", 18, 106), ("LOC-TRARR", 18, 114), ("LOC-TRSPK", 20, 100), ("LOC-S27", 556, 600)],
 # canal digging, Culebra Cut, locks under construction: line 0 (cold open) starts on the moving train in the cut
 "k28_dig":    [("THRU1912", 24, 70), ("LOC-S27", 830, 846), ("LOC-S27", 859.5, 878), ("LOC-S27", 886, 895.5), ("THRU1912", 112, 232), ("LOC-S27", 896, 918.5), ("LOC-S27", 924.5, 949), ("LOC-S27", 952, 959),
                ("THRU1912", 240, 308), ("LOC-S27", 1004.5, 1068.5), ("LOC-S27", 1111.5, 1153), ("LOC-S27", 1165.5, 1179.5), ("LOC-S27", 1186, 1208), ("LOC-S27", 1211, 1220.5), ("LOC-S27", 1225.5, 1244), ("LOC-S27", 1255, 1266.5), ("PAIR1914", 60, 200)],  # fact-check 2026-12-20: windows re-cut to avoid 1927 intertitles (luma scan): same 44 s / 54 s / 64 s lengths for the first three blocks, so every offset stays valid
 # finished canal, buildings, town, spillway (1919-1921): illustrative of 'the Isthmus', never of 1904-05
 "k28_town":   [("LOC-FIN19", 636, 700), ("LOC-FIN19", 20, 70), ("NWS21", 24, 48), ("LOC-FIN19", 76, 170), ("LOC-FIN19", 178, 190), ("LOC-FIN19", 218, 232),
                ("LOC-FIN19", 256, 270), ("NWS21", 84, 104), ("NWS21", 120, 136)],
 # mosquito-control sequence of the 1927 film (the only such film in our set)
 "k28_san":    [("LOC-S27", 453.5, 458.8), ("LOC-S27", 468.2, 471.3), ("LOC-S27", 478, 488.2), ("LOC-S27", 498.3, 505.3), ("LOC-S27", 513.3, 527.2), ("LOC-S27", 534.3, 539.3)],  # fact-check 2026-12-20: old windows contained 1927 intertitles (luma scan 2 fps); now 44.5 s of footage only; line 19 offset 0.0 unchanged
}
BG_RESERVE = {"k28_people": 45, "k28_dig": 60, "k28_town": 60, "k28_san": 0}   # seconds at the END of the composite kept for card backgrounds (7.5-s steps)
def need(t, gap): return len(t.split()) / 2.58 + gap + 0.3
tot = {k: sum(b - a for _, a, b in v) for k, v in WIN.items()}
pos = {k: 0.0 for k in WIN}; out = {}; rows = []
for i, (t, shots, o) in enumerate(E.LINES):
    for j, sh in enumerate(shots):
        if sh[0].startswith("k28_"):
            n = round(need(t, o.get("gap", 1.9)), 1); out[f"{sh[0]}|{i}"] = round(pos[sh[0]], 1); rows.append((i, sh[0], round(pos[sh[0]], 1), n)); pos[sh[0]] += n
for k in WIN:
    out[k + "|bg"] = round(pos[k] + 1.0, 1)
    print(f"{k}: windows {tot[k]} s, lines use {round(pos[k],1)} s, bg reserve from {round(pos[k]+1.0,1)} ({'OK' if pos[k] + BG_RESERVE[k] <= tot[k] else 'OVER'} vs {BG_RESERVE[k]} s)")
for r in rows: print("line", r[0], r[1], "offset", r[2], "need", r[3])
json.dump(out, open(EP + "/k28_offsets.json", "w"), indent=1)
if len(sys.argv) > 1 and sys.argv[1] == "apply":
    s = open(EP + "/episode.py").read()
    it = iter(rows)
    def sub(m):
        r = next(it); return f'C("{r[1]}", {r[2]})'
    s = re.sub(r'C\("k28_\w+", [0-9.]+\)', sub, s)
    bgs = ", ".join(f'("{k}", {out[k+"|bg"]})' for k in ["k28_dig", "k28_town", "k28_people"])
    s = re.sub(r"_BGS = \[.*?\]", "_BGS = [" + bgs + "]", s, count=1)
    open(EP + "/episode.py", "w").write(s); print("patched")
