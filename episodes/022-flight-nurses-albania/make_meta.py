import json, re, sys
src = open("episode.py").read(); T = json.load(open("timing.json")); st = T["starts"]
import importlib.util
s = importlib.util.spec_from_file_location("e", "episode.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
def ts(x): x = int(x); return f"{x//60}:{x%60:02d}"
caps = re.findall(r'G\("chapter", case="[^"]*", n="([IVX]+)", t="([^"]+)"\)', src)
idx = [i for i, (t, sh, o) in enumerate(m.LINES) if any("chapter" in str(x) for x in sh)]
assert len(idx) == len(caps), (len(idx), len(caps))
lines = ["0:00 Cold open"] + [f"{ts(st[i])} {n}. {t.title()}" for i, (n, t) in zip(idx, caps)]
title = "62 Days Lost in Albania: The Nurses Who Flew the Wounded"
desc = """On November 8, 1943, a transport plane carrying thirteen Army flight nurses and their medical technicians left Sicily for Bari, Italy. It never arrived: a storm, a faulty compass and a dead radio carried it across the Adriatic, and it crash-landed in German-held Albania. This episode tells how the Army learned that flying patients was safe: from a nurse who had never flown, Lt. Elsie Ott, and her January 1943 trip with five patients from Karachi to Washington, through the first flight-nurse class at Bowman Field and the Tunisia airlift (15,000 patients flown out by May 29, 1943, one death in flight), to the nurses' walk out of Albania and the Air Force Museum's wartime count: 1,176,048 patients flown, 46 died en route.

This is episode 22 of KEPT ALIVE (WAR MEDICINE), a series on how medicine keeps people alive under pressure. All footage is illustrative archival film and page scans; no film of Ott's flight, the Tunisia flights or the Albania crash is used, and every shot is marked on screen. Where sources differ (the number of people aboard, the length of the trek) the video attributes each figure to its source. The two first-hand accounts (Agnes Jensen, Harold Hayes) are quoted as theirs.

Chapters:
""" + "\n".join(lines) + """

Sources:
- James S. Nanney, "Army Air Forces Medical Services in World War II" (Air Force History and Museums Program, 1998; U.S. government work): https://archive.org/details/AAFMedicalServicesInWWII
- Wesley F. Craven and James L. Cate (eds.), "The Army Air Forces in World War II, vol. 7: Services Around the World" (1958): https://archive.org/details/DTIC_ADA440397
- Air Force Medical Service, "This Month in AFMS History: Lt. Elsie Ott and the first official aeromedical evacuation flight": https://www.airforcemedicine.af.mil/News/Display/Article/1419096/this-month-in-afms-history-lt-elsie-ott-and-the-first-official-aeromedical-evac/
- Air Force Medical Service, "Odyssey to freedom: Remembering a daring escape from behind enemy lines": https://www.airforcemedicine.af.mil/News/Display/Article/582964/odyssey
- National Museum of the U.S. Air Force, "2nd Lt. Elsie S. Ott" fact sheet: https://www.nationalmuseum.af.mil/Visit/Museum-Exhibits/Fact-Sheets/Display/Article/196422/2nd-lt-elsie-s-ott/
- af.mil, "Flight nurses revolutionize military medical care" (courtesy Air Force Museum): https://www.af.mil/News/Article-Display/Article/109558
- Agnes Jensen's account, PBS "The Perilous Fight": https://www.pbs.org/perilousfight/battlefield/the_secret_war/letters/
- Cate Lineberry, "Q&A: Last Survivor of a Dramatic World War II Rescue" (Harold Hayes), National Geographic, May 23, 2013: https://www.nationalgeographic.com/history/article/130523-world-war-ii-veteran-nazi-crash-survive-albania-secret-rescue
- Johns Hopkins Magazine, "Action heroes" (on Lineberry's "The Secret Rescue"), 2013: https://hub.jhu.edu/magazine/2013/summer/cate-lineberry-secret-rescue/

Footage (public-domain U.S. government films via the Internet Archive; illustrative, NOT the events described; film credits as catalogued by the U.S. National Archives): "Iwo Jima Air Evacuation," March 5-10, 1945 (U.S. Navy, NPC-8916); "Iwo Jima Casualties: Treatment & Air Evacuation," March 1945 (U.S. Navy, NPC-8940); "Mass + Air Evacuation of Wounded from Okinawa," April 15, 1945 (U.S. Navy, NPC-11498); "WWII Flight Nurses," 1943 (U.S. Navy, NPC-2656a); United News newsreel, April 1943 (NARA, ARC-38954); United News newsreel, 1943 (NARA, ARC-38950); newsreel, July 1943 (NARA, ARC-38969); "Troops Invade Licata Sicily," July 1943 (U.S. Navy, NPC-1498b); "Sunken Ships, Bomb Damage in Harbor & City, Palermo, Sicily," August 3, 1943 (U.S. Navy, NPC-1912); United News newsreel, February 1944 (NARA, ARC-39000); "Bomb & Shell Damage in Harbor & City of Naples," October 12, 1943 (U.S. Navy, NPC-4932); page text and scans from the histories above.

Music and sound effects: tools/library recordings credited in the channel's sound library.

For education only. This is not medical advice. If you have a health concern, talk to a doctor.
KEPT ALIVE is an independent channel and is not affiliated with or endorsed by the U.S. Air Force, the U.S. Army, the U.S. Department of Defense or any government agency. Appearance of U.S. government visual information does not imply or constitute endorsement.

#medicalhistory #ww2 #flightnurses"""
assert "<" not in desc and ">" not in desc
open("youtube_description.txt", "w").write(desc)
tags = ["flight nurses", "air evacuation", "elsie ott", "ww2 medicine", "albania 1943", "807th medical air evacuation", "agnes jensen", "army air forces", "war medicine", "medical history", "military medicine", "aeromedical evacuation", "c-47", "world war ii"]
meta = {"channel": "keptalive", "title": title, "description": desc, "tags": tags, "categoryId": "27", "publishAt": "2026-12-19T18:00:00Z", "type": "long"}
json.dump(meta, open("meta.json", "w"), indent=1); print(len(desc.encode()), len(title)); print("\n".join(lines))
