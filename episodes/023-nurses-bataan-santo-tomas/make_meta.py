import json, re, importlib.util
src = open("episode.py").read(); T = json.load(open("timing.json")); st = T["starts"]
s = importlib.util.spec_from_file_location("e", "episode.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
def ts(x): x = int(x); return f"{x//60}:{x%60:02d}"
caps = re.findall(r'G\("chapter", case="[^"]*", n="([IVX]+)", t="([^"]+)"\)', src)
idx = [i for i, (t, sh, o) in enumerate(m.LINES) if any("chapter" in str(x) for x in sh)]
assert len(idx) == len(caps), (len(idx), len(caps))
lines = ["0:00 Cold open: Los Baños, February 1945"] + [f"{ts(st[i])} {n}. {t.title()}" for i, (n, t) in zip(idx, caps)]
title = "77 Nurses Were Captured in the Philippines. All 77 Survived"
desc = """On February 23, 1945, Navy nurse Margaret Nash ran to a paratrooper at the Los Baños prison camp and asked, "Do you have any food?" The National WWII Museum counts 77 American military nurses taken prisoner in the Philippines, and says all 77 survived. This documentary follows the Army and Navy nurses of Bataan, Corregidor, Santo Tomas and Los Baños, from the first day of the war to the rescues, using official histories.

This is episode 23 of KEPT ALIVE (WAR MEDICINE), a series on how medicine keeps people alive under pressure. All footage is illustrative archival film, marked on screen; only the Los Baños film shows the 1945 rescue itself, and no film of the nurses on Bataan or of the 1942 flights is claimed. Counts differ between sources (the Army Center of Military History and army.mil give other totals); the film says whose number it uses.

Chapters:
""" + "\n".join(lines) + """

Sources:
- Naval History and Heritage Command, "Navy Nurses Behind Enemy Lines in the Philippines, 1941-1945": https://www.history.navy.mil/browse-by-topic/wars-conflicts-and-operations/world-war-ii/1945/philippines-navy-nurses.html
- The National WWII Museum, Kim Guise, "Nurse POWs: Angels of Bataan and Corregidor": https://www.nationalww2museum.org/war/articles/nurse-pows-bataan-and-corregidor
- Judith A. Bellafaire, "The Army Nurse Corps: A Commemoration of World War II Service" (U.S. Army Center of Military History, 1993): https://ibiblio.org/hyperwar/USA/USA-Nurse/index.html
- Lt. Col. Michele Manning, "The Angels of Mercy: The Army Nurse Corps on Bataan and Corregidor," Parameters 22, no. 1 (1992): https://press.armywarcollege.edu/parameters/vol22/iss1/20
- Louis Morton, "The Fall of the Philippines" (U.S. Army in World War II, CMH): https://www.corregidor.org/chs_army/morton_03.htm
- Capt. T. C. Parker, USN (Ret.), "Thirteen Women in a Submarine," U.S. Naval Institute Proceedings, July 1950: https://www.usni.org/magazines/proceedings/1950-07/thirteen-women-submarine
- NHHC biography of Anne Agnes Bernatitus: https://www.history.navy.mil/research/histories/biographies-list/bios-b/bernatitus-anne-a.html
- Air Force Medical Service History Office, "Last Nurse Survivor of Bataan Still on Active Duty Retires": https://www.airforcemedicine.af.mil/News/Display/Article/1060763/40-years-ago-last-nurse-survivor-of-bataan-still-on-active-duty-retires/

Footage (public-domain U.S. government and newsreel films via the Internet Archive; illustrative, NOT the events described unless marked; catalogued by the U.S. National Archives): "Rescue: Allied Prisoners, Los Baños" (U.S. Army Air Forces, 1945); "Ex-POW Nurses Interviewed in Honolulu" (1945); "Show for Internees, Santo Tomas" (Feb 1945); Universal newsreel "Santo Tomas Prisoners Liberated" (1945); United News newsreels (1942, 1945); U.S. Navy films NPC-11138; U.S. Army films ADC-3352 and ADC-1916b (Corregidor, 1945).

Music and sound effects: tools/library recordings credited in the channel's sound library.

For education only. This is not medical advice. If you have a health concern, talk to a doctor.
KEPT ALIVE is an independent channel and is not affiliated with or endorsed by the U.S. Army, the U.S. Navy, the U.S. Department of Defense or any government agency. Appearance of U.S. government visual information does not imply or constitute endorsement.

#medicalhistory #ww2 #armynurses"""
assert "<" not in desc and ">" not in desc
open("youtube_description.txt", "w").write(desc)
tags = ["army nurses", "navy nurses", "bataan", "corregidor", "santo tomas", "los banos raid", "ww2 medicine", "angels of bataan", "nurse prisoners of war", "margaret nash", "war medicine", "medical history", "military medicine", "philippines 1942", "ww2 documentary"]
meta = {"channel": "keptalive", "title": title, "description": desc, "tags": tags, "categoryId": "27", "publishAt": "2026-12-21T18:00:00Z", "type": "long"}
json.dump(meta, open("meta.json", "w"), indent=1); print(len(desc.encode()), len(title)); print("\n".join(lines))
