import json, re, sys
src=open("episode.py").read()
T=json.load(open("timing.json")); st=T["starts"]
import importlib.util
s=importlib.util.spec_from_file_location("e","episode.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def ts(x): x=int(x); return f"{x//60}:{x%60:02d}"
caps=re.findall(r'G\("chapter", case="[^"]*", n="([IVX]+)", t="([^"]+)"\)',src)
idx=[i for i,(t,sh,o) in enumerate(m.LINES) if any("chapter" in str(x) for x in sh)]
assert len(idx)==len(caps),(len(idx),len(caps))
lines=["0:00 Cold open"]+[f"{ts(st[i])} {n}. {t.title()}" for i,(n,t) in zip(idx,caps)]
title=sys.argv[1]; publish=sys.argv[2]
desc=f"""In December 1900, near Havana, Cuba, a U.S. Army board tested whether mosquitoes spread yellow fever. This is the story of the board, of Dr. Jesse Lazear, and of the volunteers who agreed to be bitten, told from Army and medical-history sources, with the consent questions left in.

This is episode 18 of KEPT ALIVE, a series on how medicine keeps people alive under pressure. All footage is illustrative archival film and photographs; no film of these events is known to exist, and every shot is marked on screen.

Chapters:
"""+"\n".join(lines)+"""

Sources:
"The U.S. Army Yellow Fever Board," Military Medicine 166 (Suppl. 1), 2001: https://apps.dtic.mil/sti/tr/pdf/ADA399177.pdf
Reed, Carroll, Agramonte, Lazear, "The Etiology of Yellow Fever: A Preliminary Note" (1900), National Library of Medicine: https://collections.nlm.nih.gov/ocr/nlm:nlmuid-101209381-bk
UVA Historical Collections, "The U.S. Army Yellow Fever Commission in Cuba": https://exhibits.hsl.virginia.edu/yellowfever/yellow-fever-commission-work/
PBS American Experience, "Fever: Camp Lazear": https://www.pbs.org/wgbh/americanexperience/features/fever-camp-lazear
AMA Journal of Ethics, "Politics of Participation: Walter Reed's Yellow Fever Experiments" (2009): https://journalofethics.ama-assn.org/article/politics-participation-walter-reeds-yellow-fever-experiments/2009-04
James Lind Library, "Dramatic effects of control measures on deaths from yellow fever in Havana": https://www.jameslindlibrary.org/articles/dramatic-effects-of-control-measures-on-deaths-from-yellow-fever-in-havana-cuba-in-the-early-1900s/
Mosquitoes and Yellow Fever: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5208459/

Footage and images (all public domain; illustrative, NOT these events): Library of Congress Edison/American Mutoscope films of 1897-1903 (Military Camp at Tampa; 71st Regiment, Camp Wyckoff; Morro Castle, Havana Harbor; General Lee's Procession, Havana; Troops at Evacuation of Havana; Troops Landing at Daiquiri; Pack Mules on the Santiago Trail; Roosevelt's Rough Riders Embarking; Troops Making Military Road; Colored Troops Disembarking; Immigrants Landing at Ellis Island; S.S. Coptic; Transport Whitney, via the Internet Archive); "The CCC at Work: Mosquito Control" (USDA, 1936); "The Life Cycle of the Mosquito" (1940s); NIH/PHS "Laboratory Design for Microbiological Safety" (1966); photographs from H. A. Kelly, Walter Reed and Yellow Fever (1906).

Music and sound effects: tools/library recordings credited in the channel's sound library.

For education only. This is not medical advice. If you have a health concern, talk to a doctor.
KEPT ALIVE is an independent channel and is not affiliated with or endorsed by the U.S. Army, the U.S. Department of Defense, the NIH or any government agency. Appearance of U.S. government visual information does not imply or constitute endorsement.

#medicalhistory #yellowfever #walterreed"""
open("youtube_description.txt","w").write(desc)
tags=["yellow fever","walter reed","yellow fever board","camp lazear","mosquito","jesse lazear","carlos finlay","army medical history","medical history","outbreak history","cuba 1900","military medicine"]
meta={"channel":"keptalive","title":title,"description":desc,"tags":tags,"categoryId":"27","publishAt":publish,"type":"long"}
json.dump(meta,open("meta.json","w"),indent=1); print(len(desc.encode()),len(title))
