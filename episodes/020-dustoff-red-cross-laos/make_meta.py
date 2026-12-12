import json, re
src=open("episode.py").read(); T=json.load(open("timing.json")); st=T["starts"]
import importlib.util
s=importlib.util.spec_from_file_location("e","episode.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def ts(x): x=int(x); return f"{x//60}:{x%60:02d}"
caps=re.findall(r'G\("chapter", case="[^"]*", n="([IVX]+)", t="([^"]+)"\)',src)
idx=[i for i,(t,sh,o) in enumerate(m.LINES) if any("chapter" in str(x) for x in sh)]
assert len(idx)==len(caps),(len(idx),len(caps))
lines=["0:00 Cold open"]+[f"{ts(st[i])} {n}. {t.title()}" for i,(n,t) in zip(idx,caps)]
title="10 Air Ambulances Destroyed in Laos. They Flew Anyway."
desc="""In February 1971, a medic stranded on a fire base in Laos spent seventeen hours on a radio, directing gunship and aircraft fire around a base the enemy had surrounded. Elsewhere in the same operation, Army air ambulances flew into antiaircraft fire under red crosses the enemy could see. This is the story of Dust Off, the red cross and Laos, told from the U.S. Army's own official history, including its count of the ten air ambulances destroyed in a two-month operation.

This is episode 20 of KEPT ALIVE, a series on how medicine keeps people alive under pressure. All footage is illustrative archival film and page scans; no film of the specific events described is used, and every shot is marked on screen.

Chapters:
"""+"\n".join(lines)+"""

Source of facts: Peter Dorland and James Nanney, "Dust Off: Army Aeromedical Evacuation in Vietnam" (U.S. Army Center of Military History, 1982), pp. 84-117: https://archive.org/details/dustoffarmyaerom00dorl_0 . Medal of Honor award details: Congressional Medal of Honor Society, https://www.cmohs.org/recipients/dennis-m-fujii and https://www.cmohs.org/recipients/louis-r-rocco

Footage and images (public-domain U.S. government films via the Internet Archive and the U.S. National Archives; illustrative, NOT the events described): 1st Air Cavalry Division in Cambodia, 1970 (NARA LC-55707); 101st Airborne Division in Cambodia, 1970 (NARA LC-55745); 101st Airborne Brigade combat activities, 1971 (NARA 111-LC-56854); Documentary of XXIV Corps, 1971 (NARA 111-LC-56246); miscellaneous aerial views, South Vietnam and Cambodia, 1970 (NARA LC-55813a); North Vietnamese Army invasion, Kon Tum, 1972 (NARA); "The Battle of Khe Sanh" (U.S. Department of Defense, 1968); "Airpower at Khe Sanh" (U.S. Air Force, 1968); 1st Cavalry Division (Airmobile), Binh Dinh, 1967 (NARA LC-52426); page scans from "Dust Off" (U.S. Army Center of Military History, 1982).

Music and sound effects: tools/library recordings credited in the channel's sound library.

For education only. This is not medical advice. If you have a health concern, talk to a doctor.
KEPT ALIVE is an independent channel and is not affiliated with or endorsed by the U.S. Army, the U.S. Department of Defense or any government agency. Appearance of U.S. government visual information does not imply or constitute endorsement.

#medicalhistory #vietnamwar #dustoff"""
open("youtube_description.txt","w").write(desc)
tags=["dust off","vietnam war medevac","army air ambulance","helicopter ambulance","laos 1971","lam son 719","dennis fujii","medal of honor","army medical history","military medicine","war medicine","medical history","air evacuation","red cross"]
meta={"channel":"keptalive","title":title,"description":desc,"tags":tags,"categoryId":"27","publishAt":"2026-12-15T18:00:00Z","type":"long","packaging_ack":True}
json.dump(meta,open("meta.json","w"),indent=1); print(len(desc.encode()),len(title)); print("\n".join(lines))
