# KEPT ALIVE · WAR MEDICINE · EP 22 — THE SAVE: The nurses who flew the wounded (WWII air evacuation; Elsie Ott 1943, Tunisia numbers, the 807th crash in Albania)
# Each entry: (vo_text, shots, opts). shot: C(clip, start) | G(graphic, **opts). opts: gap, tag, kind (calm|punch|tense|slow|drive|question)
# SOURCES (all opened 2026-12-13, see sources.md claim -> page): Nanney, "Army Air Forces Medical Services in World War II" (Air Force History and Museums Program, 1998; archive.org AAFMedicalServicesInWWII); Craven & Cate, "The Army Air Forces in World War II, vol. 7: Services Around the World" (archive.org DTIC_ADA440397, pp. 206-211, 537-538);
#   Air Force Medical Service articles "Lt. Elsie Ott and the first official aeromedical evacuation flight" and "Odyssey to freedom"; af.mil "Flight nurses revolutionize military medical care" (courtesy Air Force Museum); National Museum of the USAF Ott fact sheet; Agnes Jensen's own account (PBS, The Perilous Fight); Cate Lineberry / Harold Hayes Q&A (National Geographic, 2013).
# FOOTAGE: placeholders k22_* (composites built later from archive.org public-domain NARA / Navy films, see footage_plan.md). EVERY clip is ILLUSTRATIVE and labelled; no film of Ott's flight, of the Tunisia flights or of the Albania crash exists in the plan. No patients, litters, wounds or blood on screen.
# ---- CLIP PLAN (clip id -> intended visual; full windows in footage_plan.md) ----
# k22_r4d    : NPC-8916 Iwo Jima Mar 1945, color, R4D (C-47 type) transports on the airstrip, taxiing, tents (airfield windows only, no patients)      -> 'U.S. NAVY FILM, IWO JIMA, MARCH 1945 · ILLUSTRATIVE'
# k22_iwo    : NPC-8940 Iwo Jima Mar 1945, B&W, R4D landing and taking off, vehicles on the field (windows 20-110, 260-266, 450-480 only)                -> same chip
# k22_c54    : NPC-11498 Okinawa Apr 1945, color, 'AIR EVACUATION' sign, C-54 parked and taxiing (windows 84-100, 126-140 only)                          -> 'U.S. NAVY FILM, OKINAWA, APRIL 1945 · ILLUSTRATIVE'
# k22_nurse  : NPC-2656a 'WWII Flight Nurses, 1943' (Navy film), ONLY 10-16 s: C-47 side, door, takeoff (crop burned-in timecode)                         -> 'U.S. NAVY FILM, 1943 · NOT OTT'S FLIGHT'
# k22_tunisia: ARC-38954 (United News, Apr 1943) 250-370, 490; ARC-38950 (United News, 1943) 30-80 Tunisia roads and signs                                   -> 'UNITED NEWS, 1943 · TUNISIA · ILLUSTRATIVE'
# k22_sicily : ARC-38969 (United News, Jul 1943) 320-335, 372-405; NPC-1498b Licata 1943; NPC-1912 Palermo harbor and streets 1943                           -> 'SICILY, JULY-AUGUST 1943 FILM · ILLUSTRATIVE'
# k22_alps   : ARC-39000 (United News, Feb 1944) snow mountains and forest 210-216, 250-262, 280-284 (no figures on sleds)                                   -> 'ITALY, WINTER 1944 NEWSREEL · NOT ALBANIA'
# k22_naples : NPC-4932 Naples Oct 1943 street ruins 0-45, panorama 120-175                                                                                 -> 'NAPLES, OCTOBER 1943 · ILLUSTRATIVE'
# k22_pages  : page scans of Nanney 1998 pp. 9-15 and Craven & Cate vol. 7 pp. 208-211, 537-538 with yellow highlight, slow push-in                         -> 'U.S. AIR FORCE / ARMY AIR FORCES HISTORY (PAGE SCAN)'
C = lambda i, s, **k: (str(i), s, k)
G = lambda name, **k: ("g:" + name, 0, k)
CASE = "WAR MEDICINE · EP 22"
S = "<span style=\"color:#D63A2F\">{}</span>"
SRC_N = "SOURCE: NANNEY, ARMY AIR FORCES MEDICAL SERVICES IN WORLD WAR II (U.S. AIR FORCE, 1998)"
SRC_AFMS = "SOURCE: AIR FORCE MEDICAL SERVICE HISTORY ARTICLES; U.S. AIR FORCE MUSEUM"
SRC_CC = "SOURCE: CRAVEN AND CATE, THE ARMY AIR FORCES IN WORLD WAR II, VOL. 7 (1958), P. 208"

LINES = [
 # ---------------- COLD OPEN ----------------
 ("November eighth, nineteen forty-three. A transport plane takes off from Sicily for Bari, on Italy's east coast, about two hours away. On board are thirteen flight nurses, their medical technicians, and the flight crew. They are going to bring sick and wounded soldiers back.",
  [C("k22_r4d", 380.0)], dict(kind="punch")),
 ("They never reach Bari. A storm, a faulty compass and a dead radio carry the plane across the Adriatic Sea. When the crew spots a landing field, someone on the ground opens fire. The pilot climbs back into the clouds, and finally crash-lands in the hills of Albania, held by the Germans.",
  [C("k22_r4d", 296.0)], dict(kind="tense")),
 ("Everyone survives the landing. Then the walking begins. One of the nurses, Agnes Jensen, later wrote that she and her colleagues spent sixty-two days dodging enemy patrols on mountain trails, in rain, sleet and snow, always looking for food and a place to sleep. Dysentery, boils, hepatitis and lice followed them.",
  [C("k22_alps", 210.0)], dict(kind="tense")),
 ("This is the story of the nurses and medics who flew with the wounded in World War Two. The Air Force Museum counts one million, one hundred seventy-six thousand, forty-eight patients flown by air in the war. Only forty-six died on the way. How did the Army learn that flying patients was safe, when, the Air Force Medical Service says, its own Surgeon General was skeptical that airplanes could play a big part in bringing patients home? It begins almost ten months before Albania, with a nurse who had never been in an airplane.",
  [G("title", kicker=CASE, title="THE SAVE", sub="THE NURSES WHO " + S.format("FLEW") + " THE WOUNDED", size=190)], dict(kind="drive", gap=2.0)),

 # ---------------- I. THE FIRST FLIGHT ----------------
 ("First, the flight.",
  [G("chapter", case="JANUARY 1943", n="I", t="THE FIRST FLIGHT")], dict(gap=1.0, kind="calm")),
 ("January sixteenth, nineteen forty-three. Karachi, in what was then India. Second Lieutenant Elsie Ott, a twenty-nine-year-old Army nurse with barely a year in uniform, gets orders to leave for the United States within twenty-four hours. She is to escort five seriously ill patients to Walter Reed Hospital, near Washington.",
  [C("k22_nurse", 10.0)], dict(kind="normal")),
 ("The Air Force Medical Service describes what she had to work with. Ott had never flown before. No flight surgeon had screened the patients. She had no special instructions and no medical supplies, so she gathered a few dressings and medicines from the hospital ward. Her one helper was a staff sergeant who had recently been a patient there himself.",
  [C("k22_c54", 126.0)], dict(kind="normal")),
 ("The patients were just about every kind of case. Two lay on litters, paralyzed in the legs. Of the three ambulatory patients, one had early active tuberculosis, one a psychiatric illness judged non-violent for the trip, and one glaucoma.",
  [G("stat", a="5 PATIENTS", b="ONE ESCORT NURSE · NO AIR EVACUATION TRAINING · KARACHI TO WASHINGTON, JANUARY 1943", c=SRC_AFMS)], dict(kind="normal")),
 ("A DC-3 left Karachi early on January seventeenth. It stopped in Saudi Arabia, in Khartoum and in Maduguri, and reached Accra, in West Africa, on the evening of January twentieth. There the group changed to a C-87 Liberator, with mattresses laid in the aisle for the two litter patients. Four more stops. Morrison Field, Florida, on January twenty-third. Bolling Field, in Washington, on the twenty-fourth.",
  [G("timeline", kicker="JANUARY 1943 · KARACHI TO WASHINGTON", title="ELSIE OTT'S FLIGHT", events=[dict(y="JAN 16", t="Orders in Karachi"), dict(y="JAN 17", t="DC-3 leaves Karachi"), dict(y="JAN 20", t="Reaches Accra, then a C-87"), dict(y="JAN 23", t="Morrison Field, Florida"), dict(y="JAN 24", t="Bolling Field, Washington")], active=4, footer=SRC_AFMS)], dict(kind="drive")),
 ("Along the way, locals charged her patients for meals. Ott paid for those who had no money. At Accra and at West Palm Beach she arranged the next leg of air transport herself. The Air Force Medical Service says she moved her patients about eleven thousand miles in less than a week, nearly halfway around the world.",
  [C("k22_naples", 0.2)], dict(kind="normal")),
 ("An Army Air Corps officer put it this way, in words the Air Force Medical Service quotes: the future success and development of air evacuation rested in the hands of Lieutenant Ott during those seven days. Had she failed, it would be difficult to regain the lost confidence of all concerned.",
  [C("k22_pages", 0.2)], dict(kind="slow", tag=("U.S. AIR FORCE MEDICAL SERVICE ARTICLE · PAGE SCAN", "DOCUMENT · QUOTE AS PRINTED THERE"))),
 ("The Air Force Medical Service says she received the first Air Medal ever awarded to a woman in the history of the U.S. Army. And she asked for air evacuation duty. The Air Force Museum says the trip would normally have taken about three months by ship and ground transportation.",
  [C("k22_r4d", 200.0)], dict(kind="normal")),

 # ---------------- II. THE SCHOOL ----------------
 ("Next, the school.",
  [G("chapter", case="NOVEMBER 1942 – FEBRUARY 1943", n="II", t="THE SCHOOL")], dict(gap=1.0, kind="calm")),
 ("The Army Air Forces had already started training flight nurses at Bowman Field, near Louisville, Kentucky, in November nineteen forty-two. The first class graduated on February eighteenth, nineteen forty-three. Its honor graduate, Geraldine Dishroon, received the first wings ever presented to a flight nurse.",
  [C("k22_nurse", 12.0)], dict(kind="normal", tag=("U.S. NAVY FILMS, 1943 AND 1945 · AIRCRAFT · ARCHIVAL", "ILLUSTRATIVE · NOT BOWMAN FIELD"))),
 ("The Army's history of its air forces describes an eight-week course. Loading and unloading a plane. Parachute drill. Gas mask drill. Crash procedure. Simulated bombing and strafing attacks, and crawling along the ground under live machine-gun fire. Survival in every kind of climate. And swimming and rescue work fully clothed.",
  [C("k22_pages", 20.2)], dict(kind="normal")),
 ("The risk was real. The Air Force says the planes that carried the wounded also carried cargo, so they could not display the Red Cross. With nothing to show they were not combat aircraft, these flights were open to attack. For that reason, flight nurses and medical technicians were volunteers.",
  [C("k22_naples", 0.2)], dict(kind="tense")),
 ("By the end of the war, about five hundred Army nurses served in thirty-one medical air evacuation transport squadrons around the world.",
  [G("stat", a="31", b="MEDICAL AIR EVACUATION TRANSPORT SQUADRONS · ABOUT 500 ARMY FLIGHT NURSES", c=SRC_AFMS)], dict(kind="drive")),

 # ---------------- III. THE PROOF ----------------
 ("Then, the proof.",
  [G("chapter", case="TUNISIA AND SICILY · 1943", n="III", t="THE PROOF")], dict(gap=1.0, kind="calm")),
 ("In mid-January nineteen forty-three, American forces pushed into southern Tunisia, where there were few hospitals, roads or railways. The Air Force's history of Army Air Forces medicine gives the arithmetic. A motor ambulance took twelve to fifteen hours to reach the nearest hospital, in Constantine, Algeria. A hospital train took twenty to twenty-four hours. An airplane took one hour.",
  [C("k22_tunisia", 30.0), G("stat", a="1 HOUR", b="BY AIR TO CONSTANTINE, ALGERIA · AMBULANCE 12–15 HOURS · HOSPITAL TRAIN 20–24 HOURS · TUNISIA, 1943", c=SRC_N)], dict(kind="drive")),
 ("The workhorse was the C-47 transport. Most carried an evacuation kit with blood plasma, oxygen, morphine, portable heaters, first-aid medicine and bandages. A C-47 usually carried eighteen litter patients, and the standard crew was medical technicians and flight nurses.",
  [C("k22_tunisia", 490.0)], dict(kind="normal")),
 ("By May twenty-ninth, nineteen forty-three, the Twelfth Air Force had flown fifteen thousand patients out of Tunisia. One died in flight.",
  [G("stat", a="15,000 : 1", b="PATIENTS FLOWN FROM TUNISIA BY MAY 29, 1943 : DEATHS IN FLIGHT · TWELFTH AIR FORCE", c=SRC_N)], dict(kind="drive")),
 ("In July, during the invasion of Sicily, air evacuation began four days after the landings, on two-hour flights to North Africa. By the end of the campaign, aircraft had flown out four thousand, seven hundred fifty-five patients from the American sector, about half of them on litters. But ships carried many casualties too, because, the history says, a number of commanders and doctors still had concerns about the safety of flying patients.",
  [C("k22_sicily", 372.0)], dict(kind="normal")),
 ("The Army Air Forces' Air Surgeon, General Grant, wrote that in nineteen forty-three cargo and troop carrier planes in the Mediterranean evacuated about sixty-one thousand patients, about half of them on litters, and only one patient died in flight. He added that seriously wounded men, still under surgical anesthesia, were flown out of the Anzio beachhead with, in his words, no deaths or ill effects in flight, thanks to expert nursing care.",
  [C("k22_naples", 120.0)], dict(kind="normal")),
 ("None of it was risk free for the crews. The history says the flights put many nurses and other medical personnel at great risk of death or injury. In November nineteen forty-three, it says, a group of thirteen flight nurses and seventeen medical technicians in a transport plane went down in bad weather in German-held Albania.",
  [C("k22_sicily", 330.0)], dict(kind="tense", tag=("SICILY, 1943 FILMS (UNITED NEWS / U.S. NAVY) · ARCHIVAL", "ILLUSTRATIVE · NOT ALBANIA"))),

 # ---------------- IV. ALBANIA ----------------
 ("Back to Albania.",
  [G("chapter", case="ALBANIA · NOVEMBER 1943 – MARCH 1944", n="IV", t="THE WALK")], dict(gap=1.0, kind="calm")),
 ("The plane belonged to the newly formed Eight Hundred Seventh Medical Air Evacuation Transport Squadron, at Catania, Sicily. In its first three weeks of flying, the squadron had moved sixteen hundred fifty-one patients. On November eighth, after bad weather had kept them on the ground for three days, the squadron's commander sent more medics on one flight than ever before, to collect patients waiting at Bari and Grottaglie.",
  [C("k22_r4d", 420.0)], dict(kind="normal")),
 ("After the crash, the group left the plane with what it could carry, including the plane's one gun, and destroyed its secret coding equipment. An Albanian partisan leader, Hasan Gina, led them away before the Germans arrived. Medic Harold Hayes, twenty-one that November, later said that villagers sheltered and fed them, and that the Germans would likely have killed those villagers if they had been caught.",
  [C("k22_alps", 250.0)], dict(kind="tense")),
 ("The Army did not know where they were. Hayes said the military and their families knew only that they were missing. The Air Force account says the plane never reached its destination, and nobody had any idea where to begin searching.",
  [C("k22_naples", 0.2)], dict(kind="normal", tag=("NAPLES, OCTOBER 1943 (U.S. NAVY FILM) · ARCHIVAL", "ILLUSTRATIVE · NOT ALBANIA"))),
 ("They walked. The Air Force account puts the trek at about six hundred fifty miles over two months; Jensen counted more than eight hundred. They crossed mountains in a blizzard. The enlisted men wore only light field jackets. Hayes remembered that the shoes of the nurses wore out especially fast.",
  [C("k22_alps", 212.0)], dict(kind="tense")),
 ("Within a month, British agents learned of them and led them toward the coast. Jensen wrote that the Army Air Forces sent an OSS officer, Captain Lloyd Smith, to try to reach them.",
  [C("k22_naples", 0.2)], dict(kind="normal", tag=("NAPLES, OCTOBER 1943 (U.S. NAVY FILM) · ARCHIVAL", "ILLUSTRATIVE · NOT ALBANIA"))),
 ("Then, on December twenty-eighth, they watched a rescue fail. Jensen wrote that an attempt to rescue them by air ended in disappointment: the young British officer decided it was too risky to signal the planes to land, because German troops had occupied a nearby town days before. The Air Force account says thirty-one P-38 fighters, a British Wellington and two C-47s circled the field. The group could only watch them fly away.",
  [C("k22_tunisia", 175.0)], dict(kind="tense", tag=("UNITED NEWS, 1943 · TUNISIA CAMPAIGN · ARCHIVAL", "ILLUSTRATIVE · NOT ALBANIA"))),
 ("On January sixth, they met Captain Smith. With his help, Jensen wrote, they hiked non-stop through heavily patrolled coastal mountains. A British launch picked them up after midnight, and they reached Bari, in her words, exactly two months late.",
  [C("k22_alps", 262.0)], dict(kind="normal")),
 ("Three of the nurses had been separated from the group during an attack on the town of Berat and were left behind. According to the Air Force account, they reached safety in March. The account names no one who died. Lineberry, who wrote a book about the flight, says that the military forbade them from discussing it, even with their families.",
  [C("k22_naples", 0.2)], dict(kind="normal", tag=("NAPLES, OCTOBER 1943 (U.S. NAVY FILM) · ARCHIVAL", "ILLUSTRATIVE · NOT ALBANIA"))),

 # ---------------- V. THE NUMBERS ----------------
 ("Now, the numbers.",
  [G("chapter", case="1943 – 1945", n="V", t="THE NUMBERS")], dict(gap=1.0, kind="calm")),
 ("The evacuations flown by the Army Air Forces' Air Transport Command were still few in nineteen forty-three. Its history gives the count of patients evacuated: eight thousand, seven hundred sixty-seven in nineteen forty-three. A hundred seventeen thousand, one hundred fifty-one in nineteen forty-four. Two hundred twelve thousand, eight hundred nineteen in nineteen forty-five. A single patient could be counted up to three times, once for each leg of the trip.",
  [G("cards3", kicker="PATIENTS EVACUATED BY THE AIR TRANSPORT COMMAND · A PATIENT COULD BE COUNTED UP TO 3 TIMES", title="THREE YEARS", cards=[dict(h="8,767", t="1943", size=100), dict(h="117,151", t="1944", size=100), dict(h="212,819", t="1945", size=100)], footer=SRC_CC)], dict(kind="drive")),
 ("After D-Day, the first invasion casualties to fly home across the North Atlantic left Prestwick, Scotland, on June twenty-second, nineteen forty-four, and landed at Mitchel Field, New York, two days later. In the winter of the Battle of the Bulge, when European hospitals filled up, patients flew directly to Mitchel Field just three days after they were wounded.",
  [C("k22_sicily", 0.2)], dict(kind="normal")),
 ("The Air Transport Command's historians described the work. One or two flight nurses and a medical technician ordinarily flew with each plane. At a stop in a long flight, the team was often replaced by another, but when it was not relieved, however weary, it had to carry on for another leg. Patients, they wrote, were generally reluctant to call for care, so the attendants had to watch them closely.",
  [C("k22_pages", 60.2)], dict(kind="normal")),
 ("Not every flight ended safely. First Lieutenant Aleda Lutz flew one hundred ninety-six missions and evacuated more than thirty-five hundred men. In November nineteen forty-four, her plane crashed during an evacuation flight, and everyone aboard was killed. Seventeen flight nurses lost their lives in the war, the Air Force says.",
  [C("k22_r4d", 340.0)], dict(kind="slow")),

 # ---------------- VI. WHAT IT PROVED ----------------
 ("What did it prove?",
  [G("chapter", case="THE VERDICT", n="VI", t="WHAT IT PROVED")], dict(gap=1.0, kind="calm")),
 ("General Dwight Eisenhower, who commanded the European theater, told the press that we evacuated almost everyone from our forward hospitals by air, and it has unquestionably saved hundreds of lives, thousands of lives. That Air Force history reports that he rated air evacuation alongside sulfa drugs, penicillin, plasma and whole blood. That is a judgment, not a count.",
  [C("k22_r4d", 0.2)], dict(kind="normal")),
 ("The Museum's count is this. Out of one million, one hundred seventy-six thousand, forty-eight patients, forty-six died on the way. That number measures how safe the flights were. It does not say how many patients would have died on a slower road, train or ship. The history's own conclusion is that faster arrival at definitive medical care reduced deaths and speeded recovery.",
  [G("stat", a="46", b="DIED EN ROUTE OUT OF 1,176,048 PATIENTS AIR EVACUATED IN WORLD WAR II · U.S. AIR FORCE MUSEUM COUNT", c=SRC_AFMS)], dict(kind="drive")),
 ("In September nineteen forty-nine, Secretary of Defense Louis Johnson announced that aeromedical evacuation was now the preferred means of transporting the sick and wounded, in peacetime and in war.",
  [C("k22_naples", 0.2)], dict(kind="normal")),
 ("Elsie Ott went on to flight nurse training at Bowman Field, and then back to India with the Eight Hundred Third Medical Air Evacuation Squadron. She left the Army in nineteen forty-six as a captain.",
  [C("k22_r4d", 480.0)], dict(kind="slow")),
 ("Next time on KEPT ALIVE: the Navy's answer at sea in the Pacific, the hospital ship.",
  [C("k22_c54", 96.0)], dict(kind="calm")),
 ("This has been KEPT ALIVE: more stories from Army medical history.",
  [C("k22_r4d", 405.0)], dict(kind="calm")),
 ("For education only. This is not medical advice. If you have a health concern, talk to a doctor.",
  [G("end", title="KEPT ALIVE", sub="FOR EDUCATION ONLY · NOT MEDICAL ADVICE")], dict(kind="calm")),
]
# lines with empty text are on-screen cards only: drop them from the voice spec
LINES = [l for l in LINES if l[0]]

# ---- pauses: relay QA needs narration >= 12 dB over the pauses -> music-only gaps of 1.9 s (as 014-021)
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
 ("one million, one hundred seventy-six thousand, forty-eight", "1,176,048"), ("eight thousand, seven hundred sixty-seven", "8,767"),
 ("A hundred seventeen thousand, one hundred fifty-one", "117,151"), ("two hundred twelve thousand, eight hundred nineteen", "212,819"),
 ("four thousand, seven hundred fifty-five", "4,755"), ("sixteen hundred fifty-one", "1,651"), ("fifteen thousand", "15,000"),
 ("sixty-one thousand", "61,000"), ("thirty-five hundred", "3,500"), ("one hundred ninety-six", "196"), ("six hundred fifty miles", "650 miles"),
 ("more than eight hundred", "more than 800"), ("eleven thousand miles", "11,000 miles"), ("thirty-one P-38", "31 P-38"), ("sixty-two days", "62 days"),
 ("Eight Hundred Seventh", "807th"), ("Eight Hundred Third", "803rd"), ("twelve to fifteen hours", "12 to 15 hours"), ("twenty to twenty-four hours", "20 to 24 hours"),
 ("twenty-four hours", "24 hours"), ("twenty-nine-year-old", "29-year-old"), ("thirty-one medical", "31 medical"), ("thirteen flight nurses", "13 flight nurses"),
 ("seventeen medical technicians", "17 medical technicians"), ("three days", "3 days"), ("two months", "2 months"), ("about five hundred", "about 500"),
 ("forty-six", "46"), ("eighteen litter", "18 litter"), ("eight-week", "8-week"), ("one hour", "1 hour"), ("sixty-two", "62"),
]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
# hard terms: Ott = "OTT"; Karachi = "kuh-RAH-chee"; Khartoum = "kar-TOOM"; Maduguri = "mah-doo-GOO-ree"; Accra = "AH-kruh"; Bari = "BAH-ree"; Grottaglie = "grot-TAH-lyeh"; Catania = "kuh-TAY-nyuh"; Albania; Hasan Gina = "HAH-sahn GEE-nah"; Berat = "beh-RAHT"; Dishroon; Lutz; Prestwick = "PREST-wick"; Constantine; Bowman; Lineberry = "LIN-uh-bair-ee"; OSS

# ---- on-screen labels (per footage id). All footage is illustrative: no film of the specific events is claimed.
_TAG = {
 "r4d": ("U.S. NAVY FILM, IWO JIMA, MARCH 1945 · ARCHIVAL", "ILLUSTRATIVE · NOT THE FLIGHTS DESCRIBED"),
 "iwo": ("U.S. NAVY FILM, IWO JIMA, MARCH 1945 · ARCHIVAL", "ILLUSTRATIVE · NOT THE FLIGHTS DESCRIBED"),
 "c54": ("U.S. NAVY FILM, OKINAWA, APRIL 1945 · ARCHIVAL", "ILLUSTRATIVE · NOT THE FLIGHTS DESCRIBED"),
 "nurse": ("U.S. NAVY FILMS, 1943 AND 1945 · AIRCRAFT · ARCHIVAL", "ILLUSTRATIVE · NOT ELSIE OTT'S FLIGHT"),
 "tunisia": ("UNITED NEWS, 1943 · TUNISIA CAMPAIGN · ARCHIVAL", "ILLUSTRATIVE · NOT THE EVENT DESCRIBED"),
 "sicily": ("SICILY, 1943 FILMS (UNITED NEWS / U.S. NAVY) · ARCHIVAL", "ILLUSTRATIVE · NOT THE EVENT DESCRIBED"),
 "alps": ("UNITED NEWS NEWSREELS, 1943-44 · LANDSCAPES · ARCHIVAL", "ILLUSTRATIVE · NOT ALBANIA"),
 "naples": ("NAPLES, OCTOBER 1943 (U.S. NAVY FILM) · ARCHIVAL", "ILLUSTRATIVE · NOT THE EVENT DESCRIBED"),
 "pages": ("U.S. AIR FORCE / ARMY AIR FORCES HISTORY · PAGE SCAN", "DOCUMENT"),
}
for _i, (_t, _s, _o) in enumerate(LINES):
    for _sh in _s:
        if _sh[0].startswith("k22_"):
            LINES[_i] = (_t, _s, dict(_o, tag=_o.get('tag') or _TAG[_sh[0][4:]])); break

# ---- footage starts + moving background under cards (frozen-picture gate): sequential allocation from make_clips.py (k22_offsets.json)
import json as _json
_OFF = _json.load(open("/home/claude/keptalive_media/episodes/022-flight-nurses-albania/k22_offsets.json"))
_BYLINE = {}
for _k, _v in _OFF.items():
    _c, _l = _k.split("|"); _BYLINE.setdefault(_l, []).append((_c, _v))
for _i, (_t, _s, _o) in enumerate(LINES):
    _new = []
    for _sh in _s:
        if _sh[0].startswith("g:"):
            _c, _a = _BYLINE.get(f"{_i}g", _BYLINE.get(str(_i)))[-1]
            _sh = (_sh[0], _sh[1], dict(_sh[2], bg=(_c, _a)))
        elif _sh[0].startswith("k22_"):
            _sh = (_sh[0], {10: 0.2, 14: 25.2, 36: 50.2}[_i] if _sh[0] == "k22_pages" else _OFF[f"{_sh[0]}|{_i}"], _sh[2])
        _new.append(_sh)
    LINES[_i] = (_t, _new, _o)

META = dict(
    case=CASE, label="KEPT ALIVE · WAR MEDICINE", title="The Save",
    hint="Ott, Karachi, Khartoum, Maduguri, Accra, Bolling, Dishroon, Bowman, Constantine, Catania, Bari, Grottaglie, Albania, Hasan Gina, Berat, Agnes Jensen, Lloyd Smith, OSS, Hayes, Lineberry, Aleda Lutz, Prestwick, Mitchel, Eisenhower, C-47, C-54, P-38",
    imgs={},
    mute_nat=sorted({sh[0] for _l in LINES for sh in _l[1] if not sh[0].startswith(("g:", "img:"))}),
    training=[],
    credit=("Archival film and page scans (public domain, U.S. National Archives / U.S. Navy / U.S. Army Air Forces via the Internet Archive): see description. Footage is illustrative and marked on screen; it does not show the specific events described. Sources of facts: U.S. Air Force Medical Service and Air Force Museum articles; Nanney, Army Air Forces Medical Services in World War II (1998); Craven and Cate, The Army Air Forces in World War II, vol. 7."
            r"\NAppearance of U.S. government visual information does not imply endorsement. KEPT ALIVE is an independent channel, not affiliated with any government agency."
            r"\NFor education only. This is not medical advice."),
)
