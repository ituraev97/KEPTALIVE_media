#!/usr/bin/env python3
"""EP 27 footage plan: composite windows (film, src start, src end) and sequential allocation of lines -> composite offsets (PLAN ONLY, nothing built).
Prints per-line need and offsets, writes k27_offsets.json; `apply` patches the C("k27_*", offset) literals and _BGS in episode.py.
Word-count estimate only: re-run with the real TTS durations (vo/durs.json) before the build (see make_clips.py of ep 026 for the pattern)."""
import importlib.util, json, os, re, sys
EP = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("episode", EP + "/episode.py"); E = importlib.util.module_from_spec(sp); sp.loader.exec_module(E)
# composite -> ordered windows (film, start, end) in SOURCE seconds of the archive.org derivative mp4 review copies; contact sheets in /home/claude/w27/cs
# (stamps = real source seconds, +-step/2 precision: re-check frame by frame at build with src_cuts.py / motion_check)
WIN = {
 "k27_air":    [("CF-0576", 13, 47), ("CF-0576", 65, 100), ("FC-150", 8, 62), ("FC-150", 280, 345), ("AN22-BurmaOutpost", 5, 35), ("ARC-39019", 70, 136), ("FC-150", 352, 410),
                ("ARC-39046", 284, 330), ("CF-0576", 195, 240), ("CF-0576", 273, 300), ("CF-0576", 325, 345), ("CF-0576", 416, 440)],
 "k27_jungle": [("ADC-1663a", 0, 60), ("ADC-1663a", 120, 134), ("ADC-1663a", 162, 190), ("ADC-1663a", 216, 232), ("ADC-3224a", 56, 184), ("ADC-3224a", 192, 236),
                ("AN22-BurmaOutpost", 35, 60), ("AN22-BurmaOutpost", 80, 100), ("AN22-BurmaOutpost", 130, 195), ("ADC-1686", 40, 75), ("ADC-1686", 160, 250), ("ADC-1686", 280, 340)],
 "k27_supply": [("ADC-5144", 192, 252), ("ADC-5144", 324, 372), ("ADC-2731", 12, 40), ("ADC-2731", 264, 300), ("ADC-2731", 312, 360), ("ADC-5144", 384, 416), ("ADC-2731", 384, 400),
                ("ADC-5144", 432, 468), ("ADC-2731", 432, 470), ("ADC-2731", 492, 530)],
}
BG_RESERVE = {"k27_air": 55, "k27_jungle": 55, "k27_supply": 45}   # seconds at the END of the composite kept for card backgrounds (one 7.5-s step per card)
def need(t, gap): return len(t.split()) / 2.58 + gap + 0.3
tot = {k: sum(b - a for _, a, b in v) for k, v in WIN.items()}
pos = {k: 0.0 for k in WIN}; out = {}; rows = []
for i, (t, shots, o) in enumerate(E.LINES):
    for j, sh in enumerate(shots):
        if sh[0].startswith("k27_"):
            n = round(need(t, o.get("gap", 1.9)), 1); out[f"{sh[0]}|{i}"] = round(pos[sh[0]], 1); rows.append((i, sh[0], round(pos[sh[0]], 1), n)); pos[sh[0]] += n
for k in WIN:
    out[k + "|bg"] = round(pos[k] + 1.0, 1)
    print(f"{k}: windows {tot[k]} s, lines use {round(pos[k],1)} s, bg reserve from {round(pos[k]+1.0,1)} ({'OK' if pos[k] + BG_RESERVE[k] <= tot[k] else 'OVER'} vs {BG_RESERVE[k]} s)")
for r in rows: print("line", r[0], r[1], "offset", r[2], "need", r[3])
json.dump(out, open(EP + "/k27_offsets.json", "w"), indent=1)
if len(sys.argv) > 1 and sys.argv[1] == "apply":
    s = open(EP + "/episode.py").read()
    it = iter(rows)
    def sub(m):
        r = next(it); return f'C("{r[1]}", {r[2]})'
    s = re.sub(r'C\("k27_\w+", [0-9.]+\)', sub, s)
    bgs = ", ".join(f'("{k}", {out[k+"|bg"]})' for k in ["k27_air", "k27_jungle", "k27_supply"])
    s = re.sub(r"_BGS = \[.*?\]", "_BGS = [" + bgs + "]", s, count=1)
    open(EP + "/episode.py", "w").write(s); print("patched")
