# KEPT ALIVE · THE SAVE 017 — Blood for Vietnam: how whole blood (21-day life) was collected, flown across the Pacific and moved forward; Maj. William S. Collins II and the $1.40 styrofoam box
# Each entry: (vo_text, shots, opts). shot: C(clip, start) | G(graphic, **opts) | I(img). opts: gap, tag, kind (calm|punch|tense|slow|drive|question)
# Source for EVERY fact: Spurgeon Neel, Medical Support of the U.S. Army in Vietnam 1965-1970 (CMH Pub 90-16, 1973, public domain), chapter IX pp.114-126 + p.49 + p.96 + p.70; numbers read on the page scans (see sources.md). Written 2026-12-06 (START run).
# Picture plan: see PREP.md (>= 8 distinct footage sources + page scans/cards; clip ids k17_* are placeholders to be built by make_clips.py in the FINISH run; never reuse ids in used_clips.json).
C = lambda i, s, **k: (str(i), s, k)
G = lambda name, **k: ("g:" + name, 0, k)
I = lambda n, **k: ("img:" + n, 0, k)
CASE = "THE SAVE · 017"
S = "<span style=\"color:#2BB3A3\">{}</span>"
SRC = "SOURCE: NEEL, MEDICAL SUPPORT OF THE U.S. ARMY IN VIETNAM (U.S. ARMY CMH, 1973)"

LINES = [
 # ---------------- COLD OPEN ----------------
 ("In the Vietnam War, blood had a clock. The Army's history says that from donor to patient, liquid whole blood had a life expectancy of twenty-one days.",
  [C("k17_open", 0.5), C("k17_open", 10.0)], dict(kind="punch")),
 ("And the blood was usually four to seven days old before it even arrived in Vietnam. It had to be collected, tested, iced, and flown across the Pacific. Then it had to be carried forward to the hospitals before the clock ran out.",
  [C("k17_air", 0.5), C("k17_air", 12.0), C("k17_open", 22.0)], dict(kind="tense")),
 ("The Army's history says the most desirable blood is the freshest available, of the recipient's own group and type, fully processed and cross matched. It calls that combination of perfections difficult to achieve in war.",
  [G("doc", header="U.S. ARMY CENTER OF MILITARY HISTORY · 1973", title="THE MILITARY BLOOD PROGRAM", tsize=64, body="Blood is perishable, and its useful life is short. From donor to patient, liquified whole blood has a life expectancy of 21 days.", source=SRC)], dict(kind="normal")),
 ("This is the story of how the Army built a blood system across the Pacific, and of a major who changed the box.",
  [G("title", kicker=CASE, title="BLOOD", sub="HOW IT " + S.format("REACHED VIETNAM") + " IN TIME", size=230)], dict(kind="drive", gap=2.0)),

 # ---------------- I. A SMALL PROBLEM ----------------
 ("It began small.",
  [G("chapter", case="1965", n="I", t="A SMALL PROBLEM")], dict(gap=1.0, kind="calm")),
 ("The history says a single American hospital in Vietnam, the Eighth Field Hospital, administered all whole blood transfusions until the spring of nineteen sixty-five. Every ten days, ten units of universal donor blood were shipped to it from Japan.",
  [C("k17_port", 0.5), C("k17_port", 14.0), C("k17_hosp", 0.5)], dict(kind="normal")),
 ("Seldom did demand exceed supply. Even when the Viet Cong attacked Qui Nhon and Pleiku in February nineteen sixty-five, the Four Hundred Sixth Mobile Medical Laboratory bled local donors to supply the one hundred twenty-three units needed.",
  [C("k17_hosp", 12.0), I("p115", kb="in")], dict(kind="normal")),
 ("The medical officers who planned the system could not see what was coming. The history says they could not envision that the need would climb from fewer than a hundred units a month in nineteen sixty-five to eight thousand by February nineteen sixty-six, more than thirty thousand a month by nineteen sixty-eight, and thirty-eight thousand in February nineteen sixty-nine.",
  [G("stat", a="38,000", b="UNITS OF WHOLE BLOOD NEEDED IN ONE MONTH · FEBRUARY 1969 (FROM FEWER THAN 100 A MONTH IN 1965)", c="SOURCE: NEEL · P. 114 (REQUIREMENTS)")], dict(kind="drive")),

 # ---------------- II. THE FIRST PLAN ----------------
 ("The first supply plan had a flaw.",
  [G("chapter", case="1965 – 1966", n="II", t="A PLAN THAT WOULD NOT WORK")], dict(gap=1.0, kind="calm")),
 ("Until July nineteen sixty-six, the main source of blood was the Four Hundred Sixth Medical Laboratory in Japan. Mobile bleeding teams were sent to donors in Japan, Korea, Okinawa and Taiwan. The history says a very valuable source was the naval base at Yokosuka, when the Pacific fleet came in.",
  [C("k17_ship", 0.5), C("k17_ship", 12.0), C("k17_map", 0.5)], dict(kind="normal")),
 ("Blood collections in the Pacific Command rose from two hundred one units in January nineteen sixty-five to seven thousand four hundred twenty-six a year later, and twelve thousand nine hundred eighty-four in June nineteen sixty-six.",
  [C("k17_hosp", 22.0), C("k17_port", 28.0)], dict(kind="normal")),
 ("But the plan was to fly it from Japan to four coastal cities in Vietnam, and by nineteen sixty-five the planners saw that this would not work. Aircraft could not be scheduled economically to each city regularly enough. Communications were poor, and shipments of blood often arrived without the knowledge of the people who handled them.",
  [C("k17_air", 24.0), C("k17_port", 40.0), C("k17_air", 34.0)], dict(kind="tense")),
 ("Blood, the planners learned, could not be handled as a routine supply item, even in a dedicated medical supply system.",
  [G("doc", header="U.S. ARMY CENTER OF MILITARY HISTORY · 1973", title="A LESSON OF 1965", tsize=70, body="Planners had also become sharply aware that blood could not be handled as a routine supply item even in a dedicated medical supply system.", source=SRC)], dict(kind="slow")),
 ("So they designed a different system: a central depot in Saigon where all the blood from Japan would be received and sent on, and a chain of small forward storage depots, called subdepots, along the coast, next to hospitals and medical units.",
  [I("p120", kb="in"), C("k17_map", 10.0)], dict(kind="normal")),

 # ---------------- III. ACROSS THE PACIFIC ----------------
 ("Then came June nineteen sixty-six.",
  [G("chapter", case="JUNE 1966", n="III", t="ACROSS THE PACIFIC")], dict(gap=1.0, kind="calm")),
 ("The blood donor resources in the Pacific had been exceeded. The blood program officer estimated that a thousand units of low titer group O blood would be needed every week. A request went to the Military Blood Program Agency, which the Army Surgeon General had set up in nineteen sixty-two to support emergency needs for whole blood in war.",
  [C("k17_air", 44.0), C("k17_staff", 0.5), C("k17_staff", 14.0)], dict(kind="normal")),
 ("Blood was collected at forty-two donor centers designated by the Army, Navy and Air Force, and flown to a joint laboratory at McGuire Air Force Base in New Jersey. All group O blood was tested for titer, the level of anti-A and anti-B antibodies in group O blood. Then it was flown by way of Elmendorf Air Force Base in Alaska to Yokota Air Base in Japan, re-iced at each stop if necessary.",
  [C("k17_c141", 0.5), C("k17_c141", 11.0), C("k17_air", 54.0)], dict(kind="drive")),
 ("The first shipment from the United States, two thousand thirty-six units, arrived in Japan in July nineteen sixty-six. For the next year, two shipments a week arrived, fifteen hundred to twenty-five hundred units each.",
  [C("k17_c141", 22.0), C("k17_staff", 28.0)], dict(kind="normal")),
 ("In nineteen sixty-seven, Colonel Joseph Metzger, who commanded the Four Hundred Sixth Medical Laboratory in Japan, recommended daily shipments, five thousand units a week. Daily shipments began in mid-August nineteen sixty-seven.",
  [G("stat", a="5,000", b="UNITS A WEEK · DAILY SHIPMENTS FROM THE U.S. BEGAN IN MID-AUGUST 1967", c=SRC)], dict(kind="drive")),

 # ---------------- IV. THE LAST MILES ----------------
 ("And then the blood still had to cross a war zone.",
  [G("chapter", case="1967 – 1969", n="IV", t="THE LAST MILES")], dict(gap=1.0, kind="calm")),
 ("From Japan, the blood went to the central blood bank in Saigon, and, after June nineteen sixty-nine, to Cam Ranh Bay. The history says that by then it was about seven days old. The history says that from nineteen sixty-nine, whole blood was flown to Japan by C-one-forty-one Starlifter.",
  [C("k17_c141", 33.0), C("k17_port", 52.0), I("p120", kb="out")], dict(kind="normal")),
 ("Most of it went forward by C-one-thirty cargo aircraft to six subdepots: Long Binh, Nha Trang, Qui Nhon, Pleiku, Chu Lai and Da Nang.",
  [C("k17_c130", 0.5), C("k17_c130", 12.0), C("k17_staff", 40.0)], dict(kind="drive")),
 ("From the subdepots, blood and fresh frozen plasma went by fixed-wing aircraft, helicopter or ambulance to the field, evacuation and surgical hospitals. And the history says low titer group O positive blood was shipped from the subdepots to division clearing stations by helicopter.",
  [C("k17_huey", 0.5), C("k17_huey", 13.0), C("k17_hosp", 5.0)], dict(kind="drive")),
 ("The system had a weak point. After the Tet Offensive of nineteen sixty-eight, military officials feared that another offensive could interrupt the supply from the Saigon blood bank, or that the airfield at Tan Son Nhut might be seized.",
  [C("k17_port", 62.0), C("k17_c130", 24.0)], dict(kind="tense")),
 ("So the Army built a new central blood bank at Cam Ranh Bay, finished in June nineteen sixty-nine. The history says the new site was in a more secure area, and that air transportation from Japan was readily available.",
  [I("p121", kb="in"), C("k17_c130", 36.0)], dict(kind="normal")),
 ("One early decision kept things simple. In early nineteen sixty-five it was decided that only universal donor, low titer group O blood would be shipped to Vietnam. The great advantage, the history says, is that it is impossible to give a patient the wrong group of blood. Later, as demand grew, other groups were shipped as well.",
  [G("doc", header="U.S. ARMY CENTER OF MILITARY HISTORY · 1973", title="UNIVERSAL DONOR BLOOD (EARLY 1965)", tsize=62, body="The great advantage of universal donor blood is that it is impossible to give a patient the wrong group of blood.", source=SRC)], dict(kind="normal")),
 ("Clearing companies and forward surgical hospitals kept using only group O blood, because they could not cross match.",
  [C("k17_hosp", 30.0), C("k17_huey", 26.0)], dict(kind="normal")),

 # ---------------- V. THE BOX ----------------
 ("But one problem was not about planes. It was about a box.",
  [G("chapter", case="LATE 1965", n="V", t="THE BOX")], dict(gap=1.0, kind="calm")),
 ("The styrofoam blood box was introduced in late nineteen sixty-five. The suggestion came from Major William S. Collins the Second, director of the blood bank at the Four Hundred Sixth Medical Laboratory. Replace the cardboard divider in the standard disposable blood box with a styrofoam insert he had devised.",
  [C("k17_staff", 52.0), I("p125", kb="in")], dict(kind="normal")),
 ("The new insert, the history says, let blood be shipped at the required temperature regardless of outside temperature. The container was easier to handle and less susceptible to damage or destruction.",
  [C("k17_port", 70.0), C("k17_c130", 48.0)], dict(kind="normal")),
 ("The old box, the Hollinger box, took up eight cubic feet and weighed a hundred fifteen pounds with twenty-four units of blood and wet ice. The Collins box took up three cubic feet and weighed forty pounds with eighteen units and wet ice.",
  [G("stat", a="115 → 40", b="POUNDS · LOADED BOX: HOLLINGER (24 UNITS) VS. COLLINS (18 UNITS)", c=SRC)], dict(kind="drive")),
 ("It cost one dollar and forty cents, the history says, ninety-eight dollars and sixty cents less than the hundred-dollar Hollinger box. It was expendable and did not have to be returned through the system to Japan. And it kept an adequate ice level for forty-eight hours, twice as long as the Hollinger box.",
  [G("stat", a="$1.40", b="THE COLLINS BOX · THE HOLLINGER BOX COST $100", c=SRC)], dict(kind="drive")),
 ("The Army's history called the styrofoam blood box, without question, one of the most important technical advancements to come out of the blood distribution program.",
  [I("p125", kb="out"), C("k17_c130", 58.0)], dict(kind="normal")),
 ("Major Collins received nine hundred thirty-five dollars for his suggestion, and the history says his innovation produced a first-year saving of fifty-six thousand dollars.",
  [G("stat", a="$935", b="PAID TO MAJOR WILLIAM S. COLLINS II FOR HIS SUGGESTION · FIRST-YEAR SAVING OF $56,000 (CMH)", c=SRC)], dict(kind="punch")),
 ("The history says the discarded boxes were grabbed by American servicemen and Vietnamese civilians, who used them as private iceboxes in hot and dusty Vietnam. It says the war would be remembered by many Vietnamese and Americans as the war of the white styrofoam blood box.",
  [C("k17_port", 80.0), C("k17_hosp", 40.0)], dict(kind="calm")),

 # ---------------- VI. FORWARD ----------------
 ("The history ties the box to something else: blood closer to the fighting.",
  [G("chapter", case="1965 – 1970", n="VI", t="FORWARD")], dict(gap=1.0, kind="calm")),
 ("The history says blood packed in styrofoam containers could be stored in the field for forty-eight to seventy-two hours, and placed in the forward area in anticipation of casualties. Whole blood was sometimes used even before an air ambulance arrived.",
  [I("p49", kb="in"), C("k17_huey", 38.0), C("k17_huey", 50.0)], dict(kind="drive")),
 ("That was a marked increase in the use of whole blood, the history says, since virtually none was used at the division level in World War Two.",
  [G("doc", header="U.S. ARMY CENTER OF MILITARY HISTORY · 1973", title="CARE OF THE WOUNDED", tsize=62, body="This was a marked increase in the utilization of whole blood, since virtually none was used at the division level in World War II.", source=SRC)], dict(kind="normal")),
 ("The history lists the reasons for the excellence of care of the wounded: rapid evacuation, ready availability of whole blood, well-established forward hospitals, advanced surgical techniques, and improved medical management. Blood was one link in the chain.",
  [C("k17_huey", 62.0), C("k17_hosp", 50.0), C("k17_staff", 62.0)], dict(kind="normal")),
 ("Sometimes the blood moved forward was not all needed. In the Cambodian incursion in nineteen seventy, the bulk of the whole blood supply in Vietnam was moved forward for a task force, in anticipation of many casualties.",
  [I("p121", kb="out"), C("k17_c130", 66.0)], dict(kind="normal")),
 ("The estimate of five hundred to eight hundred casualties in the first three days failed to materialize. The usable portion of the blood was returned to the Ninth Medical Laboratory for redistribution.",
  [C("k17_huey", 70.0), C("k17_port", 92.0)], dict(kind="calm")),

 # ---------------- VII. THE PRICE ----------------
 ("And that points to the price.",
  [G("chapter", case="VIETNAM", n="VII", t="THE PRICE OF WASTE")], dict(gap=1.0, kind="calm")),
 ("The amount of blood that expired unused after twenty-one days was frequently significant. The history says that during lulls in the fighting, it occasionally reached fifty percent of the blood in Vietnam in a month. The average was about twenty-nine percent, with extremes of nine and fifty percent.",
  [G("stat", a="29%", b="AVERAGE SHARE OF WHOLE BLOOD THAT EXPIRED UNUSED (RANGE 9% TO 50%)", c=SRC)], dict(kind="drive")),
 ("Filling requisitions instantly for every subdepot in Vietnam was impossible. And the history says use of blood was best during the periods of greatest military activity.",
  [C("k17_staff", 70.0), C("k17_c141", 44.0), C("k17_hosp", 60.0)], dict(kind="normal")),
 ("Then the history states the principle plainly. Some waste of blood was the price that had to be paid to assure that not one fighting man would die for the want of blood.",
  [G("doc", header="U.S. ARMY CENTER OF MILITARY HISTORY · 1973", title="THE PRICE", tsize=78, body="Some waste of blood was the price that had to be paid to assure that not one fighting man would die for the want of blood.", source=SRC)], dict(kind="slow")),
 ("Most blood twenty-one to thirty-one days old was shipped to South Vietnamese Army hospitals for local use, and to other Free World forces if they wanted it. Adenine, an additive that extends shelf life to forty days, was tried on a limited basis in Vietnam in nineteen sixty-nine.",
  [C("k17_port", 100.0), C("k17_ship", 24.0)], dict(kind="normal")),

 # ---------------- VIII. THE DONORS ----------------
 ("And where did all this blood come from?",
  [G("chapter", case="1966 – 1970", n="VIII", t="THE DONORS")], dict(gap=1.0, kind="calm")),
 ("The Four Hundred Sixth Medical Laboratory's own table lists the units collected each year for Vietnam: about a hundred thirty thousand in nineteen sixty-six, two hundred twenty-two thousand in nineteen sixty-seven, nearly four hundred thousand in nineteen sixty-eight.",
  [I("p119", kb="in"), C("k17_staff", 80.0)], dict(kind="normal")),
 ("The table's total for nineteen sixty-six through nineteen seventy, not counting December nineteen seventy, is about one million two hundred twelve thousand units collected, and about one million eighty-eight thousand shipped to Vietnam.",
  [G("stat", a="1.2 M", b="UNITS OF BLOOD COLLECTED, 1966–1970 · 1.09 M SHIPPED TO VIETNAM (406TH MEDICAL LABORATORY TABLE)", c=SRC)], dict(kind="drive")),
 ("The history says that for the first time in American military history, every unit of whole blood used to support the war was donated free of charge by military personnel, their dependents, and civilians employed at military installations.",
  [I("p126", kb="in"), C("k17_hosp", 70.0)], dict(kind="normal")),
 ("The history adds that no high-pressure advertising programs were permitted, yet nearly a million and a half volunteers gave blood, a figure it does not reconcile with its own table. Not once was it necessary to contract for blood from the American Red Cross.",
  [C("k17_port", 110.0), C("k17_staff", 90.0)], dict(kind="normal")),
 ("And most of the credit for donor recruitment, the history says, must go to the young officers and the sergeants. They instilled such confidence in their men that the fear of giving blood, and the social pressures against the war, were overcome.",
  [C("k17_hosp", 80.0), C("k17_staff", 100.0), C("k17_huey", 80.0)], dict(kind="calm")),

 # ---------------- IX. THE COUNT ----------------
 ("In the end, someone counted.",
  [G("chapter", case="1967 – 1969", n="IX", t="THE COUNT")], dict(gap=1.0, kind="calm")),
 ("Between March nineteen sixty-seven and June nineteen sixty-nine, the Army recorded about three hundred sixty-five thousand transfusions in Vietnam. The Army reported thirty-eight hemolytic transfusion reactions, about one in every ninety-six hundred transfusions. It also reported nine hundred seventy-nine nonhemolytic reactions. The history says those nonhemolytic reactions never threatened life, but were considered detrimental to the well-being of the severely wounded patient. The history does not say how serious the hemolytic reactions were.",
  [G("stat", a="364,900", b="TRANSFUSIONS RECORDED MARCH 1967 – JUNE 1969 · 38 HEMOLYTIC REACTIONS", c=SRC)], dict(kind="drive")),
 ("The history says that distributing blood and plasma in South Vietnam grew into the largest blood distribution system ever undertaken by a single organization.",
  [C("k17_c141", 52.0), C("k17_port", 120.0), C("k17_c130", 70.0)], dict(kind="normal")),
 ("Blood alone did not decide who lived. The history lists it as one of several factors. But the system shipped more than a million units to Vietnam, and some of that blood traveled in a box that cost one dollar and forty cents.",
  [C("k17_huey", 90.0), C("k17_ship", 36.0), I("p125", kb="in")], dict(kind="slow")),
 ("This is KEPT ALIVE. Next time: the Army's yellow fever volunteers.",
  [G("end", title="KEPT ALIVE", sub="NEXT: THE YELLOW FEVER VOLUNTEERS")], dict(kind="calm", gap=1.0)),
 ("For education only. This is not medical advice. If you have a health concern, talk to a doctor.",
  [G("end", title="KEPT ALIVE", sub="FOR EDUCATION ONLY · NOT MEDICAL ADVICE")], dict(kind="calm")),
]

_TAG = {
 "open":  ("ARCHIVAL FILM · U.S. ARMY · VIETNAM ERA", "ILLUSTRATIVE · NOT THIS EVENT"),
 "air":   ("ARCHIVAL FILM · U.S. AIR FORCE AIRLIFT", "ILLUSTRATIVE · NOT THESE SHIPMENTS"),
 "c141":  ("ARCHIVAL FILM · U.S. AIR FORCE C-141 · VIETNAM ERA", "ILLUSTRATIVE · NOT BLOOD SHIPMENTS"),
 "c130":  ("ARCHIVAL FILM · U.S. ARMY / AIR FORCE · VIETNAM ERA", "ILLUSTRATIVE · NOT THIS EVENT"),
 "port":  ("ARCHIVAL FILM · U.S. ARMY LOGISTICS IN VIETNAM", "ILLUSTRATIVE · NOT THIS EVENT"),
 "hosp":  ("ARCHIVAL FILM · U.S. ARMY MEDICAL SERVICE", "ILLUSTRATIVE · NOT THIS EVENT"),
 "ship":  ("ARCHIVAL FILM · PACIFIC SHIPPING, 1960s", "ILLUSTRATIVE · NOT THIS EVENT"),
 "map":   ("ARCHIVAL FILM · U.S. MILITARY, 1960s", "ILLUSTRATIVE · NOT THIS EVENT"),
 "staff": ("ARCHIVAL FILM · DOD STAFF FILM REPORT, 1966", "VIETNAM BUILDUP · ILLUSTRATIVE"),
 "huey":  ("ARCHIVAL FILM · U.S. ARMY HELICOPTERS · VIETNAM", "ILLUSTRATIVE · NOT THIS EVENT"),
}
for _i, (_t, _s, _o) in enumerate(LINES):
    for _sh in _s:
        if _sh[0].startswith("k17_"):
            _tg = _TAG[_sh[0][4:]]
            if any(x[0].startswith("img:") for x in _s): _tg = ("PAGE FROM THE ARMY'S OWN HISTORY, 1973 · ARCHIVAL FILM", "FILM ILLUSTRATIVE · NOT THIS EVENT")
            LINES[_i] = (_t, _s, dict(_o, tag=_tg)); break

META = dict(
    case=CASE, label="KEPT ALIVE · THE SAVE", title="Blood",
    hint="Metzger, McGuire, Elmendorf, Yokota, Cam Ranh Bay, Nha Trang, Qui Nhon, Pleiku, Chu Lai, Da Nang, Long Binh, Hollinger, Collins, styrofoam, Starlifter, titer, Yokosuka",
    imgs={"p115": "img/neel_p115_chart12.jpg", "p119": "img/neel_p119_table9.jpg", "p120": "img/neel_p120_map5.jpg", "p121": "img/neel_p121_cambodia_tet.jpg",
          "p125": "img/neel_p125_collins.jpg", "p126": "img/neel_p126_donors.jpg", "p49": "img/neel_p49_forward.jpg"},
    mute_nat=sorted({sh[0] for _l in LINES for sh in _l[1] if not sh[0].startswith(("g:", "img:"))}),
    training=[],
    credit=("Archival film (public domain, U.S. government): see description. None of this film shows the events described; it is illustrative and marked on screen. Pages: S. Neel, Medical Support of the U.S. Army in Vietnam, 1965-1970 (U.S. Army Center of Military History, 1973, public domain)."
            r"\NAppearance of U.S. government visual information does not imply endorsement. KEPT ALIVE is an independent channel, not affiliated with any government agency."
            r"\NFor education only. This is not medical advice."),
)

# ---- pauses: relay QA needs narration >= 12 dB over the pauses -> music-only gaps of 1.9 s (as 014/015/016)
for _i, (_t, _s, _o) in enumerate(LINES):
    if _i < len(LINES) - 1 and _o.get("gap", 0.45) < 1.9:
        _o["gap_old"] = _o.get("gap", 0.45); _o["gap"] = 1.9

# ---- subtitle display: number words -> digits (longest phrases first)
DISPLAY = [
 ("one hundred twenty-three", "123"), ("two hundred one", "201"), ("seven thousand four hundred twenty-six", "7,426"), ("twelve thousand nine hundred eighty-four", "12,984"),
 ("thirty-eight thousand", "38,000"), ("more than thirty thousand", "more than 30,000"), ("eight thousand", "8,000"), ("two thousand thirty-six", "2,036"),
 ("fifteen hundred to twenty-five hundred", "1,500 to 2,500"), ("five thousand units", "5,000 units"), ("forty-two donor centers", "42 donor centers"),
 ("twenty-one days", "21 days"), ("twenty-one to thirty-one", "21 to 31"), ("four to seven days", "4 to 7 days"), ("about seven days", "about 7 days"),
 ("nineteen sixty-five", "1965"), ("nineteen sixty-six", "1966"), ("nineteen sixty-seven", "1967"), ("nineteen sixty-eight", "1968"), ("nineteen sixty-nine", "1969"),
 ("nineteen seventy", "1970"), ("nineteen sixty-two", "1962"), ("late nineteen", "late 19"),
 ("one dollar and forty cents", "$1.40"), ("ninety-eight dollars and sixty cents", "$98.60"), ("hundred-dollar", "$100"), ("nine hundred thirty-five dollars", "$935"),
 ("fifty-six thousand dollars", "$56,000"), ("eight cubic feet", "8 cubic feet"), ("three cubic feet", "3 cubic feet"), ("a hundred fifteen pounds", "115 pounds"),
 ("forty pounds", "40 pounds"), ("twenty-four units", "24 units"), ("eighteen units", "18 units"), ("forty-eight hours", "48 hours"), ("forty-eight to seventy-two hours", "48 to 72 hours"),
 ("five hundred to eight hundred", "500 to 800"), ("twenty-nine percent", "29 percent"), ("fifty percent", "50 percent"), ("nine and fifty percent", "9 and 50 percent"),
 ("C-one-forty-one", "C-141"), ("C-one-thirty", "C-130"), ("Four Hundred Sixth", "406th"), ("Eighth Field", "8th Field"), ("Ninth Medical", "9th Medical"),
 ("three hundred sixty-five thousand", "365,000"), ("ninety-six hundred", "9,600"), ("nine hundred seventy-nine", "979"), ("one million two hundred twelve thousand", "1,212,000"),
 ("one million eighty-eight thousand", "1,088,000"), ("a hundred thirty thousand", "130,000"), ("two hundred twenty-two thousand", "222,000"), ("four hundred thousand", "400,000"),
 ("thirty-eight hemolytic", "38 hemolytic"), ("forty days", "40 days"), ("twenty-nine", "29"),
]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))

# ---- moving background under cards (frozen-picture gate): dark blurred moving footage, lighten-blended (k17_bg = continuous composite, built in the FINISH run)
_BGS = [("k17_bg", x) for x in (1.0, 40.0, 8.0, 62.0, 15.0, 78.0, 4.0, 45.0, 22.0, 66.0, 11.0, 80.0)]
_n = 0
for _i, (_t, _s, _o) in enumerate(LINES):
    _new = []
    for _sh in _s:
        if _sh[0].startswith("g:"):
            _c, _a = _BGS[_n % len(_BGS)]; _n += 1
            _sh = (_sh[0], _sh[1], dict(_sh[2], bg=(_c, _a)))
        _new.append(_sh)
    LINES[_i] = (_t, _new, _o)
