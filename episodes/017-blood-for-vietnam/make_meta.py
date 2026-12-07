import json, importlib.util, sys
s=importlib.util.spec_from_file_location("e","episode.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
T=json.load(open("timing.json")); st=T["starts"]
def ts(x): x=int(x); return f"{x//60}:{x%60:02d}"
ch=[("Cold open",0)]
for i,(t,sh,o) in enumerate(m.LINES):
    for x in sh:
        if x[0]=="g:chapter" or (x[0].startswith("g") and "chapter" in str(x)):
            pass
import re
src=open("episode.py").read()
caps=re.findall(r'G\("chapter", case="[^"]*", n="([IVX]+)", t="([^"]+)"\)',src)
idx=[i for i,(t,sh,o) in enumerate(m.LINES) if any("chapter" in str(x) for x in sh)]
assert len(idx)==len(caps),(len(idx),len(caps))
lines=["0:00 Cold open"]+[f"{ts(st[i])} {n}. {t.title()}" for i,(n,t) in zip(idx,caps)]
title=sys.argv[1]; publish=sys.argv[2]
desc=f"""The U.S. Army shipped whole blood across the Pacific to Vietnam. Told from the Army's own history: blood that was good for 21 days, a styrofoam shipping box that cost $1.40, and a requirement that grew from under 100 units a month to 38,000.

This is episode 17 of KEPT ALIVE, a series on how medicine keeps people alive under pressure. Next: the yellow fever volunteers.

Chapters:
"""+"\n".join(lines)+"""

Sources:
Spurgeon Neel, Medical Support of the U.S. Army in Vietnam, 1965-1970 (Vietnam Studies, U.S. Army Center of Military History, 1973, public domain), chapter IX "The Military Blood Program", pp. 49, 96, 114-126: https://archive.org/details/CMHPub90-16
Army history of the same chapter: https://achh.army.mil/history/book-vietnam-medicalsupport-chapter9/
Note on numbers: the history's Table 9 counts units collected (1,211,558) and shipped to Vietnam (1,087,994) for 1966-1970 and includes blood sent from the United States; its text also says nearly 1.5 million volunteers gave blood. We say where the history's counts differ and never combine them.

Footage: U.S. Department of Defense and U.S. Army archival films (public domain, CC0, via the Internet Archive): Logistics in Vietnam; Staff Film Reports 66-10B and 66-18A (1966); Medical Supply System, US Army, Part II (1967); USAF Airlift: An Instrument for Peace (1978); Airlift... Working for Humanity (1979); Helicopter Orientation (1958). Page images: the Army's history cited above. None of the films shows the events described; every shot is illustrative and marked on screen. Appearance of U.S. government visual information does not imply or constitute endorsement.

Music and sound effects: tools/library recordings credited below.

For education only. This is not medical advice. If you have a health concern, talk to a doctor.
KEPT ALIVE is an independent channel and is not affiliated with or endorsed by the U.S. Army, the U.S. Department of Defense or any government agency.

#medicalhistory #vietnamwar #bloodbank"""
open("youtube_description.txt","w").write(desc)
print(len(desc.encode()))
