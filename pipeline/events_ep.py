#!/usr/bin/env python3
"""events.json for tools/cinema/sound_design.py from an episode's timing.json (chapters, title, stats, docs, maps, reveals).
usage: events_ep.py <episode_dir> [reveal_line_substring ...]   -> <ep>/events.json"""
import json, os, sys, importlib.util
EP = os.path.abspath(sys.argv[1]); REV = sys.argv[2:]
spec = importlib.util.spec_from_file_location("episode", f"{EP}/episode.py"); E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
T = json.load(open(f"{EP}/timing.json")); S = T["starts"]
ev = [{"t": 0.0, "type": "open"}]
nch = 0
for i, (txt, shots, o) in enumerate(E.LINES):
    names = [s[0] for s in shots]; t = round(S[i], 2)
    if "g:title" in names: ev.append({"t": t, "type": "chapter"})
    elif "g:chapter" in names:
        nch += 1; ev.append({"t": t, "type": "chapter"})
    if any(r in txt for r in REV): ev.append({"t": round(t + 0.2, 2), "type": "reveal", "strength": 1})
    if "g:stat" in names or "g:phases" in names or "g:cards3" in names or "g:steps" in names: ev.append({"t": round(t + 0.3, 2), "type": "number"})
    if "g:doc" in names or "g:quote" in names: ev.append({"t": round(t + 0.3, 2), "type": "doc"})
ev.sort(key=lambda e: e["t"])
json.dump({"duration": round(T["total"], 2), "events": ev}, open(f"{EP}/events.json", "w"), indent=1)
print(len(ev), "events,", nch, "chapters")
