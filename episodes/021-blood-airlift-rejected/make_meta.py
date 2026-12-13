import json, re, sys
src = open("episode.py").read(); T = json.load(open("timing.json")); st = T["starts"]
import importlib.util
s = importlib.util.spec_from_file_location("e", "episode.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
def ts(x): x = int(x); return f"{x//60}:{x%60:02d}"
caps = re.findall(r'G\("chapter", case="[^"]*", n="([IVX]+)", t="([^"]+)"\)', src)
idx = [i for i, (t, sh, o) in enumerate(m.LINES) if any("chapter" in str(x) for x in sh)]
assert len(idx) == len(caps), (len(idx), len(caps))
lines = ["0:00 Cold open"] + [f"{ts(st[i])} {n}. {t.title()}" for i, (n, t) in zip(idx, caps)]
title = sys.argv[1] if len(sys.argv) > 1 else "The Army Said No to Flying Blood. Then Came Normandy."
desc = """In November 1943 the Army's Surgeon General rejected, in the words of the Army's own history, a proposal to fly whole blood overseas. On August 21, 1944, after Normandy, 258 bottles of blood left the United States for France. By the Army's count, 201,105 pints crossed the Atlantic by air before May 1945. This is the story of that "no", of what Normandy showed, and of how fast the answer changed once blood in France began to run short.

This is episode 21 of KEPT ALIVE (WAR MEDICINE), a series on how medicine keeps people alive under pressure. All footage is illustrative archival film and page scans; no film of the specific flights, meetings or shipments described is used, and every shot is marked on screen. The history was written by Douglas Kendrick, who took part in the events; the video says so and attributes the account to the Army's history.

Chapters:
""" + "\n".join(lines) + """

Source of facts: Douglas B. Kendrick, "Blood Program in World War II" (Medical Department, United States Army, Office of The Surgeon General, 1964; U.S. government work): https://archive.org/details/DTIC_ADA286756 . Dates, quotations and figures are the history's; the totals (201,105 pints by the Army Whole Blood Procurement Service; 205,907 by the Red Cross history) are given as the history gives them.

Footage and images (public-domain U.S. government films via the Internet Archive and the U.S. National Archives; illustrative, NOT the events described): "Invasion of Southern France: Transportation of Blood Plasma from C-47 to Invasion Coast via PT Boat," Aug. 15, 1944 (U.S. Navy, NPC-5152); "Invasion of France: Evacuating Casualties..." June 13, 1944 (U.S. Navy, NPC-4363); "Invasion of Europe, Normandy," June 1944 (U.S. Navy, NPC-2017); "Loading LST in England," June 7, 1944 (U.S. Navy, NPC-4287); "LCIs in Harbor Prior to Invasion," June 1944 (U.S. Navy, NPC-4358); "Invasion of France: Evacuation of Casualties," June 11, 1944 (U.S. Navy, NPC-4356a); "128th Evacuation Hospital, France," June 11, 1944 (U.S. Army, ADC-1577e); "Hospital Clearing Station, Utah Beach," June 12, 1944 (NPC-4338); United News newsreel, 1943 (NARA, 38939); "Conquest by Air," 1945 (U.S. Army Air Forces, NARA, 2894); page scans from the Army history above.

Music and sound effects: tools/library recordings credited in the channel's sound library.

For education only. This is not medical advice. If you have a health concern, talk to a doctor.
KEPT ALIVE is an independent channel and is not affiliated with or endorsed by the U.S. Army, the U.S. Department of Defense or any government agency. Appearance of U.S. government visual information does not imply or constitute endorsement.

#medicalhistory #ww2 #armymedicine"""
assert "<" not in desc and ">" not in desc
open("youtube_description.txt", "w").write(desc)
tags = ["blood airlift", "whole blood", "ww2 medicine", "normandy 1944", "army medical history", "blood transfusion history", "surgeon general", "kendrick", "war medicine", "medical history", "military medicine", "d-day", "plasma vs whole blood", "world war ii"]
meta = {"channel": "keptalive", "title": title, "description": desc, "tags": tags, "categoryId": "27", "publishAt": "2026-12-17T18:00:00Z", "type": "long"}
json.dump(meta, open("meta.json", "w"), indent=1); print(len(desc.encode()), len(title)); print("\n".join(lines))
