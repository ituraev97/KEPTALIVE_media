# KEPT ALIVE · WAR MEDICINE · EP 19 — THE SAVE: how the helicopter learned to carry the wounded in the Korean War (1950-53)
# Each entry: (vo_text, shots, opts). shot: C(clip, start) | G(graphic, **opts). opts: gap, tag, kind (calm|punch|tense|slow|drive|question)
# SOLE SOURCE: Dorland & Nanney, "Dust Off: Army Aeromedical Evacuation in Vietnam" (U.S. Army Center of Military History, 1982), Chapter I "The Early Years", pp. 3-20. See sources.md (claim -> page). Written 2026-12-10. Fact-checked 2026-12-11 (see factcheck.md). Voice NOT ordered.
# FOOTAGE: placeholders only; footage is sourced later. Every clip is ILLUSTRATIVE archival film/photo, never claimed as the event described. No gore, no patient faces.
# ---- CLIP PLAN (clip id -> intended visual; archival film / photos only; label every shot ILLUSTRATIVE; PD sources: NARA, LOC, archive.org US Army/Air Force/Navy films, DVIDS/Army historical photos) ----
# k19_open   : Korean War winter 1951 landscape/snow, small village school or schoolyard, Army H-13 or Air Force H-5 helicopter on a snowy field (US Army Signal Corps / USAF film, archive.org / NARA), labelled 'ILLUSTRATIVE · NOT THIS EVENT'
# k19_heli   : H-13 Sioux / H-5 helicopter flying, taking off, hovering; litter pods on skids seen from outside (NARA / archive.org Army films 1950-53), labelled with year; NO patient faces
# k19_field  : Korean mountains and rice paddies, soldiers marking a landing zone with panels or smoke, jeep/litter-bearer carries seen in wide shot only (Signal Corps film, labelled); NO wounds, NO faces
# k19_hosp   : MASH tents / hospital compound from the outside in wide shots, the Army Medical Service in Korea (Signal Corps film / photos); surgery only in wide shots, no patients identified
# k19_map    : Korean Peninsula map / front-line map 1950-53 (NARA / Wikimedia public-domain maps) or own animated map graphic; labelled 'MAP'
# k19_early  : early aviation and evacuation archive: 1909-1912 Wright Flyer era film, WWI ambulances, Civil War ambulance wagons (LOC / NARA stills), 1944 Sikorsky R-4 film, labelled by year
# k19_port   : public-domain portraits/stills of named people (Letterman, Dovell etc. only if a PD photo exists; otherwise use none), as Ken-Burns stills
# k19_ship   : Navy hospital ship at Inchon / Pusan harbor (Consolation, Jutlandia: NHHC / NARA / Wikimedia PD), labelled 'ILLUSTRATIVE'
# k19_maint  : helicopter maintenance in the field, mechanics at an H-13 (Army films 1951-53), labelled
# k19_end    : helicopter silhouette at dusk / modern Army air ambulance (DVIDS), labelled 'TODAY'
C = lambda i, s, **k: (str(i), s, k)
G = lambda name, **k: ("g:" + name, 0, k)
CASE = "WAR MEDICINE · EP 19"
S = "<span style=\"color:#D63A2F\">{}</span>"
SRC_DO = "SOURCE: DORLAND & NANNEY, DUST OFF (U.S. ARMY CMH, 1982)"

LINES = [
 # ---------------- COLD OPEN ----------------
 ("January thirteenth, nineteen fifty-one. Korea. A helicopter pilot, Captain Albert Sebourn, receives an urgent call for air evacuation. A unit at a schoolhouse is surrounded by a large Chinese Communist force.",
  [C("k19_open", 0.2)], dict(kind="punch")),
 ("Their only defense is the edge of a one-acre schoolyard. Sebourn lands in it, and shuts down the engine. A mortar round hits beside the helicopter. Nobody is hurt, but the aircraft is damaged. When he tries to restart it, the battery is dead.",
  [C("k19_heli", 0.2)], dict(kind="tense")),
 ("The next morning, a second pilot, Captain Joseph Hely, flies in with ammunition. Enemy machine guns fire tracers at him. He spirals down into the schoolyard, loads two patients, and spirals out. Both pilots won the Distinguished Flying Cross.",
  [C("k19_field", 0.2)], dict(kind="tense")),
 ("That flight broke the rule that helicopters stay out of range of enemy weapons. And when the war began, the Army Medical Service did not command a single helicopter. This is the story of how the helicopter learned to carry the wounded in Korea.",
  [G("title", kicker=CASE, title="THE SAVE", sub="HOW THE HELICOPTER " + S.format("LEARNED TO CARRY THE WOUNDED"), size=200)], dict(kind="drive", gap=2.0)),

 # ---------------- I. THE IDEA ----------------
 ("First, the idea.",
  [G("chapter", case="BEFORE KOREA", n="I", t="THE IDEA")], dict(gap=1.0, kind="calm")),
 ("Moving the wounded was always a problem. After the first big battle of the Civil War, at Bull Run, many of about one thousand Union wounded depended on friends and relatives to pick them up in a family carriage. Three days later, hundreds still lay where they had fallen.",
  [C("k19_early", 0.2)], dict(kind="calm")),
 ("The Army learned. Major Jonathan Letterman designed a chain of evacuation. It had two goals. Shorten the time between wounding and lifesaving surgery. And carry a casualty no farther to the rear than his wounds demanded.",
  [C("k19_early", 18.2)], dict(kind="normal")),
 ("Then came aircraft. In nineteen oh nine, at Pensacola, Florida, Captain George Gosman, an Army doctor, helped build a craft in which the pilot would sit beside the patient. On its first powered flight it crashed into a tree. He predicted, at one conference, that thousands of patients would be saved by air evacuation. His audience thought the idea impractical.",
  [C("k19_early", 36.2)], dict(kind="normal")),
 ("The helicopter came later. On April twenty-third, nineteen forty-four, Lieutenant Carter Harman took a litter-bearing Sikorsky to pick up a stranded party with casualties in Burma. The history calls it the Army's first helicopter medical evacuation mission.",
  [C("k19_early", 61.2)], dict(kind="normal")),
 ("But in World War Two, most evacuation from the front was still by ground ambulance. Then, in nineteen forty-seven, a new law created the Air Force and left the Army with only about two hundred light planes and helicopters. When Korea began three years later, the Army Medical Service still had no helicopter ambulance units.",
  [C("k19_early", 78.8)], dict(kind="slow")),

 # ---------------- II. KOREA ----------------
 ("Then the war began.",
  [G("chapter", case="JULY – AUGUST 1950", n="II", t="KOREA")], dict(gap=1.0, kind="calm")),
 ("In July nineteen fifty, one evacuation hospital and one Mobile Army Surgical Hospital, a MASH, supported all American forces in Korea. By the end of the year there were four mobile surgical hospitals. The buildup was timely. Between July seventh and December thirty-first, United Nations forces suffered nearly sixty-two thousand casualties.",
  [C("k19_hosp", 0.2)], dict(kind="normal")),
 ("Korea was mountainous, and its roads were poor and insecure. The Army history says that carrying the wounded rearward by litter bearers or jeep ambulances seriously aggravated a patient's condition, and often produced fatal complications.",
  [C("k19_field", 39.2)], dict(kind="tense")),
 ("Lieutenant General Walton Walker, who commanded the Eighth Army, wanted the mobile surgical hospitals as close to the front as possible. They stood from five to forty kilometers behind it. The question was how to get the wounded there in time.",
  [C("k19_map", 0.2)], dict(kind="normal")),
 ("The Air Force, the history says, pioneered helicopter ambulances in Korea. In July nineteen fifty, a helicopter detachment of the Third Air Rescue Squadron began getting requests to bring out forward Army casualties from places ground vehicles could not reach.",
  [C("k19_heli", 26.2)], dict(kind="normal")),
 ("On August third, Colonel Chauncey Dovell, the Eighth Army Surgeon, tested an H five helicopter in the courtyard of a teachers' college in Taegu. A Stokes litter fit the compartment. With two patients and Dovell aboard, the helicopter lifted off, cleared the telephone poles, and landed perfectly. Dovell asked to see a long flight, so the pilot flew them one hundred kilometers to a hospital at Pusan.",
  [C("k19_heli", 43.2)], dict(kind="drive")),
 ("A week later, on August tenth, Lieutenant General Earle Partridge, the Fifth Air Force commander, authorized Air Force helicopters for front-line evacuations.",
  [C("k19_heli", 70.2)], dict(kind="calm")),

 # ---------------- III. THE ARMY'S OWN ----------------
 ("The Army wanted its own.",
  [G("chapter", case="1951", n="III", t="THE ARMY'S OWN")], dict(gap=1.0, kind="calm")),
 ("The Air Force carried the Army's front-line casualties until the end of the year. That gave the Army time to ship over its own helicopter detachments. Late in nineteen fifty, the Army deployed four detachments to Korea, each authorized four H thirteen Sioux helicopters.",
  [C("k19_heli", 84.2)], dict(kind="normal")),
 ("These detachments had no medical personnel. Each was attached to a mobile surgical hospital. The crews drew their rations and quarters from the MASH, and got aircraft parts from wherever they could be found.",
  [C("k19_hosp", 32.2)], dict(kind="normal")),
 ("The Second Helicopter Detachment became operational on January first, nineteen fifty-one. The First never did. Commanders transferred all of its aircraft to other units.",
  [C("k19_maint", 0.2)], dict(kind="calm")),
 ("At the height of the war, the three working detachments had only eleven aircraft. By the end of the war they had evacuated about seventeen thousand seven hundred casualties. Helicopters brought ten to twenty percent of the patients who reached the mobile surgical hospitals.",
  [G("stat", a="11 AT PEAK · ABOUT 17,700 BY WAR'S END", b="ARMY HELICOPTER DETACHMENTS · CASUALTIES EVACUATED (OTHER HELICOPTERS ALSO FLEW MEDEVACS)", c=SRC_DO)], dict(kind="drive")),
 ("Getting a helicopter was slow. A request started at a casualty collecting station or a battalion aid station. It went up to the division surgeon, then the corps surgeon, then the Eighth Army Surgeon, who decided if the mission was valid. The history says this often delayed a mission for hours. Sometimes the mission was cancelled, because the casualty had already died.",
  [C("k19_field", 57.2)], dict(kind="slow")),
 ("Fixes came. The Eighth Army Surgeon gave approval authority to the corps surgeons. And detachments began to place a single helicopter on standby at clearing stations just behind the front.",
  [C("k19_hosp", 48.2)], dict(kind="normal")),
 ("But the aircraft had no radios. Even the detachment headquarters had none in the first months. Pilots and soldiers on the ground had to use smoke signals and hand gestures.",
  [C("k19_field", 79.2)], dict(kind="tense")),

 # ---------------- IV. THE POD ----------------
 ("Then there was the helicopter itself.",
  [G("chapter", case="THE H-13 SIOUX", n="IV", t="THE POD")], dict(gap=1.0, kind="calm")),
 ("The H thirteen had a large plexiglass bubble over the cockpit. It could carry a pilot, one passenger, and two patients on external litters. The history says it simply had not been designed for medical evacuation in mountainous terrain.",
  [C("k19_heli", 120.2)], dict(kind="normal")),
 ("When the Second Detachment arrived, its helicopters had no litter platforms, no attaching points, and not even litters. Captain Sebourn went to the Navy hospital ship in Inchon Harbor. The Navy gave him eight Stokes litters.",
  [C("k19_ship", 0.2)], dict(kind="normal")),
 ("Lieutenant Joseph Bowler found heavy steel wire, and a welder built a lid with a plexiglass window. The whole thing was covered in aircraft fabric and several coats of aircraft dope, a kind of paint, painted again and again in the cold, sleet, and snow of the Korean winter.",
  [C("k19_maint", 14.2)], dict(kind="normal")),
 ("The crews also ducted warm air off the engine manifolds into the litters. In July nineteen fifty-one, Bell Aircraft sent a better mount. But its covers were usually torn up by the slipstream after just thirty days. So the men of the detachments made their own covers from pup tent shelter halves. They used their own money and Korean labor.",
  [C("k19_maint", 34.2)], dict(kind="calm")),
 ("With no medical corpsman aboard, pilots noticed that many casualties needed transfusions before the flight. Lieutenant Colonel James Brown, who commanded a mobile surgical hospital, devised a method to give them during the flight, with the bottle fixed inside the cockpit. Bell later built it into its D-model helicopters.",
  [C("k19_heli", 138.2)], dict(kind="normal")),

 # ---------------- V. THE RULES AND THE FIRE ----------------
 ("The pilots wrote their own rules.",
  [G("chapter", case="FEBRUARY – SEPTEMBER 1951", n="V", t="THE RULES")], dict(gap=1.0, kind="calm")),
 ("In February nineteen fifty-one, Lieutenant Colonel Carl Dubuy, who commanded the First MASH, wrote procedures. Ask for a helicopter only for serious wounds. Mark the pickup site with colored panels. Pick the lowest site around, to ease the strain on the minimally powered H thirteen. And never request a landing zone under hostile fire.",
  [C("k19_field", 93.2)], dict(kind="drive")),
 ("On June twenty-third, nineteen fifty-one, the Eighth Army Surgeon issued a statement. Helicopter evacuation was only for nontransportable and critically ill or injured patients who needed care not available at forward facilities. It noticeably reduced unnecessary missions.",
  [C("k19_map", 27.2)], dict(kind="normal")),
 ("Rules could not remove the danger. In September nineteen fifty-one, a pilot was sent to pick up two wounded men from a Turkish brigade. He could not communicate with them. A Turkish observation plane led him to a wooded mountain top. The trees were too high to land.",
  [C("k19_field", 118.2)], dict(kind="tense")),
 ("As the pilot later recalled, he flew in close, until the rotor blades brushed the treetops. The Turks understood. They chopped down enough trees for him to land on a ridge. Chinese mortars began firing at him, but he got both wounded men out.",
  [C("k19_heli", 161.2)], dict(kind="punch")),
 ("Another time, in the Iron Triangle, a CBS correspondent named Robert Pierpoint flew with the Fourth Helicopter Detachment. Thirty minutes after the call went out, the helicopter landed on a paddy marked with colored panels. A mortar round hit about thirty feet from the tail. Everyone scrambled up the hill.",
  [C("k19_field", 137.2)], dict(kind="tense")),
 ("The company commander called artillery on the mortar positions. Then the casualties were loaded, and the pilot took off in a smoke-filled cockpit. They landed at the hospital at twenty-one twenty hours, reading the instruments by a flashlight a soldier had given them.",
  [C("k19_heli", 181.2)], dict(kind="drive")),
 ("The history says enemy ground resistance to air ambulances never became a severe problem in Korea, as it later did in Vietnam. But many landing zones were within range of enemy artillery and mortars.",
  [C("k19_field", 158.2)], dict(kind="normal")),

 # ---------------- VI. THE LIMITS ----------------
 ("And then there were the limits.",
  [G("chapter", case="1951 – 1952", n="VI", t="THE LIMITS")], dict(gap=1.0, kind="calm")),
 ("The biggest problem was keeping the helicopters flying. By late nineteen fifty-two, the eleven air ambulance helicopters in Korea competed with about six hundred thirty-five other, nonmedical Army helicopters for whatever resources American industry could provide.",
  [C("k19_maint", 63.2)], dict(kind="normal")),
 ("In one three-month period in nineteen fifty-two, one Army unit lost about one-third of its potential aircraft days to parts shortages. The history says this cost lives, because the unit could not answer every request. Its commander asked for a fifth helicopter for each detachment. It was not granted.",
  [G("stat", a="ABOUT 1/3", b="OF ONE UNIT'S POSSIBLE FLYING DAYS LOST TO PARTS SHORTAGES · 3 MONTHS, 1952", c=SRC_DO)], dict(kind="slow")),
 ("The H thirteen also could not stay up long enough. Its standard fuel could not keep it flying the two hours or more that many evacuation flights took. Pilots refueled at the pickup site, or carried extra fuel in five-gallon cans. And its battery was too weak to guarantee a restart, so pilots practiced hot refueling in the field. The history calls it dangerous, but it seemed safer than being unable to restart near the front line.",
  [C("k19_maint", 81.2)], dict(kind="normal")),
 ("The H thirteen D helicopters the pilots flew had no instrument lights and no gyroscopic attitude indicators. So most evacuation missions flew in daylight. In extreme emergencies, pilots finished a night mission with a flashlight held between their legs. The history says the flickering beam often produced a blinding glare.",
  [C("k19_heli", 200.2)], dict(kind="slow")),
 ("By the second year, helicopters were also routinely carrying whole blood to the mobile surgical hospitals. Carried by truck over rough roads, it tended to break down or clot. They flew some critical patients to airstrips, and to the hospital ships Consolation and Jutlandia.",
  [C("k19_ship", 17.2)], dict(kind="normal")),

 # ---------------- VII. WHAT CHANGED ----------------
 ("What did Korea change?",
  [G("chapter", case="1952 – 1955", n="VII", t="WHAT CHANGED")], dict(gap=1.0, kind="calm")),
 ("Korea convinced the Army that helicopter ambulances deserved a permanent organization. The Surgeon General wanted the detachments to belong to the Medical Service, and wanted medical personnel, not aviators from other branches, at the controls.",
  [C("k19_hosp", 63.2)], dict(kind="normal")),
 ("On August twentieth, nineteen fifty-two, a new table of organization created an air ambulance detachment of seven officers, twenty-one enlisted men, and five helicopters. The first such unit, the Fifty-third Medical Detachment, was activated on October fifteenth at Fort Sam Houston, Texas.",
  [C("k19_early", 100.8)], dict(kind="normal")),
 ("In November nineteen fifty-two, the Surgeon General's office set up an Army Aviation Section. On its advice, the Surgeon General recommended that every aircraft the Army chose be considered for use as an air ambulance. Later, in nineteen fifty-five, a design competition for a new utility helicopter was won by Bell's prototype of the UH-1 Iroquois, the Huey. It became the Army's standard ambulance helicopter in Vietnam.",
  [C("k19_end", 6.2)], dict(kind="drive")),
 ("The Army also trained its own medical pilots. Eight Medical Service Corps officers began flight training in October nineteen fifty-two. Seven graduated on February twenty-eighth, nineteen fifty-three. None flew in Korea before the armistice.",
  [C("k19_maint", 109.2)], dict(kind="normal")),
 ("After the war, Lieutenant Colonel Spurgeon Neel promoted air ambulances in medical and aviation journals. He argued that, with better communications, a well-equipped helicopter could land at or near the place of wounding. But the history is careful. Korea, and the French war in Indochina, had given only limited, imperfect tests. The potential was obvious, but not fully proven.",
  [C("k19_hosp", 83.2)], dict(kind="slow")),
 ("The next test came in Vietnam, where, the history says, helicopter ambulances moved almost nine hundred thousand American and allied sick and wounded. The two numbers are not counted the same way. But Korea is where the Army learned it: a few Army detachments, only eleven helicopters at their peak, litters improvised from steel wire and fabric, and pilots flying without radios.",
  [G("stat", a="ABOUT 17,700 · ALMOST 900,000", b="KOREA: EVACUATED BY THE 3 ARMY DETACHMENTS · VIETNAM: U.S. AND ALLIED SICK AND WOUNDED · COUNTED DIFFERENTLY", c=SRC_DO)], dict(kind="drive")),
 ("Next time on KEPT ALIVE: another story of how medicine keeps people alive under pressure.",
  [C("k19_end", 36.7)], dict(kind="calm")),
 ("For education only. This is not medical advice. If you have a health concern, talk to a doctor.",
  [G("end", title="KEPT ALIVE", sub="FOR EDUCATION ONLY · NOT MEDICAL ADVICE")], dict(kind="calm")),
]

# ---- pauses: relay QA needs narration >= 12 dB over the pauses -> music-only gaps of 1.9 s (as 014-018)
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
 ("seventeen thousand seven hundred", "17,700"), ("nine hundred thousand", "900,000"), ("sixty-two thousand", "62,000"),
 ("six hundred thirty-five", "635"), ("one hundred kilometers", "100 kilometers"), ("five to forty kilometers", "5 to 40 kilometers"),
 ("ten to twenty percent", "10 to 20 percent"), ("five-gallon", "5-gallon"),
 ("one thousand Union wounded", "1,000 Union wounded"), ("two hundred light planes", "200 light planes"),
 ("seven officers, twenty-one enlisted men, and five helicopters", "7 officers, 21 enlisted men, and 5 helicopters"),
 ("eight Stokes litters", "8 Stokes litters"), ("eleven aircraft", "11 aircraft"), ("eleven air ambulance helicopters", "11 air ambulance helicopters"),
 ("thirty feet", "30 feet"), ("thirty days", "30 days"), ("Thirty minutes", "30 minutes"), ("one-acre", "1-acre"),
 ("Fifty-third", "53rd"), ("H thirteen D", "H-13D"), ("H thirteen", "H-13"), ("H five", "H-5"), ("twenty-one twenty hours", "2120 hours"), ("Eight Medical Service Corps", "8 Medical Service Corps"), ("Seven graduated", "7 graduated"),
]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
# hard terms: Sebourn = "SEE-born"; Hely = "HEE-lee"; Dovell = "doh-VELL"; Dubuy = "doo-BWEE"; Taegu = "TEH-goo"; Pusan = "POO-sahn"; Choksong-ni (not spoken); Pierpoint = "PEER-point"; Chunchon (not spoken); Neel = "NEEL"; Letterman = "LET-er-man"; Jutlandia = "yoot-LAN-dee-ah"; Sikorsky = "sih-KOR-skee"; Inchon = "IN-chon"

# ---- on-screen labels (per footage id). All footage is illustrative: no film of the specific events is claimed.
_TAG = {
 "open": ("KOREA-ERA U.S. MARINE FILM · ARCHIVAL", "ILLUSTRATIVE · NOT THIS EVENT"),
 "heli": ("1950s HELICOPTER FILM · ARCHIVAL", "ILLUSTRATIVE · NOT THIS EVENT"),
 "field": ("KOREA-ERA MARINE AND ARMY FILM", "ILLUSTRATIVE · NOT THIS EVENT"),
 "hosp": ("ARMY MOBILE HOSPITAL FILM, 1951 · ARCHIVAL", "ILLUSTRATIVE · NOT THIS EVENT"),
 "map": ("KOREA · MAP", "MAP"),
 "early": ("1860s PHOTOS · 1909 · 1943 · 1918 · 1952 FILM", "ILLUSTRATIVE · NOT THIS EVENT"),
 "port": ("PUBLIC-DOMAIN PHOTOS", "HISTORICAL PHOTOS"),
 "ship": ("U.S. NAVY SHIP FILM · ARCHIVAL", "ILLUSTRATIVE · NOT THIS EVENT"),
 "maint": ("ARMY H-19 TRAINING FILM, 1956", "ILLUSTRATIVE · NOT THIS EVENT"),
 "end": ("ARCHIVAL HELICOPTER FILM · 1960s", "ILLUSTRATIVE · NOT KOREA"),
}
for _i, (_t, _s, _o) in enumerate(LINES):
    for _sh in _s:
        if _sh[0].startswith("k19_"):
            LINES[_i] = (_t, _s, dict(_o, tag=_TAG[_sh[0][4:]])); break

# ---- moving background under cards (frozen-picture gate): dark blurred continuous archival film, lighten-blended
_BGS = [("k19_field", 18.2), ("k19_heli", 19.2), ("k19_field", 33.2), ("k19_hosp", 25.2), ("k19_heli", 103.2), ("k19_map", 20.2), ("k19_maint", 56.2), ("k19_end", 0.2), ("k19_field", 173.2), ("k19_heli", 223.2), ("k19_field", 195.2), ("k19_hosp", 111.2)]
_n = 0
for _i, (_t, _s, _o) in enumerate(LINES):
    _new = []
    for _sh in _s:
        if _sh[0].startswith("g:"):
            _c, _a = _BGS[_n % len(_BGS)]; _n += 1
            _sh = (_sh[0], _sh[1], dict(_sh[2], bg=(_c, _a)))
        _new.append(_sh)
    LINES[_i] = (_t, _new, _o)

META = dict(
    case=CASE, label="KEPT ALIVE · WAR MEDICINE", title="The Save",
    hint="Sebourn, Hely, Dovell, Dubuy, Pierpoint, Neel, Letterman, Gosman, Harman, Partridge, Walker, Taegu, Pusan, Inchon, H-13 Sioux, H-5, Stokes litter, MASH, Jutlandia, Iroquois",
    imgs={},
    mute_nat=sorted({sh[0] for _l in LINES for sh in _l[1] if not sh[0].startswith(("g:", "img:"))}),
    training=[],
    credit=("Archival film and photographs (public domain): see description. Footage is illustrative and marked on screen; it does not show the specific events described. Source of facts: Dorland and Nanney, Dust Off: Army Aeromedical Evacuation in Vietnam (U.S. Army Center of Military History, 1982), Chapter I."
            r"\NAppearance of U.S. government visual information does not imply endorsement. KEPT ALIVE is an independent channel, not affiliated with any government agency."
            r"\NFor education only. This is not medical advice."),
)
