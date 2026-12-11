import json, re, sys, importlib.util
src=open("episode.py").read()
T=json.load(open("timing.json")); st=T["starts"]
s=importlib.util.spec_from_file_location("e","episode.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def ts(x): x=int(x); return f"{x//60}:{x%60:02d}"
caps=re.findall(r'G\("chapter", case="[^"]*", n="([IVX]+)", t="([^"]+)"\)',src)
idx=[i for i,(t,sh,o) in enumerate(m.LINES) if any("chapter" in str(x) for x in sh)]
assert len(idx)==len(caps),(len(idx),len(caps))
lines=["0:00 Cold open"]+[f"{ts(st[i])} {n}. {t.title()}" for i,(n,t) in zip(idx,caps)]
title=sys.argv[1]; publish=sys.argv[2]
desc="""In January 1951, a helicopter pilot landed inside a one-acre schoolyard in Korea, surrounded by a large Chinese Communist force. When the war began, the U.S. Army Medical Service had no helicopter ambulance units. This is the story of how the helicopter learned to carry the wounded in the Korean War, told from the U.S. Army's own official history.

This is episode 19 of KEPT ALIVE, a series on how medicine keeps people alive under pressure. All footage is illustrative archival film and photographs; no film of the specific events described is used, and every shot is marked on screen.

Chapters:
"""+"\n".join(lines)+"""

Source of facts: Peter Dorland and James Nanney, "Dust Off: Army Aeromedical Evacuation in Vietnam" (U.S. Army Center of Military History, 1982), Chapter I, "The Early Years," pp. 3-20: https://archive.org/details/dustoffarmyaerom00dorl_0

Footage and images (public-domain U.S. government and archival films, via the Internet Archive; illustrative, NOT the events described): "USMC and the Helicopter" (U.S. Marine Corps, 1950s); "Korean War Color Medivac" (1951, Periscope Film copy); "Hospital Ship" (U.S. Navy, 1950s); "MASH" (U.S. Army Signal Corps, 1951, NARA); H-19 training film (U.S. Army, 1956, NARA); U.S. Navy film 428-NPC-156 (NARA); "The Big Picture: The Korean War" (U.S. Army, 1954); "Wright Brothers Flight 1909"; Sikorsky helicopter demonstration newsreel (1943, NARA); American Red Cross ambulance film (c. 1917-18); "U.S. Army Helicopter Orientation" (1952); "Helicopter Operations in Vietnam" (U.S. Army, 1963); "The Army Dozen and the H-13K Sioux" (U.S. Army, 1960s); photographs from "The Photographic History of the Civil War," vol. 7 (1911).

Music and sound effects: tools/library recordings credited in the channel's sound library.

For education only. This is not medical advice. If you have a health concern, talk to a doctor.
KEPT ALIVE is an independent channel and is not affiliated with or endorsed by the U.S. Army, the U.S. Department of Defense or any government agency. Appearance of U.S. government visual information does not imply or constitute endorsement.

#medicalhistory #koreanwar #militarymedicine"""
open("youtube_description.txt","w").write(desc)
tags=["korean war","korean war medicine","medevac","helicopter ambulance","army medical history","military medicine","dust off","h-13 sioux","mash","war medicine","medical history","air evacuation","army aviation"]
meta={"channel":"keptalive","title":title,"description":desc,"tags":tags,"categoryId":"27","publishAt":publish,"type":"long"}
json.dump(meta,open("meta.json","w"),indent=1); print(len(desc.encode()),len(title))
