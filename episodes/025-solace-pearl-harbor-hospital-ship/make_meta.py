import json, re, importlib.util
src = open("episode.py").read(); T = json.load(open("timing.json")); st = T["starts"]
s = importlib.util.spec_from_file_location("e", "episode.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
def ts(x): x = int(x); return f"{x//60}:{x%60:02d}"
caps = re.findall(r'G\("chapter", case="[^"]*", n="([IVX]+)", t="([^"]+)"\)', src)
idx = [i for i, (t, sh, o) in enumerate(m.LINES) if any("chapter" in str(x) for x in sh)]
assert len(idx) == len(caps), (len(idx), len(caps))
lines = ["0:00 Cold open: Pearl Harbor, December 7, 1941"] + [f"{ts(st[i])} {n}. {t.title()}" for i, (n, t) in zip(idx, caps)]
title = "Two Boats From a Hospital Ship Went Into the Burning Arizona"
desc = """On December 7, 1941, the hospital ship USS Solace sent two of her motor launches toward the burning battleship Arizona. The ship's own action report says rescue parties boarded the Arizona while her crew was abandoning ship and brought off burned and injured men. This documentary follows the Solace from that Sunday morning through the Pacific war, using the ship's action report, the Navy's ship history and official Navy medical histories.

This is episode 25 of KEPT ALIVE (WAR MEDICINE), a series on how medicine keeps people alive under pressure. All footage is archival film and is illustrative, marked on screen: no film of the Solace's boats, wards or gangway on December 7, 1941 is shown. Counts differ between sources (132 patients in the ship's sanitary report, about 141 in a 1942 paper, about 700 over three days in a corpsman's recollection); the film says whose number it uses.

Chapters:
""" + "\n".join(lines) + """

Sources:
- USS Solace (AH-5), "Action during air raid December 7, 1941; Report of" (12 December 1941), Naval History and Heritage Command: https://history.navy.mil/research/archives/digital-exhibits-highlights/action-reports/wwii-pearl-harbor-attack/ships-s-z/uss-solace-ah-5-action-report.html
- Naval History and Heritage Command, Dictionary of American Naval Fighting Ships, "Solace II (AH-5)": https://history.navy.mil/research/histories/ship-histories/danfs/s/solace-ii.html
- Naval History and Heritage Command, DANFS, "Comfort II (AH-6)": https://history.navy.mil/research/histories/ship-histories/danfs/c/comfort-ii.html
- "Pearl Harbor: Navy Medical Activities" (official Navy medical department history): https://ibiblio.org/hyperwar/USN/rep/Pearl/Medical.html
- A. B. Sobocinski, "USS Solace (AH-5): Witness to Pearl Harbor," Navy Bureau of Medicine and Surgery, 2023: https://dvidshub.net/news/458647/uss-solace-ah-5-witness-pearl-harbor
- J. A. Aker, "Crew Aboard Navy Hospital Ship Solace Saved Lives, Cared for Wounded Following Attack on Pearl Harbor," Defense Health Agency, 2023: https://www.dvidshub.net/news/459091/crew-aboard-navy-hospital-ship-solace-saved-lives-cared-wounded-following-attack-pearl-harbor
- A. B. Sobocinski, "Navy Medicine at Pearl Harbor (Dec. 7, 1941)": https://www.med.navy.mil/Media/News/Article/2608905/navy-medicine-at-pearl-harbor-dec-7-1941

Footage (public-domain U.S. Navy films via the Internet Archive; illustrative, NOT the events described): NPC-1730 (Pearl Harbor attack, Dec. 7, 1941); NPC-16180 and NPC-16136 (Pearl Harbor Navy Yard salvage, 1942); NPC-8519 (1945, film title names the Solace; shown as "a hospital ship"); NPC-7346 (Iwo Jima, 1945); NPC-11588 (1942); NPC-11047 (1945); NPC-11180 (Okinawa invasion fleet, 1945); NPC-7511 (USS Nevada, Okinawa, 1945).

Music and sound effects: library recordings credited in the channel's sound library.

For education only. This is not medical advice. If you have a health concern, talk to a doctor.
KEPT ALIVE is an independent channel and is not affiliated with or endorsed by the U.S. Navy, the U.S. Department of Defense or any government agency. Appearance of U.S. government visual information does not imply or constitute endorsement.

#medicalhistory #ww2 #pearlharbor"""
assert "<" not in desc and ">" not in desc and len(desc.encode()) < 5000
open("youtube_description.txt", "w").write(desc)
tags = ["uss solace", "pearl harbor", "hospital ship", "pearl harbor 1941", "uss arizona", "navy medicine", "war medicine", "medical history", "ww2 documentary", "military medicine", "pacific war", "navy corpsman", "ww2 navy", "medical documentary", "december 7 1941"]
meta = {"channel": "keptalive", "title": title, "description": desc, "tags": tags, "categoryId": "27", "publishAt": "2026-12-25T18:00:00Z", "type": "long"}
json.dump(meta, open("meta.json", "w"), indent=1); print(len(desc.encode()), len(title)); print("\n".join(lines))
