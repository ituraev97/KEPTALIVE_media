# KEPT ALIVE · WAR MEDICINE · EP 25 — THE SAVE: the hospital ship USS Solace at Pearl Harbor, 7 Dec 1941, and her war (named: Perlman, Hakkanson, Townshend, Bates, Gallos, Saccavino, Cunningham, Keefer, Ley, Willgrube)
# Each entry: (vo_text, shots, opts). shot: C(clip, start) | G(graphic, **opts). opts: gap, tag, kind (calm|punch|tense|slow|drive|question)
# SOURCES (all opened 2026-12-17, see sources.md claim -> page): [AR] USS Solace action report, 12 Dec 1941, signed Capt. Benjamin Perlman (NHHC, Enclosure E to CINCPAC serial 0479, NARA); [DANFS] NHHC, "Solace II (AH-5)" (R. J. Cressman, 2020);
#   [NMA] "Pearl Harbor: Navy Medical Activities" (official Navy medical history text, HyperWar copy; footnotes cite the Solace 1941 sanitary report and Eckert & Mader, Naval Medical Bulletin 1942); [BUMED-D] A. B. Sobocinski, "USS Solace (AH-5): Witness to Pearl Harbor" (Navy BUMED via DVIDS, 2023);
#   [DHA] J. A. Aker, "Crew Aboard Navy Hospital Ship Solace Saved Lives..." (Defense Health Agency via DVIDS, 2023); [BUMED-Q] Sobocinski, "Navy Medicine at Pearl Harbor (Dec. 7, 1941)" (med.navy.mil 2012); [DANFS-C] NHHC, "Comfort II (AH-6)".
# FOOTAGE: placeholders k25_* (composites to be built later from NARA / Naval Photographic Center films on archive.org, licence-checked PD mark; windows in footage_plan.md). EVERY clip is ILLUSTRATIVE and labelled: only NPC-1730 is film of the Dec 7 attack itself
#   and it does NOT show the Solace; no film of the Solace's own boats or wards that day is in our set. No patients, wounds, blood or bodies on screen.
C = lambda i, s, **k: (str(i), s, k)
G = lambda name, **k: ("g:" + name, 0, k)
CASE = "WAR MEDICINE · EP 25"
S = "<span style=\"color:#D63A2F\">{}</span>"
SRC_AR = "SOURCE: USS SOLACE ACTION REPORT, 12 DEC. 1941 (NHHC / NARA)"
SRC_NMA = "SOURCE: U.S. NAVY, PEARL HARBOR: NAVY MEDICAL ACTIVITIES"
SRC_DANFS = "SOURCE: NHHC, DICTIONARY OF AMERICAN NAVAL FIGHTING SHIPS"
SRC_BUMED = "SOURCE: U.S. NAVY BUREAU OF MEDICINE AND SURGERY (DVIDS, 2023)"
SRC_DHA = "SOURCE: DEFENSE HEALTH AGENCY (DVIDS, 2023)"

LINES = [
 # ---------------- COLD OPEN ----------------
 ("Pearl Harbor, Sunday, December seventh, nineteen forty-one. Before the first patient reaches her gangway, the hospital ship Solace sends two of her own motor launches toward the burning battleship Arizona. The ship's report says the rescue parties boarded the Arizona while her crew was abandoning ship, and brought off burned and injured men found on her deck, some of them very close to the flames. And one man, swimming in water that was on fire.",
  [C("k25_dec7", 0.0)], dict(kind="punch")),
 ("By the end of that day, the ship's own annual report counts one hundred thirty-two patients admitted. About eighty more were given first aid only. Twenty-eight patients died, twenty-six of them not identified. More than seventy percent of the men admitted were burn cases. And, by her own report, the Solace was not attacked. This is the story of a floating hospital in the middle of what a Navy medicine historian calls its greatest disaster.",
  [G("stat", a="132 PATIENTS", b="ADMITTED ABOARD USS SOLACE ON DEC. 7, 1941, PER THE SHIP'S 1941 SANITARY REPORT · 28 DIED, 26 NOT IDENTIFIED · OVER 70% WERE BURN CASES · THE SHIP'S SURGEONS PUT IT AT ABOUT 141", c=SRC_NMA)], dict(kind="tense")),
 ("Pearl Harbor, from the hospital ship.",
  [G("title", kicker=CASE, title="THE HOSPITAL SHIP", sub="PEARL HARBOR, DECEMBER " + S.format("7") + ", 1941", size=150)], dict(kind="drive", gap=2.0)),

 # ---------------- I. THE SHIP ----------------
 ("First, the ship.",
  [G("chapter", case="OCT – DEC 1941", n="I", t="THE SHIP")], dict(gap=1.0, kind="calm")),
 ("The Solace was built as a passenger liner, the Iroquois, for the coastal run between New York and Miami. The Navy took her over in July nineteen forty. She was commissioned as a hospital ship on August ninth, nineteen forty-one, Captain Benjamin Perlman in command, and reached Pearl Harbor on October twenty-seventh. By December she serves as a floating dispensary for the Pacific Fleet, anchored just north of Battleship Row.",
  [C("k25_yard", 0.0)], dict(kind="normal")),
 ("Saturday, December sixth, is quiet. The ship discharges three patients and takes in six. Sunday morning, a group of her doctors is eating breakfast in the wardroom when explosions shake the ship. Their first thought is an earthquake, then Navy planes at target practice. Then they hear gunfire, and go out on deck.",
  [C("k25_yard", 200.0)], dict(kind="normal")),
 ("On deck that morning, with a movie camera, is Captain Erik Hakkanson, the ship's chief of medical services. Shortly after eight, the Navy's history of the ship says, he films the Arizona, and the spray from near-misses of bombs falling around her. Then the battleship's forward magazines explode. Whoever survived that blast, and was burned, was about to need the Solace.",
  [C("k25_dec7", 46.8)], dict(kind="tense")),

 # ---------------- II. THE BOATS ----------------
 ("Now, the boats.",
  [G("chapter", case="DECEMBER 7, ABOUT 8:00 A.M.", n="II", t="INTO THE FIRE")], dict(gap=1.0, kind="calm")),
 ("The officer of the deck, Lieutenant junior grade Raynham Townshend, calls the ship to general quarters. He sends her two motor launches to the burning Arizona at once. Coxswains Gallos and Saccavino have the boats. Stretcher parties go with them, led by Chief Pharmacist's Mate Joseph Cunningham and Acting Pay Clerk John Keefer. The Navy's history says they climb aboard as the battleship's crew abandons her, move close to the flames, and bring off every survivor they can find.",
  [C("k25_yard", 25.3)], dict(kind="normal", tag=("U.S. NAVY FILM · PEARL HARBOR, 1942", "ILLUSTRATIVE · NOT THE SOLACE'S BOATS, NOT DEC. 7"))),
 ("The boats do not stop. After unloading at the Solace, one makes two trips to the battleship West Virginia. The other goes back to the stern of the Arizona, and rescues more men, then goes to the West Virginia too. On its fourth trip, the ship's report says, there is an explosion on the West Virginia, and many men jump into the water. The surface is covered with flames. The boat picks up over three dozen.",
  [C("k25_yard", 54.2)], dict(kind="drive", tag=("U.S. NAVY FILM · PEARL HARBOR, 1942", "ILLUSTRATIVE · NOT THE SOLACE'S BOATS, NOT DEC. 7"))),
 ("The boat's engineer, Fireman Second Class Ley, jumps in to rescue an ensign. The coxswain has to go into the water himself, to put out his own smoldering jumper. After a quick change of clothes, the boat takes a salvage party to the battleship Oklahoma, and stays there until about midnight.",
  [C("k25_yard", 79.5)], dict(kind="normal", tag=("U.S. NAVY FILM · PEARL HARBOR, 1942", "ILLUSTRATIVE · NOT THE SOLACE'S BOATS, NOT DEC. 7"))),
 ("The report is signed five days later, on December twelfth, by Captain Perlman. It lists the boat crews and stretcher parties by name, and says of the ship's medical staff: too much praise cannot be given to the doctors, nurses, and corpsmen of the ship.",
  [G("doc", header="USS SOLACE · REPORT OF ACTION DURING AIR RAID, DEC. 7, 1941 · SIGNED DEC. 12", title="TOO MUCH PRAISE CANNOT BE GIVEN", tsize=60, body="Too much praise cannot be given to the doctors, nurses, and corpsmen of the ship. Special mention is made of the heroic action in the face of grave danger in the case of the first two boat crews, ... and their stretcher parties.", source=SRC_AR)], dict(kind="slow")),

 # ---------------- III. THE GANGWAY ----------------
 ("Then, the gangway.",
  [G("chapter", case="8:20 A.M.", n="III", t="THE GANGWAY")], dict(gap=1.0, kind="calm")),
 ("At eight-twenty, the first boatloads of casualties reach the ship. The Navy's history says each man is tagged on the quarterdeck, given morphine, and sent to a ward. Sailors from the deck divisions help the medical staff. The crew had already moved bed patients into the upper beds to free the lower ones, and put together an emergency ward of fifty beds. By the Navy history's count, twenty-three patients were cared for in that emergency ward.",
  [C("k25_ship", 0.0)], dict(kind="normal", tag=("1945 NAVY FILM · A HOSPITAL SHIP AT ANCHOR OFF IWO JIMA", "ILLUSTRATIVE · SHIP NOT CONFIRMED · NOT PEARL HARBOR, NOT 1941"))),
 ("Most of the wounded are burned. Fuel oil is burning on the harbor, and the bombs gave off flash heat. The Navy's medical history says some men across Pearl Harbor had burns over as much as eighty percent of the body, and that doctors noted clothing protected: men in undershirts had no burns on the chest, while men fully dressed were usually burned only on the face and hands.",
  [C("k25_ship", 25.9)], dict(kind="slow", tag=("1945 NAVY FILM · IWO JIMA AREA", "ILLUSTRATIVE · SHIP NOT CONFIRMED · NOT PEARL HARBOR, NOT 1941"))),
 ("On the Solace, the history says, dressings soaked in a tannic acid solution were placed on the burns, a common burn treatment then. Sterile precautions were generally not attempted that day. Around nine o'clock the ship slips her moorings and shifts across the harbor to a clearer berth, away from the burning ships. The captain, the executive officer and the senior medical officer are ashore. Lieutenant junior grade Richard Bates takes command until they return, about a quarter to eleven.",
  [C("k25_ship", 49.0)], dict(kind="normal", tag=("1945 NAVY FILM · IWO JIMA AREA", "ILLUSTRATIVE · SHIP NOT CONFIRMED · NOT PEARL HARBOR, NOT 1941"))),
 ("Help comes aboard. About six medical officers from other ships, a Public Health Service doctor, volunteer nurses, five on the first day and eleven on the second, and two Catholic chaplains. Ann Danyo Willgrube, an operating room nurse on the Solace, later wrote in a nineteen eighty-one letter: we never had disaster drills, yet when we realized that we were actually at war, every person on board that ship seemed to know instinctively what to do.",
  [C("k25_yard", 97.7)], dict(kind="normal")),
 ("Jim Underwood, then a nineteen-year-old hospital corpsman, remembered that his battle station was at the gangway. Casualties came up by stretcher or on their own feet, many from the boats of other ships. His job was to attach an identification tag and tell each man which ward to go to. About seventy percent of the casualties, he recalled, were burns. And the crew did not get to bed for three days.",
  [C("k25_yard", 124.4)], dict(kind="normal")),
 ("How many patients? Counts differ. The ship's sanitary report says one hundred thirty-two admitted. Two Navy doctors wrote in a Navy journal in July nineteen forty-two that about one hundred forty-one were received, and that this was probably too low, because slightly wounded men were treated and sent back. A corpsman on the ship recalled, decades later, about seven hundred casualties over three days. Records and memories do not agree. In the days after the attack, the Navy's historian writes, many of the same corpsmen had the grim task of searching the harbor for the remains of service members.",
  [G("stat", a="132 · 141 · 700", b="COUNTS FOR THE SOLACE: DEC. 7 (132 · ABOUT 141) AND OVER THREE DAYS (ABOUT 700) · SHIP'S SANITARY REPORT (132) · TWO NAVY DOCTORS, ECKERT AND MADER, 1942 (ABOUT 141, PROBABLY TOO LOW) · A CORPSMAN'S RECOLLECTION YEARS LATER (ABOUT 700)", c=SRC_NMA + " · DHA")], dict(kind="drive")),

 # ---------------- IV. WHAT IT EARNED ----------------
 ("And what it earned.",
  [G("chapter", case="1941 – 1942", n="IV", t="ONLY SHIP OF HER TYPE")], dict(gap=1.0, kind="calm")),
 ("The Navy's historian writes that it was the first time a U.S. Navy hospital ship operated in the midst of a battle. The Solace was not damaged, and none of her crew were killed or injured, though one of her boats was scorched near the Arizona. She received the Navy Unit Commendation, the only ship of her type so honored, her Navy ship history says, and, the Navy medicine historian writes, twenty-six of her people were later cited for their actions that day.",
  [C("k25_yard", 148.8)], dict(kind="normal")),
 ("The numbers around her are enormous. The Navy alone lost two thousand eight men that day. The Arizona lost one thousand one hundred seventy-seven of her officers and crew. The Solace's part was smaller, and it was exactly what a hospital ship is for: to be near the fire, and to be a place where the survivors could be taken in. On December eleventh, the fleet medical officer wrote of the Navy's medical departments that all the casualties were properly, expeditiously, and thoroughly treated and housed, without the least confusion. Two civilian doctors sent out from the mainland to study the care of the casualties, I. S. Ravdin and Perrin Long, also commended the care of the wounded.",
  [G("stat", a="2,008", b="U.S. NAVY PERSONNEL LOST AT PEARL HARBOR, DEC. 7, 1941 · THE ARIZONA ALONE LOST 1,177 OFFICERS AND CREW, PER THE DEFENSE HEALTH AGENCY", c="SOURCE: U.S. NAVY BUMED · DEFENSE HEALTH AGENCY")], dict(kind="slow")),

 # ---------------- V. THE SHIP GOES TO WAR ----------------
 ("Then, the war.",
  [G("chapter", case="1942 – 1945", n="V", t="THE SHIP GOES TO WAR")], dict(gap=1.0, kind="calm")),
 ("In March nineteen forty-two, the Solace is sent to the South Pacific. On April twenty-fifth, the heavy cruiser Portland loses her commanding officer to an injury, and Captain Perlman is ordered to relieve him. In the Battle of the Coral Sea that follows, the Navy's history says, Perlman handles the warship with exceptional skill. On May sixteenth he returns to the hospital ship.",
  [C("k25_navy", 0.0)], dict(kind="normal")),
 ("Through much of nineteen forty-two, she shuttles between New Zealand, Australia, New Caledonia, Espiritu Santo, Efate and Fiji, caring for fleet casualties and for men wounded in the island campaigns. Patients who cannot return to duty soon are sent on to hospitals for longer care. It is not glamorous work. It is the work of a hospital that happens to float.",
  [C("k25_navy", 22.3)], dict(kind="normal")),
 ("November nineteen forty-three, she picks up casualties from Tarawa. February nineteen forty-four, at Eniwetok, she takes on three hundred ninety-one casualties, one hundred twenty-five of them brought by landing craft directly from the beaches. In June, she anchors off Saipan while the shore is still under bombardment. When she leaves two days later, every bed is full, there are patients in the crew's quarters, and the ship is caring for five hundred eighty-four men.",
  [C("k25_navy", 46.3)], dict(kind="drive")),
 ("September, off Peleliu. She anchors two thousand yards from the beach, and all the stretcher cases, five hundred forty-two, are put aboard her. Then February nineteen forty-five, Iwo Jima. She anchors within two thousand yards of the shore, but enemy shells land within a hundred yards of her, and she has to move farther out. The first wounded come aboard within forty-five minutes of her arrival.",
  [C("k25_ship", 77.4)], dict(kind="tense", tag=("1945 NAVY FILM · IWO JIMA AREA", "ILLUSTRATIVE · THE SHIP IN FRAME IS NOT CONFIRMED"))),
 ("Over the next weeks she makes three trips to the hospitals on Guam and Saipan, carrying almost two thousand men by the twelfth of March. Then Okinawa. She arrives at Kerama Retto on March twenty-seventh, and in the next three months evacuates seven loads of casualties to the Marianas. For all of it, she earned seven battle stars.",
  [G("timeline", kicker="USS SOLACE · CASUALTIES CARRIED, 1944–45", title="FIVE BEACHES", events=[dict(y="FEB 1944", t="Eniwetok: 391 casualties"), dict(y="JUN 1944", t="Saipan: 584 men aboard"), dict(y="SEP 1944", t="Peleliu: 542 stretcher cases"), dict(y="FEB–MAR 1945", t="Iwo Jima: almost 2,000 in three trips"), dict(y="MAR–JUN 1945", t="Okinawa: seven loads")], active=3, footer=SRC_DANFS)], dict(kind="drive")),

 # ---------------- VI. THE LIMIT ----------------
 ("Last, the limit.",
  [G("chapter", case="APRIL 28, 1945", n="VI", t="THE LIMIT")], dict(gap=1.0, kind="calm")),
 ("A hospital ship's protection was a paint scheme. The Navy's photograph caption for another hospital ship, the Comfort, describes it: white hull, a five-foot green band, red crosses as large as practicable. It did not always hold. Off Okinawa, on April twenty-eighth, nineteen forty-five, a Japanese suicide plane crashed the Comfort. The Navy's ship history says twenty-eight persons were killed, six of them nurses, and forty-eight were wounded.",
  [C("k25_oki", 0.0)], dict(kind="slow", tag=("1945 NAVY FILM · OKINAWA INVASION FLEET", "ILLUSTRATIVE · NOT THE COMFORT"))),
 ("The Solace reached San Francisco in July nineteen forty-five. After an overhaul, she carried homecoming veterans from Pearl Harbor to San Francisco, in Operation Magic Carpet. She was decommissioned in March nineteen forty-six, and sold to Turkey, where she sailed as the passenger liner Ankara until she was withdrawn in nineteen seventy-seven.",
  [C("k25_oki", 28.9)], dict(kind="calm", tag=("1945 NAVY FILM · OKINAWA INVASION FLEET", "ILLUSTRATIVE · NOT THE SOLACE"))),
 ("But the best record of her is the first one. A report with the names. Coxswain Gallos, Coxswain Saccavino, Chief Pharmacist's Mate Cunningham, Acting Pay Clerk Keefer, Fireman Ley, and a list of pharmacist's mates. They were sent to a burning ship, and they went.",
  [C("k25_oki", 50.1)], dict(kind="calm", tag=("1945 NAVY FILM · OKINAWA INVASION FLEET", "ILLUSTRATIVE · NOT PEARL HARBOR"))),
 ("Next time on KEPT ALIVE: another story of how medicine keeps people alive under pressure.",
  [C("k25_oki", 70.0)], dict(kind="calm")),
 ("This has been KEPT ALIVE: more stories from American medical history.",
  [C("k25_oki", 77.1)], dict(kind="calm")),
 ("For education only. This is not medical advice. If you have a health concern, talk to a doctor.",
  [G("end", title="KEPT ALIVE", sub="FOR EDUCATION ONLY · NOT MEDICAL ADVICE")], dict(kind="calm")),
]
# lines with empty text are on-screen cards only: drop them from the voice spec
LINES = [l for l in LINES if l[0]]

# ---- pauses: relay QA needs narration >= 12 dB over the pauses -> music-only gaps of 1.9 s (as 014-024)
for _i, (_t, _s, _o) in enumerate(LINES):
    if _i < len(LINES) - 1 and _o.get("gap", 0.45) < 1.9:
        _o["gap_old"] = _o.get("gap", 0.45); _o["gap"] = 1.9

# ---- subtitle display: number words -> digits (longest phrases first)
def _years():
    ones = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9}
    tens = {"twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90}
    out = []
    for cw, c in (("eighteen", 18), ("nineteen", 19), ("twenty", 20)):
        for tw, t in tens.items():
            out.append((f"{cw} {tw}", f"{c}{t}"))
            for ow, o in ones.items(): out.append((f"{cw} {tw}-{ow}", f"{c}{t + o}"))
        for ow, o in ones.items(): out.append((f"{cw} oh {ow}", f"{c}0{o}"))
    return out
DISPLAY = _years() + [
 ("one thousand one hundred seventy-seven", "1,177"), ("two thousand eight men", "2,008 men"), ("one hundred thirty-two", "132"), ("one hundred forty-one", "141"),
 ("three hundred ninety-one", "391"), ("one hundred twenty-five", "125"), ("five hundred eighty-four", "584"), ("five hundred forty-two", "542"),
 ("two thousand yards", "2,000 yards"), ("a hundred yards", "100 yards"), ("forty-five minutes", "45 minutes"), ("almost two thousand", "almost 2,000"),
 ("seventy percent", "70 percent"), ("eighty percent", "80 percent"), ("about seven hundred", "about 700"), ("about eighty", "about 80"),
 ("twenty-eight", "28"), ("twenty-six", "26"), ("thirteen nurses", "13 nurses"), ("thirteen corpsmen", "13 corpsmen"), ("forty-eight", "48"),
 ("seven battle stars", "7 battle stars"), ("fifty beds", "50 beds"), ("three dozen", "3 dozen"), ("twenty-seventh", "27th"), ("twenty-fifth", "25th"), ("twelfth", "12th"), ("sixteenth", "16th"), ("twenty-eighth", "28th"),
 ("eight-twenty", "8:20"), ("ten-thirty", "10:30"), ("December seventh", "December 7th"), ("December twelfth", "December 12th"), ("December sixth", "December 6th"), ("August ninth", "August 9th"), ("October twenty-seventh", "October 27th"),
 ("March twelfth", "March 12th"), ("twelfth of March", "12th of March"),
]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
# hard terms: Solace = "SOL-iss"; Hakkanson = "HAK-un-sun"; Saccavino = "sak-uh-VEE-no"; Gallos = "GAL-ohs"; Townshend = "TOWN-zend"; Perlman = "PURL-mun"; Iroquois = "IR-uh-kwoy"; Willgrube = "WILL-groob";
#   Abemama; Tarawa = "tuh-RAH-wuh"; Eniwetok = "en-ih-WEE-tok"; Charan-Kanoa; Peleliu = "PEL-eh-loo"; Kerama Retto = "keh-RAH-mah RET-toh"; Iwo Jima = "EE-woh JEE-muh"; Arizona; Oklahoma; West Virginia

# ---- on-screen labels (per footage id). Only k25_dec7 is film of the Dec 7 attack itself and it does not show the Solace.
_TAG = {
 "dec7": ("U.S. NAVY FILM · PEARL HARBOR, DEC. 7, 1941", "THE ATTACK · THE SOLACE IS NOT SHOWN"),
 "yard": ("U.S. NAVY FILM · PEARL HARBOR, 1942", "AFTER THE ATTACK · ILLUSTRATIVE · NOT THE SOLACE"),
 "ship": ("1945 NAVY FILM · IWO JIMA AREA", "ILLUSTRATIVE · SHIP NOT CONFIRMED · NOT PEARL HARBOR, NOT 1941"),
 "navy": ("U.S. NAVY FILM · PACIFIC, 1942-45", "ILLUSTRATIVE · NOT THE EVENT NAMED"),
 "oki":  ("1945 NAVY FILM · OKINAWA INVASION FLEET", "ILLUSTRATIVE · NOT THE EVENT NAMED"),
}
for _i, (_t, _s, _o) in enumerate(LINES):
    for _sh in _s:
        if _sh[0].startswith("k25_"):
            LINES[_i] = (_t, _s, dict(_o, tag=_o.get('tag') or _TAG[_sh[0][4:]])); break

# ---- moving background under cards (frozen-picture gate): spare tail of each composite, see footage_plan.md
_BGS = [("k25_dec7", 71.5), ("k25_navy", 73.2), ("k25_ship", 102.7), ("k25_yard", 177.3), ("k25_oki", 84.3)]  # per-card spare offsets: base + 7.5 s * (use number of that composite)
_n = 0; _use = {}
def _bg(_c):
    _k = _use.get(_c, 0); _use[_c] = _k + 1
    return (_c, round(dict(_BGS)[_c] + 7.5 * _k, 1))   # a different spare offset for every card of one composite (frozen-picture gate)
for _i, (_t, _s, _o) in enumerate(LINES):
    _new = []
    for _sh in _s:
        if _sh[0].startswith("g:"):
            _c = "k25_navy" if _sh[0] == "g:timeline" else _BGS[_n % len(_BGS)][0]
            if _sh[0] != "g:timeline": _n += 1
            _sh = (_sh[0], _sh[1], dict(_sh[2], bg=_bg(_c)))
        _new.append(_sh)
    LINES[_i] = (_t, _new, _o)

META = dict(
    case=CASE, label="KEPT ALIVE · WAR MEDICINE", title="The Hospital Ship",
    hint="Solace, Pearl Harbor, Arizona, West Virginia, Oklahoma, Iroquois, Perlman, Hakkanson, Townshend, Bates, Gallos, Saccavino, Cunningham, Keefer, Ley, Willgrube, Coral Sea, Portland, Tarawa, Eniwetok, Saipan, Peleliu, Iwo Jima, Kerama Retto, Okinawa, Comfort, Ankara",
    imgs={},
    mute_nat=sorted({sh[0] for _l in LINES for sh in _l[1] if not sh[0].startswith(("g:", "img:"))}),
    training=[],
    credit=("Archival film (public domain, U.S. National Archives / U.S. Naval Photographic Center via the Internet Archive): see description. Footage is illustrative and marked on screen; no film of the Solace's boats or wards on December 7, 1941 is shown. Sources of facts: USS Solace action report (NHHC); NHHC Dictionary of American Naval Fighting Ships; U.S. Navy, Pearl Harbor: Navy Medical Activities; Navy Bureau of Medicine and Surgery and Defense Health Agency articles (DVIDS, 2023)."
            r"\NAppearance of U.S. government visual information does not imply endorsement. KEPT ALIVE is an independent channel, not affiliated with any government agency."
            r"\NFor education only. This is not medical advice."),
)
