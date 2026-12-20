import json, re, importlib.util
src = open("episode.py").read(); T = json.load(open("timing.json")); st = T["starts"]
s = importlib.util.spec_from_file_location("e", "episode.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
def ts(x): x = int(x); return f"{x//60}:{x%60:02d}"
caps = re.findall(r'G\("chapter", case="[^"]*", n="([IVX]+)", t="([^"]+)"\)', src)
idx = [i for i, (t, sh, o) in enumerate(m.LINES) if any("chapter" in str(x) for x in sh)]
assert len(idx) == len(caps), (len(idx), len(caps))
lines = ["0:00 Cold open: Burma, April 1944"] + [f"{ts(st[i])} {n}. {t.title()}" for i, (n, t) in zip(idx, caps)]
# A = published title (owner/packaging pick B of titles.md, the independently checked named-person title); A/C of titles.md are the alternatives
title = "Carter Harman Flew 600+ Miles to Rescue 4 Men in Burma, 1944"
alts = {"titles.md A": "Burma, April 1944: 4 Men, 4 Trips, 1 Helicopter That Overheated", "titles.md C": "Behind Japanese Lines, a Helicopter Could Carry One Man at a Time"}
desc = """In April 1944 Lt. Carter Harman, a young Army Air Forces pilot, flew a Sikorsky YR-4B helicopter more than 600 miles across Burma to bring out four men hiding behind Japanese lines: three British soldiers, wounded or sick, and an American pilot. The helicopter could carry one passenger at a time, so it took four trips, and on the way his engine overheated and would not restart. This documentary follows the mission as the sources tell it, and where they disagree.

This is episode 27 of KEPT ALIVE (WAR MEDICINE · EP 27), a series on how medicine keeps people alive under pressure. Honest limits: no mission report or logbook is in our set, the accounts differ on the dates (23, 25, 26 and 27 April all appear), on how many helicopters were in India and on what the men's injuries were, and several quote Harman decades later, so we say which source says what. All footage is archival film and is illustrative, marked on screen: no film of the rescue, of Harman or of the YR-4B in Burma is shown.

Chapters:
""" + "\n".join(lines) + """

Sources:
- Peter Dorland and James Nanney, "Dust Off: Army Aeromedical Evacuation in Vietnam," ch. I "The Early Years," U.S. Army Center of Military History, 1982: https://archive.org/stream/dustoffarmyaerom00dorl_0/dustoffarmyaerom00dorl_0_djvu.txt
- Air Force Life Cycle Management Center history office, "This Week in AFLCMC History, April 22-28, 2024": https://www.aflcmc.af.mil/NEWS/Article-Display/Article/3752456/this-week-in-aflcmc-history-april-22-28-2024/
- Air & Space/Smithsonian, "In 1940s Burma, a New Kind of Flying Machine Joined the War: The Helicopter": https://www.airspacemag.com/airspacemag/helicopter-goes-to-war-180972605/
- Robert F. Dorr, "The First Helicopter Rescue," Defense Media Network, 2022: https://www.defensemedianetwork.com/stories/first-helicopter-rescue/
- HistoryNet, "How the First Helicopter Rescue Mission Saved Allied Special Forces During WWII": https://historynet.com/first-helicopter-rescue-mission-in-wwii/
- Bryan R. Swopes, "21-25 April 1944 1st Helicopter Rescue": https://pjhistory.org/Docs_by_Decades/1940s/1944/21-25Apr44_first_Helo_Rescue.pdf
- Friends of The Helicopter Museum, "The First Helicopter Combat Rescue": https://www.hmfriends.org.uk/combatrescue65th.htm
- Igor I Sikorsky Historical Archives, "The World's First Military Combat Rescue" (used for one date only): https://sikorskyarchives.com/first-military-combat-rescue/
- Warfare History Network, "Helicopters in World War II": https://warfarehistorynetwork.com/article/helicopters-in-world-war-ii/
- Air & Space Forces Magazine, "Bring 'Em Back Alive": https://www.airandspaceforces.com/article/Bring-Em-Back-Alive/

Footage (public-domain films via the Internet Archive, public domain mark; all illustrative, NOT the events described; no film of the rescue exists in our set): CF-0576 "Glider Operations, China, Burma, India Theater of Operations (CBI)"; FC-150 "Helicopter Demonstration At Greenfield Village, Circa 1941" (Ford film, uploader dates it to about 1943); ARC-39019 "May - July, 1944 Newsreel: Burma Gliders; Normandy 4th of July; Battle of Saipan, etc"; ARC-39046 "January 1945 Newsreel: FDR Inaugurated; 38th Inf. Div. Burma, Etc." (the Coast Guard helicopter demonstration); TheArmy-NavyScreenMagazine22 "The Army-Navy Screen Magazine 22" (1944); ADC-1663a "Parachute Use, Burma, 06/06/1944"; ADC-3224a "Merrill's Marauders, Nar Mong Yu, Burma, 01/19/1945"; ADC-1686 "Construction Of Ledo Road: Mampin, Between Warazup & Namti, Burma, 12/06/1944"; ADC-5144 "China Bound (MTS), Stillwell Road, Warazup, Burma, 08/16/1945"; ADC-2731 "Lifeline, Burma Road, Burma, 10/04/1944".

Music and sound effects: library recordings credited in the channel's sound library.

For education only. This is not medical advice. If you have a health concern, talk to a doctor.
KEPT ALIVE is an independent channel and is not affiliated with or endorsed by the U.S. Army, the U.S. Air Force, the U.S. Department of Defense or any government agency. Appearance of U.S. government visual information does not imply or constitute endorsement.

#medicalhistory #ww2 #helicopter"""
assert "<" not in desc and ">" not in desc and len(desc.encode()) < 5000 and len(title) <= 70 and all(len(a) <= 70 for a in alts.values())
open("youtube_description.txt", "w").write(desc)
tags = ["carter harman", "first helicopter rescue", "helicopter rescue burma", "burma 1944", "yr-4 helicopter", "sikorsky r-4", "air commandos", "ww2 helicopter", "ww2 medicine", "war medicine", "medical history", "military medicine", "ww2 documentary", "medevac history", "world war 2 burma"]
meta = {"channel": "keptalive", "title": title, "description": desc, "tags": tags, "categoryId": "27", "publishAt": "2026-12-29T18:00:00Z", "type": "long", "packaging_ack": True}
json.dump(meta, open("meta.json", "w"), indent=1); print(len(desc.encode()), len(title), {k: len(v) for k, v in alts.items()}); print("\n".join(lines))
