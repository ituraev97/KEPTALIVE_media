# KEPT ALIVE · WAR MEDICINE · EP 21 — THE SAVE: The blood airlift the Army rejected in 1943 and flew in 1944 (whole blood to Europe)
# Each entry: (vo_text, shots, opts). shot: C(clip, start) | G(graphic, **opts). opts: gap, tag, kind (calm|punch|tense|slow|drive|question)
# SOURCE: Kendrick, "Blood Program in World War II" (Medical Department, United States Army, Office of The Surgeon General, 1964), archive.org item DTIC_ADA286756 (leaf = printed page + 25 around pp. 459-496 and 559-560; +32 around pp. 129-140; Foreword = leaves 7-8). See sources.md (claim -> page). Written 2026-12-12. Fact-check applied (see factcheck.md).
# FOOTAGE: placeholders k21_* (composites built later from archive.org public-domain NARA/Navy/Coast Guard/Army Air Forces films, see footage_plan.md). Every clip is ILLUSTRATIVE and labelled; no film of the described flights or meetings is claimed. No wounded faces, no surgery, no blood on screen.
# ---- CLIP PLAN (clip id -> intended visual; full source windows in footage_plan.md) ----
# k21_blood : NPC-5152 Southern France Aug 1944: crates stencilled BLOOD from a C-47, handed to boats (6703d Blood Transfusion Unit marks)   -> 'SOUTHERN FRANCE, AUG 1944 FILM · NOT THE ATLANTIC AIRLIFT'
# k21_fleet : NPC-4363 Normandy invasion fleet seen over a gun mount; jeeps and villages, June 1944                                              -> 'NORMANDY, JUNE 1944 · ILLUSTRATIVE'
# k21_ships : NPC-2017 ships, hospital ships with red crosses, LSTs at anchor (windows after 120 s only)                                         -> 'NORMANDY ANCHORAGE, JUNE 1944 · ILLUSTRATIVE'
# k21_lst   : NPC-4287 loading an LST in England, troops and vehicles (no wounded windows); NPC-4358 LCI troops and ships                       -> 'LST AND LCI LOADING, JUNE 1944 · NOT BLOOD'
# k21_hosp  : ADC-1577e 128th Evacuation Hospital setting up tents, France June 1944; NPC-4338 beach and tents (no patients)                     -> '128TH EVACUATION HOSPITAL, FRANCE, JUNE 1944 · SETTING UP'
# k21_donor : gov.archives.arc.38939 United News 1943: Red Cross donor room (donors reclining, nurse)                                           -> 'UNITED NEWS, 1943 · BLOOD DONORS (RED CROSS)'
# k21_air   : gov.archives.arc.2894 Army Air Forces film 1945: transport/bomber aircraft in flight (illustrative only)                           -> 'ARMY AIR FORCES FILM, 1945 · NOT BLOOD FLIGHTS'
# k21_pages : page scans of Kendrick's history (pp. 465, 484-488, 493-494, 560) with yellow highlight, slow push-in                              -> 'U.S. ARMY MEDICAL DEPARTMENT HISTORY, 1964 (PAGE SCAN)'
C = lambda i, s, **k: (str(i), s, k)
G = lambda name, **k: ("g:" + name, 0, k)
CASE = "WAR MEDICINE · EP 21"
S = "<span style=\"color:#D63A2F\">{}</span>"
SRC_BP = "SOURCE: KENDRICK, BLOOD PROGRAM IN WORLD WAR II (U.S. ARMY, 1964)"

LINES = [
 # ---------------- COLD OPEN ----------------
 ("August twenty-first, nineteen forty-four. Two hundred fifty-eight bottles of blood are flown out of the United States, bound for the armies fighting in France. Six days later, on August twenty-seventh, the bottles reach France.",
  [C("k21_blood", 0.2)], dict(kind="punch", tag=("SOUTHERN FRANCE, AUGUST 1944 FILM (U.S. NAVY) · ARCHIVAL", "ILLUSTRATIVE · NOT THE ATLANTIC AIRLIFT OR THE FIRST SHIPMENT"))),
 ("It is the first shipment of an airlift that will carry two hundred one thousand, one hundred five pints of blood across the Atlantic in under nine months. And the Army's own history says that the plan behind it, essentially the same plan, had been rejected out of hand, in the history's words, only ten months before.",
  [C("k21_air", 0.2)], dict(kind="tense")),
 ("Rejected at once, by the Army's Surgeon General. This is the story of that no, of what Normandy showed, and of how fast the answer changed once blood in France began to run short.",
  [G("title", kicker=CASE, title="THE SAVE", sub="THE BLOOD AIRLIFT THE ARMY " + S.format("REJECTED"), size=190)], dict(kind="drive", gap=2.0)),

 # ---------------- I. THE PLAN ----------------
 ("First, the plan.",
  [G("chapter", case="OCTOBER 1943", n="I", t="THE PLAN")], dict(gap=1.0, kind="calm")),
 ("Through the first years of the war, America's blood effort was a plasma effort. Of the more than thirteen million pints of blood the Red Cross collected in World War Two, about ten point three million were made into dried plasma.",
  [C("k21_donor", 0.2)], dict(kind="normal")),
 ("But by the middle of nineteen forty-three, Army and civilian researchers had developed four things. A set of grouping sera. A disposable transfusion set. A preservative solution. And a refrigerator that could keep blood for up to twenty-one days. With these, they could propose shipping equipment overseas and training theater personnel to collect and store whole blood.",
  [C("k21_pages", 0.2)], dict(kind="normal")),
 ("On October fifth, nineteen forty-three, a medical officer in the Surgeon General's office, Douglas Kendrick, then a lieutenant colonel, wrote a memorandum. Later, as a general, he would write the Army's official history of the blood program, so this is his own account. His memo said whole blood was essential overseas.",
  [C("k21_fleet", 13.2)], dict(kind="normal")),
 ("Plasma, he wrote, could raise the blood pressure after a hemorrhage. But it could not prepare a casualty for major surgery. In forward hospitals, surgeons were seeing casualties whose red cell counts had fallen as low as one and a half million to two million per cubic millimeter.",
  [C("k21_hosp", 0.2)], dict(kind="tense")),
 ("Colonel Edward Churchill, the surgical consultant in the Mediterranean, estimated eighteen pints of blood would be needed for every hundred wounded. Kendrick asked that stored blood, group O only, be supplied as far forward as field hospitals. He admitted blood's disadvantages: it was perishable, it needed tests and refrigeration, and units forward of the evacuation hospitals had neither.",
  [G("stat", a="18 PINTS", b="BLOOD ESTIMATED NEEDED PER 100 WOUNDED · COL. EDWARD CHURCHILL, MEDITERRANEAN SURGICAL CONSULTANT, AS CITED IN 1943", c=SRC_BP)], dict(kind="drive")),

 # ---------------- II. THE NO ----------------
 ("Then came the answer.",
  [G("chapter", case="NOVEMBER – DECEMBER 1943", n="II", t="THE NO")], dict(gap=1.0, kind="calm")),
 ("On November seventeenth, a National Research Council subcommittee on blood substitutes passed a resolution. It recommended that the Surgeon General consider flying whole blood to certain theaters. Four days earlier, on November thirteenth, a summary of General Rankin's memorandum on the plan had been carried by hand to the Surgeon General himself, Major General Norman Kirk.",
  [C("k21_pages", 24.2)], dict(kind="normal")),
 ("The history says Kirk rejected it at once. He gave three reasons. His own observations overseas had convinced him that plasma was adequate to resuscitate wounded men. It was impractical, he said, to move locally collected blood farther forward than the general hospitals. And shipping space was too scarce for disposable transfusion equipment.",
  [G("doc", header="U.S. ARMY MEDICAL DEPARTMENT HISTORY · 1964 · EVENT OF 13 NOV 1943", title="THE SURGEON GENERAL REJECTED THE PROPOSAL AT ONCE", tsize=58, body="1. Plasma was adequate for the resuscitation of wounded men. 2. It was impractical to make locally collected blood available farther forward than general hospitals. 3. Shipping space was too scarce to warrant sending disposable transfusion equipment overseas.", source=SRC_BP)], dict(kind="normal")),
  ("A second conference on December sixteenth went no better. The history says Kirk was equally adamant. It adds that the plan rejected out of hand was essentially the same plan by which blood was sent overseas, in its words, only ten months later.",
  [C("k21_fleet", 33.6)], dict(kind="slow")),
 ("The history offers probable reasons. Kirk shared a still-general opinion that plasma was a satisfactory resuscitation fluid. And, it says, he had undoubtedly been directed by higher authority to limit the tonnage of medical supplies sent overseas.",
  [C("k21_lst", 44.9)], dict(kind="normal")),
 ("It was not only his no. In Europe, the theater's chief surgeon, Major General Paul Hawley, had already been told that no whole blood could be expected from the United States. A radiogram from the Adjutant General said so on April eighth, nineteen forty-three. Hawley later wrote to the history's editor that the Surgeon General had told him flatly he would not approve flying blood overseas.",
  [C("k21_ships", 8.4)], dict(kind="tense")),
 ("So the theater planned to bleed its own troops. A European Theater Blood Bank was set up in England at the One Hundred Fifty-second Station Hospital.",
  [C("k21_hosp", 16.8)], dict(kind="normal")),
 ("Kendrick tried once more. On April seventeenth, nineteen forty-four, with the invasion of France obviously near, he sent another memorandum. A Surgery Division report of July first said that all the equipment had been available by D-day, yet as of June thirtieth no plan had been approved.",
  [C("k21_pages", 48.2)], dict(kind="normal")),
 ("And the history notes a twist. Kendrick's own orders, requested in May, were for the Southwest Pacific, with a readiness date of June fifth, the day before D-day. In retrospect, it says, Europe might have been wiser.",
  [G("stat", a="JUNE 5, 1944", b="REQUESTED READINESS DATE OF KENDRICK'S PACIFIC MISSION · THE DAY BEFORE D-DAY IN EUROPE", c=SRC_BP)], dict(kind="calm")),

 # ---------------- III. D-DAY ----------------
 ("Then, June sixth.",
  [G("chapter", case="JUNE – JULY 1944", n="III", t="NORMANDY")], dict(gap=1.0, kind="calm")),
 ("Blood went to the Continent on D-day and in the first days through the European Theater Blood Bank. Until June twenty-fourth, the bank supplied the First Army with two hundred fifty pints a day. On that date, another two hundred fifty pints a day were requested, and the request used the word imperatively.",
  [C("k21_fleet", 50.4)], dict(kind="normal")),
 ("Colonel Cutler, the theater's senior surgical consultant, wrote in his diary that the tremendous demand completely justified the blood bank. Almost all landing ships and hospital carriers gave up their blood on the far shore, or used it on casualties on the trip back.",
  [C("k21_ships", 36.2)], dict(kind="normal")),
 ("Not everyone agreed how much blood was needed. On July second, Cutler wrote that invasion troops had suffered twenty-four thousand, nine hundred thirty-nine casualties through June twenty-fifth. Less than a thousand a day, he said. By his arithmetic, if blood was used carefully, four hundred pints a day should be enough for the First Army.",
  [G("stat", a="24,939", b="CASUALTIES AMONG INVASION TROOPS THROUGH JUNE 25, 1944 · CUTLER: 'LESS THAN 1,000 A DAY' · HIS ESTIMATE FOR FIRST ARMY: 400 PINTS A DAY, IF BLOOD WAS USED CAREFULLY", c=SRC_BP)], dict(kind="drive")),

 # ---------------- IV. THE SHORTAGE ----------------
 ("It was not enough.",
  [G("chapter", case="JULY 1944", n="IV", t="THE SHORTAGE")], dict(gap=1.0, kind="calm")),
 ("On July twelfth, the blood bank was supplying five hundred pints a day to the Continent, using its panel of donors to full capacity. The most optimistic estimate of that panel's limit was seven hundred pints a day. A colonel on the theater staff recommended that plans be laid to obtain whole blood from the United States.",
  [C("k21_hosp", 42.1)], dict(kind="normal")),
 ("After the breakthrough at Saint-Lo on July twenty-fourth, daily allocations of the blood on hand were made to First Army units. On July twenty-eighth, the theater's surgical consultant, Colonel Zollinger, wrote that needs were nearer one pint of blood for every pint of plasma. The theater manual had said one to two.",
  [C("k21_fleet", 90.5)], dict(kind="tense")),
 ("On July thirty-first, the day before the Third Army went into action, demand was about one thousand pints a day. The panel in the United Kingdom could give about four hundred. A supplemental panel from the Air Forces added about two hundred fifty. The daily deficit was more than three hundred pints. And Colonel Kimbrough expected it to grow.",
  [G("stat", a="ABOUT 1,000 PINTS A DAY", b="DEMAND, JULY 31, 1944 · UK DONOR PANEL ABOUT 400 + AIR FORCES ABOUT 250 · DEFICIT: MORE THAN 300 A DAY", c=SRC_BP)], dict(kind="drive")),
 ("General Hawley did not wait. His radiogram of August second said that blood was necessary and was saving lives, and that all were convinced of it. He asked for a daily air shipment of one thousand pints. And he sent three officers home to arrange it, among them Colonel Cutler and the blood bank's chief, Major Hardin.",
  [C("k21_pages", 72.2)], dict(kind="normal")),
 ("Hawley had his own doubts at first. He feared the blood would be too old by the time it arrived. After a meeting with his consultants on July twenty-eighth, he was convinced the plan was feasible. His own words, as recorded: The Surgeon General is definitely opposed to it, but I am willing to put it up to him.",
  [C("k21_ships", 74.8)], dict(kind="slow")),

 # ---------------- V. THE REVERSAL ----------------
 ("And then, the reversal.",
  [G("chapter", case="AUGUST 1944", n="V", t="THE REVERSAL")], dict(gap=1.0, kind="calm")),
 ("On August eleventh, General Kirk answered. After consulting three of his generals, he wrote that within ten days his office could begin shipping five hundred pints a day. Two days later came the radiogram: two hundred sixty-eight pints a day for the first week, starting August twenty-first, rising to six hundred as blood became available. Without refrigeration in flight.",
  [C("k21_air", 20.4)], dict(kind="drive")),
 ("Why the change? The history says it followed Kirk's visit to the Mediterranean theater in the first week of July, and that he was influenced there, one may speculate, by what he saw. At the theater blood bank, he was told that from late February to July sixth, sixteen thousand, five hundred seventy-four units had been supplied to the Fifth Army. Over nine tons of fresh human blood.",
  [C("k21_blood", 15.1)], dict(kind="normal", tag=("SOUTHERN FRANCE, AUGUST 1944 FILM (U.S. NAVY) · ARCHIVAL", "ILLUSTRATIVE · SOUTHERN FRANCE, AUG 1944 · NOT ITALY OR ANZIO"))),
 ("At Anzio, two hundred pints had been brought in on the day of the landings, January twenty-second, nineteen forty-four, and used up by the twenty-seventh. After that, about a hundred pints a day arrived, mostly by landing ship. To the history, that was the very thing, locally collected blood moved forward, that his own second reason had called impractical.",
  [C("k21_blood", 39.7)], dict(kind="normal", tag=("SOUTHERN FRANCE, AUGUST 1944 FILM (U.S. NAVY) · ARCHIVAL", "ILLUSTRATIVE · SOUTHERN FRANCE, AUG 1944 · NOT ITALY OR ANZIO"))),
 ("At the close of a conference on August tenth, the Surgeon General is recorded as saying that if operating surgeons in Europe wanted whole blood, they should certainly have it. At another on August fifteenth, Colonel Cutler said he was concerned about flying blood without refrigeration, and he took exception to the new preservative. This was no time, he said, to experiment on the American soldier.",
  [C("k21_pages", 96.2)], dict(kind="tense")),
 ("The Army checked. Blood had been flown to Prestwick, Scotland, and to San Francisco without harm. In flight, its temperature changed no more than six degrees Fahrenheit. It would be drawn at Red Cross centers, group O only wherever possible, packed six bottles to a carton, and sent by air.",
  [C("k21_air", 43.3)], dict(kind="normal")),
 ("The bottles themselves were a problem. Bottles big enough to hold the preservative were not in production. The manufacturers built them in a crash operation, when they sensed the urgency.",
  [C("k21_lst", 65.9)], dict(kind="calm")),

 # ---------------- VI. THE FLIGHT ----------------
 ("The first flights.",
  [G("chapter", case="AUGUST 21, 1944", n="VI", t="THE FLIGHT")], dict(gap=1.0, kind="calm")),
 ("On August twenty-first, two hundred fifty-eight bottles were flown to Prestwick. A refrigerated truck carried them to Salisbury, the base of the European Theater Blood Bank. From there they were flown to France, where they arrived on August twenty-seventh.",
  [C("k21_air", 62.6)], dict(kind="drive")),
 ("Colonel Cutler flew in to Prestwick on August twenty-fifth, with three hundred fifty pints on the plane. The blood was still cool at the end of the flight. But the giving sets, the tubing and filters needed to transfuse it, were not on board. The next day a radiogram went back to New York saying the sets had not come.",
  [C("k21_air", 77.7)], dict(kind="normal")),
 ("The numbers climbed. In the first week, one thousand, six hundred twenty-seven pints, about two hundred seventy-one a day. By the week ending November eighteenth, six thousand, one hundred fifty bottles, more than a thousand a day. The peak was the week ending March third, nineteen forty-five: seven thousand, two hundred thirty pints.",
  [G("stat", a="7,230 PINTS", b="THE PEAK WEEK OF THE AIRLIFT · WEEK ENDING MARCH 3, 1945 · FIRST WEEK, AUG 1944: 1,627", c=SRC_BP)], dict(kind="drive")),
 ("On October fifteenth, the Air Transport Command began flying blood straight to Orly Field, Paris. From August twenty-first, nineteen forty-four, to May tenth, nineteen forty-five, the Army's count was two hundred one thousand, one hundred five pints. The Red Cross history counts two hundred five thousand, nine hundred seven. The Army history warns its own figures are not always complete, and sometimes in conflict.",
  [G("stat", a="201,105 PINTS", b="FLOWN ACROSS THE ATLANTIC TO EUROPE · AUG 21, 1944 – MAY 10, 1945 · ARMY WHOLE BLOOD PROCUREMENT SERVICE (RED CROSS HISTORY: 205,907)", c=SRC_BP)], dict(kind="drive")),

 # ---------------- VII. WHAT IT CHANGED ----------------
 ("So what did it change?",
  [G("chapter", case="1944 – 1945", n="VII", t="THE LESSON")], dict(gap=1.0, kind="calm")),
 ("The chief lesson in Europe, the history says, was not the value of whole blood for badly wounded men. It was that blood could now be used in liberal quantities. Surgeons were used to a trickle, kept for the worst cases. It was hard to persuade them that now they only had to ask. In the last months of the war, the ratio of units of blood to wounded men was close to one to one.",
  [C("k21_hosp", 61.1)], dict(kind="normal")),
 ("On January twenty-fourth, nineteen forty-five, General Hawley wrote to General Kirk that the whole blood setup, from supply to the patient, was one of the happiest situations in the theater. And that Kirk's office had played the dominant role in it.",
  [C("k21_ships", 97.8)], dict(kind="calm")),
 ("The history's foreword, written by the Army's Surgeon General in 1964, says that if any single medical program can be credited with saving countless lives in World War Two and Korea, it was the prompt and liberal use of whole blood. It also calls the implementation regrettably delayed, and warns against assigning full blame to any single action. It does not count what the delay cost.",
  [C("k21_pages", 120.2)], dict(kind="slow")),
 ("And after the war, the program was allowed to lapse. When Korea began less than five years later, the United States had a plan for whole blood, and no arrangements to carry it out.",
  [C("k21_fleet", 119.7)], dict(kind="slow")),
 ("This has been KEPT ALIVE: more stories from Army medical history.",
  [C("k21_blood", 86.9)], dict(kind="calm")),
 ("For education only. This is not medical advice. If you have a health concern, talk to a doctor.",
  [G("end", title="KEPT ALIVE", sub="FOR EDUCATION ONLY · NOT MEDICAL ADVICE")], dict(kind="calm")),
]

# ---- pauses: relay QA needs narration >= 12 dB over the pauses -> music-only gaps of 1.9 s (as 014-020)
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
 ("two hundred one thousand, one hundred five", "201,105"), ("two hundred fifty-eight bottles", "258 bottles"), ("Two hundred fifty-eight bottles", "258 bottles"),
 ("ten point three million", "10.3 million"), ("thirteen million", "13 million"),
 ("twenty-four thousand, nine hundred thirty-nine", "24,939"), ("sixteen thousand, five hundred seventy-four", "16,574"),
 ("one thousand, six hundred twenty-seven", "1,627"), ("three thousand and seventeen", "3,017"), ("six thousand, one hundred fifty", "6,150"),
 ("seven thousand, two hundred thirty", "7,230"), ("two hundred five thousand, nine hundred seven", "205,907"),
 ("two hundred fifty pints", "250 pints"), ("two hundred fifty", "250"), ("two hundred sixty-eight", "268"), ("three hundred fifty pints", "350 pints"),
 ("three hundred thirty-six", "336"), ("one hundred eighty bottles", "180 bottles"), ("two hundred seventy-one", "271"),
 ("four hundred pints", "400 pints"), ("five hundred pints", "500 pints"), ("seven hundred pints", "700 pints"), ("one thousand pints", "1,000 pints"),
 ("about four hundred", "about 400"), ("more than three hundred", "more than 300"), ("six hundred", "600"), ("eighty pints", "80 pints"),
 ("eighteen pints", "18 pints"), ("one and a half million to two million", "1.5 million to 2 million"), ("twenty-one days", "21 days"),
 ("two hundred pints", "200 pints"), ("a hundred pints", "100 pints"), ("six degrees", "6 degrees"), ("nine tons", "9 tons"),
 ("twenty-four thousand", "24,000"), ("One Hundred Fifty-second", "152nd"), ("three hundred fifty", "350"), ("one hundred twenty", "120"),
]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
# hard terms: Kendrick = "KEN-drik"; Churchill; Hawley = "HAW-lee"; Kirk; Cutler = "CUT-ler"; Prestwick = "PREST-wick"; Salisbury = "SAWLZ-bree"; Saint-Lo = "san LOH"; Orly = "or-LEE"; Anzio = "AHN-zee-oh"; Alsever's; Zollinger; Hardin

# ---- on-screen labels (per footage id). All footage is illustrative: no film of the specific events is claimed.
_TAG = {
 "blood": ("SOUTHERN FRANCE, AUGUST 1944 FILM (U.S. NAVY) · ARCHIVAL", "ILLUSTRATIVE · NOT THE ATLANTIC AIRLIFT"),
 "fleet": ("NORMANDY, JUNE 1944 (U.S. COAST GUARD / NAVY FILMS) · ARCHIVAL", "ILLUSTRATIVE · NOT BLOOD"),
 "ships": ("NORMANDY ANCHORAGE, JUNE 1944 · ARCHIVAL", "ILLUSTRATIVE · NOT BLOOD"),
 "lst": ("LST AND LCI LOADING, JUNE 1944 · ARCHIVAL", "ILLUSTRATIVE · NOT BLOOD"),
 "hosp": ("128TH EVACUATION HOSPITAL, FRANCE, JUNE 1944 · ARCHIVAL", "ILLUSTRATIVE · SETTING UP"),
 "donor": ("UNITED NEWS, 1943 · RED CROSS BLOOD DONORS · ARCHIVAL", "ILLUSTRATIVE · NOT THE AIRLIFT"),
 "air": ("U.S. ARMY AIR FORCES FILM, 1945 · ARCHIVAL", "ILLUSTRATIVE · NOT BLOOD FLIGHTS"),
 "pages": ("U.S. ARMY MEDICAL DEPARTMENT HISTORY, 1964 · PAGE SCAN", "DOCUMENT"),
}
for _i, (_t, _s, _o) in enumerate(LINES):
    for _sh in _s:
        if _sh[0].startswith("k21_"):
            LINES[_i] = (_t, _s, dict(_o, tag=_o.get('tag') or _TAG[_sh[0][4:]])); break

# ---- moving background under cards (frozen-picture gate)
_BGS = [("k21_fleet", 0.2), ("k21_ships", 0.2), ("k21_lst", 0.2), ("k21_ships", 4.3), ("k21_lst", 24.0), ("k21_hosp", 27.4), ("k21_ships", 31.8), ("k21_fleet", 69.4), ("k21_lst", 62.0), ("k21_ships", 53.5), ("k21_fleet", 111.1), ("k21_ships", 93.9), ("k21_lst", 77.7), ("k21_lst", 120.5), ("k21_fleet", 115.3), ("k21_hosp", 83.9)]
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
    hint="Kendrick, Kirk, Hawley, Cutler, Churchill, Hardin, Zollinger, Prestwick, Salisbury, Saint-Lo, Orly, Anzio, Alsever, Rankin, MacFee, plasma, group O, LST",
    imgs={},
    mute_nat=sorted({sh[0] for _l in LINES for sh in _l[1] if not sh[0].startswith(("g:", "img:"))}),
    training=[],
    credit=("Archival film and page scans (public domain, U.S. National Archives / U.S. Navy / U.S. Coast Guard / U.S. Army Air Forces via the Internet Archive): see description. Footage is illustrative and marked on screen; it does not show the specific events described. Source of facts: Kendrick, Blood Program in World War II (Medical Department, United States Army, Office of The Surgeon General, 1964)."
            r"\NAppearance of U.S. government visual information does not imply endorsement. KEPT ALIVE is an independent channel, not affiliated with any government agency."
            r"\NFor education only. This is not medical advice."),
)
