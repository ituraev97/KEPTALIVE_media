# KEPT ALIVE · THE SAVE 015 — Robots That Find the Wounded: how triage began, and what the DARPA Triage Challenge just tested
# Each entry: (vo_text, shots, opts). shot: C(clip, start) | G(graphic, **opts). opts: gap, tag, kind (calm|punch|tense|slow|drive|question)
# Sources: DARPA Triage Challenge pages and news (Nov 2026), KBTX (Nov 13 2026), PMC5649292, PMC11246613, EMJ 2006 "Evolution of triage systems", NPS Jonathan Letterman, health.mil (Sept 2026), ExecutiveGov. See sources.md.
# Picture plan: DVIDS 1029498/1029499 (human-machine teaming day/night), 1029279 (Gate 4), 1029278 (team garages); history = public-domain stills and documents, labelled. The casualties were simulated.
C = lambda i, s, **k: (str(i), s, k)
G = lambda name, **k: ("g:" + name, 0, k)
CASE = "THE SAVE · 015"
S = "<span style=\"color:#2BB3A3\">{}</span>"
SRC = "SOURCE: DARPA TRIAGE CHALLENGE PAGES · NOV 2026"

LINES = [
 # ---------------- COLD OPEN ----------------
 ("A tornado has hit an open air market. Smoke fills the air, and the darkness is heavy. It is a simulation. And the ones sent in to search for the casualties are robots and drones.",
  [C("TBD_robot_night", 1.0)], dict(kind="tense")),
 ("On November thirteenth, twenty twenty-six, DARPA ended its Triage Challenge in Texas. One team left with one point five million dollars. And DARPA's director said, quote, we've decisively proven that human-machine teams outperform every approach to the problem. But that's not enough, right?",
  [C("TBD_robot_day", 1.0)], dict(kind="punch")),
 ("In this episode, we follow one idea back to its start. How sorting the wounded took shape in two wars. What the robots were asked to do. And what DARPA says is still unfinished.",
  [G("title", kicker=CASE, title="ROBOTS THAT FIND THE WOUNDED", sub="HOW " + S.format("TRIAGE") + " BEGAN", size=200)], dict(kind="drive", gap=2.0)),

 # ---------------- I. LARREY ----------------
 ("It starts with a French surgeon, long before any robot.",
  [G("chapter", case="FRANCE · 1792", n="I", t="THE FLYING AMBULANCE")], dict(gap=1.0, kind="calm")),
 ("His name was Dominique Jean Larrey. He lived from seventeen sixty-six to eighteen forty-two. He served Napoleon through twenty-five campaigns, and one medical history review calls him the founder of the modern triage system.",
  [C("TBD_larrey_still", 1.0)], dict(kind="calm")),
 ("In seventeen ninety-two, he joined the Army of the Rhine. He saw a problem. The usual practice, that review says, was to leave the wounded where they fell, and gather them up when the battle was over. Larrey saw that care often came twenty-four to thirty-six hours late.",
  [C("TBD_battlefield_print", 1.0)], dict(kind="tense")),
 ("So he proposed what he called flying ambulances. Wagons pulled by horses, built to move fast and carry what a surgeon needed. They took the wounded, friend and enemy alike, from active battlefields. They gathered casualties at a field hospital about three miles behind the lines. In the Egyptian campaigns, the review says, he used camels instead.",
  [C("TBD_flying_ambulance", 1.0)], dict(kind="calm")),
 ("At its peak, the review says, his system cut the delay in care from twenty-four to thirty-six hours down to about one hour.",
  [G("stat", a="1 HOUR", b="DELAY IN CARE AT THE PEAK OF LARREY'S AMBULANCES, DOWN FROM 24 TO 36 HOURS", c="SOURCE: PMC11246613, DOMINIQUE-JEAN LARREY, THE FOUNDER OF THE MODERN TRIAGE SYSTEM")], dict(kind="drive")),
 ("Napoleon himself said, quote, if the army were to raise a column to the memory of anyone, it should be to that of Larrey. All the wounded are of his family. He was known as father to the wounded. And in the retreat from Russia, the review says, beaten French soldiers risked their lives to carry him out, calling, save him who saved us.",
  [G("doc", header="NAPOLEON · AS QUOTED IN A 2024 REVIEW", title="ALL THE WOUNDED ARE OF HIS FAMILY", tsize=64, body="If the army were to raise a column to the memory of anyone, it should be to that of Larrey.", source="SOURCE: PMC11246613")], dict(kind="slow")),

 # ---------------- II. LETTERMAN ----------------
 ("Seventy years later, America faced the same problem.",
  [G("chapter", case="UNITED STATES · 1862", n="II", t="THE LETTERMAN SYSTEM")], dict(gap=1.0, kind="calm")),
 ("The same review says the British Army did not use ambulances for another sixty years. And, in the review's telling, the United States did not begin evacuating the wounded from active battlefields until the Civil War.",
  [C("TBD_civilwar_print", 1.0)], dict(kind="normal")),
 ("Jonathan Letterman, born in Pennsylvania in eighteen twenty-four, became medical director of the Army of the Potomac in June eighteen sixty-two. After the Second Battle of Manassas, the National Park Service says, it was clear that major improvements were needed. Letterman started the Ambulance Corps, and developed a system of triage for prioritizing patient treatment. After Antietam he wrote that the wounded had every care bestowed upon them.",
  [C("TBD_letterman_still", 1.0)], dict(kind="calm")),
 ("His evacuation system had three clear stations. Field dressing stations, field hospitals, and permanent hospitals.",
  [G("cards3", kicker="THE LETTERMAN SYSTEM · AS DESCRIBED BY THE NATIONAL PARK SERVICE", title="THREE STATIONS", cards=[dict(h="FIELD DRESSING", t="STATIONS", size=60), dict(h="FIELD", t="HOSPITALS", size=60), dict(h="PERMANENT", t="HOSPITALS", size=60)], footer="SOURCE: NATIONAL PARK SERVICE, JONATHAN LETTERMAN")], dict(kind="drive")),
 ("The Military Health System adds that wounded soldiers were brought to a triage center, for evaluation and treatment based on the severity of their injuries. Then to a field hospital, at a safe distance from artillery.",
  [C("TBD_ambulance_corps", 1.0)], dict(kind="normal")),
 ("The first big test came at Antietam, on September seventeenth, eighteen sixty-two. Health dot mil calls it the bloodiest single day in American wars. More than twenty-two thousand were killed, wounded or missing in twelve hours.",
  [G("stat", a="22,000+", b="KILLED, WOUNDED OR MISSING AT ANTIETAM IN 12 HOURS", c="SOURCE: HEALTH.MIL, SEPT 2026")], dict(kind="punch")),
 ("At Gettysburg, the same source says, eight hundred men moved through the tiers of care each day. After news of Fredericksburg reached General Ulysses S. Grant, he set up an ambulance corps in the Army of Tennessee. The whole Union Army adopted the plan in eighteen sixty-four. Today, the Park Service calls Letterman the Father of Modern Battlefield Medicine.",
  [C("TBD_letterman_doc", 1.0)], dict(kind="slow")),

 # ---------------- III. THE IDEA ----------------
 ("Now the idea itself. What does it mean to sort the wounded?",
  [G("chapter", case="THE IDEA", n="III", t="WHO GOES FIRST")], dict(gap=1.0, kind="question")),
 ("The word triage comes from the French verb trier. It means to sort. An emergency medicine journal, in two thousand six, says it was applied to sorting probably around seventeen ninety-two by Larrey. Another review puts the first triage somewhere between seventeen ninety-two and eighteen oh one, and questions how much credit Larrey deserves. Larrey wrote, quote, we would always start with the most dangerously wounded without regard to rank or distinction.",
  [G("doc", header="DOMINIQUE JEAN LARREY · AS QUOTED IN A 2024 REVIEW", title="WITHOUT REGARD TO RANK OR DISTINCTION", tsize=60, body="We would always start with the most dangerously wounded without regard to rank or distinction.", source="SOURCE: PMC11246613")], dict(kind="punch")),
 ("Those less severely wounded, he said, must wait until the gravely hurt have been addressed. The review calls that a highly unusual idea for its time. It is sorting by urgency, not by rank.",
  [C("TBD_larrey_text", 1.0)], dict(kind="calm")),
 ("Historians are careful here. A different review says the early history of triage is not fully clear, and much of its origin is still unknown. It suggests that in the Napoleonic wars, priority may have gone to those who could fight again, and says Larrey's idea differed from that.",
  [C("TBD_old_book", 1.0)], dict(kind="tense")),
 ("That review also says the word was recorded during the American Civil War, and points to an older root in sorting wool. The tools changed over two centuries. The question did not. Who needs help first.",
  [C("TBD_old_book", 9.0)], dict(kind="slow")),

 # ---------------- IV. THE PROBLEM ----------------
 ("Now fast forward to a problem that has not gone away.",
  [G("chapter", case="THE PROBLEM", n="IV", t="TOO MANY, TOO FEW")], dict(gap=1.0, kind="calm")),
 ("DARPA puts it simply. When earthquakes, major accidents or attacks happen, there are often far more victims than medical responders.",
  [C("TBD_garages", 1.0)], dict(kind="tense")),
 ("Triage, DARPA says, is the process of quickly assessing patients to determine who needs care first. Current methods, DARPA says, cannot always predict who needs life saving care first. Typically a handful of medics make those decisions in chaotic, dangerous conditions. And every casualty's life hinges on the speed and accuracy of those decisions.",
  [C("TBD_medic_role", 1.0)], dict(kind="calm")),
 ("Colonel Jeremy Pamplin, a retired Army doctor and the program manager, says, quote, in a mass casualty event, every minute makes a difference. But today's triage methods are time consuming and fragile.",
  [G("doc", header="COL. JEREMY C. PAMPLIN, M.D., U.S. ARMY (RET.) · PROGRAM MANAGER", title="EVERY MINUTE MAKES A DIFFERENCE", tsize=64, body="Today's triage methods are time consuming and fragile.", source=SRC)], dict(kind="punch")),
 ("So DARPA launched a challenge in twenty twenty-two. A prize competition, in three events over three years, with teams in three categories. Systems, Data and Virtual. The first event took place in September twenty twenty-four, in Perry, Georgia. In September twenty twenty-five, the second event presented teams with degraded sensing, dynamic obstacles, darkness and rugged terrain, and teams had to work with human medics.",
  [G("stat", a="3", b="EVENTS OVER THREE YEARS, STARTING IN 2022", c="SYSTEMS · DATA · VIRTUAL · " + SRC)], dict(kind="drive")),
 ("The goal, DARPA says, is autonomous systems, such as drones and robots, that can locate casualties, identify signs of injury, and pass critical data to response teams. They are built to work alongside human medics, who provide the hands-on care. Colonel Stacy Shackelford of the Joint Trauma System says, quote, by deploying remote technologies, we can better ensure that we get the right patients to the right level of care in the right time. A second contest asked algorithms to predict, from limited clinical data, what life saving help a casualty would need hours later.",
  [C("TBD_robot_day", 9.0)], dict(kind="normal")),

 # ---------------- V. FINALS ----------------
 ("In November twenty twenty-six, the test became the hardest yet.",
  [G("chapter", case="NOVEMBER 2026", n="V", t="DISASTER CITY")], dict(gap=1.0, kind="calm")),
 ("The Finals were held at Disaster City, near College Station, Texas. DARPA calls it a purpose built testbed, designed to be realistic and rigorous. The systems competition ran from November fifth to the thirteenth.",
  [C("TBD_garages", 8.0)], dict(kind="calm")),
 ("Ray Ivie, the director of research at Texas A and M Engineering Extension Services, which trains responders at the site, told KBTX that FEMA teams, fire, police and even the military train there. Triage with robots and sensors, he said, is directly in line with what they do.",
  [C("TBD_disaster_city", 1.0)], dict(kind="normal")),
 ("DARPA says teams faced darkness, smoke, fire, varied terrain, buildings and rubble. KBTX reported scenarios that ranged from nighttime war zones to a neighborhood devastated by a tornado. The events were simulated, and so were the casualties. DARPA's list of test conditions includes smoke, partial and full obstructions, multi-story and indoor spaces, and extreme lighting.",
  [C("TBD_robot_night", 8.0)], dict(kind="tense")),
 ("What did the machines have to do? DARPA says drones and ground robots, fully or partly autonomous, had to locate casualties, identify life threatening injuries, conduct trauma assessments, and capture vital signs from a standoff distance. Then share what they found with human medic teams.",
  [C("TBD_gate4", 1.0)], dict(kind="drive")),
 ("The first lane tested four gates. Locate casualties. A swift initial assessment. A detailed trauma evaluation. And vital signs. The second lane tested human and machine teaming.",
  [G("cards3", kicker="SYSTEMS FINALS · LANE 1 · FOUR GATES", title="THE GATES (LANE 1)", cards=[dict(h="LOCATE", t="CASUALTIES", size=70), dict(h="ASSESS", t="SWIFT, THEN DETAILED TRAUMA", size=70), dict(h="CAPTURE", t="VITAL SIGNS", size=70)], footer="SOURCE: DVIDS · DARPA TRIAGE CHALLENGE FINALS")], dict(kind="calm")),
 ("Teams earned points for passing gates. Scores reflected speed and accuracy, with bonus points for reporting casualties within what DARPA calls the golden window. That is the period after injury when medical treatment is most likely to prevent death.",
  [C("TBD_human_machine_day", 1.0)], dict(kind="tense")),

 # ---------------- VI. RESULT ----------------
 ("Then came the awards, on November thirteenth.",
  [G("chapter", case="NOVEMBER 13, 2026", n="VI", t="THE RESULT")], dict(gap=1.0, kind="calm")),
 ("RoboScout won the Systems competition and one point five million dollars. DART took second place and five hundred thousand dollars. DARPA lists the grand prize and the runner-up award as going to the teams that saved the most lives in simulated scenarios on the human and machine teaming lane. In the Data competition, a team called Disruptors won one million dollars.",
  [G("cards3", kicker="SYSTEMS + DATA · GRAND PRIZES", title="THE PODIUM", cards=[dict(h="$1.5M", t="ROBOSCOUT · SYSTEMS", size=100), dict(h="$500K", t="DART · RUNNER-UP", size=100), dict(h="$1M", t="DISRUPTORS · DATA", size=100)], footer=SRC)], dict(kind="punch")),
 ("DART also won three of the gate prizes. Find and locate, rapid triage, and trauma assessment. RoboScout won the gate for accurate vitals. Two self-funded teams took the technical capabilities awards. UAS DTU won three hundred thousand dollars, and Guardian Angel one hundred fifty thousand. KBTX reported that the top teams shared more than three point eight million dollars in prizes.",
  [C("TBD_gate4", 9.0)], dict(kind="calm")),
 ("DARPA Director Stephen Winchell said, quote, we've decisively proven that human-machine teams outperform every approach to the problem in some of the most rigorous, large scale, complex environments that you've ever seen. But that's not enough, right?",
  [G("doc", header="STEPHEN WINCHELL · DARPA DIRECTOR · NOV 2026 · DARPA NEWS RELEASE OF NOV 16", title="BUT THAT'S NOT ENOUGH, RIGHT?", tsize=64, body="We've decisively proven that human-machine teams outperform every approach to the problem.", source="SOURCE: DARPA NEWS, NOV 16 2026")], dict(kind="punch")),

 # ---------------- VII. UNPROVEN ----------------
 ("So what is proven, and what is not?",
  [G("chapter", case="WHAT'S NEXT", n="VII", t="WHAT'S STILL OPEN")], dict(gap=1.0, kind="question")),
 ("Winchell said some teams did very well at identifying victims. Others did well at triage, lifesaving or evacuation. So there is a lot the community can learn from each other. The pages we read list prizes and rankings, but no count of lives saved. And everything happened in an exercise.",
  [C("TBD_robot_day", 24.0)], dict(kind="tense")),
 ("Colonel Pamplin told KBTX he hopes the community can take these tools to real world use cases, harden them, and take the next steps. Kimberly Elenberg of team Chiron, who served on active duty for twenty-eight years and was a medic instructor, said she did not always have the tools her team needed. A student from the Delhi Technological University team, UAS DTU, called the challenge a very good test bed.",
  [C("TBD_human_machine_night", 1.0)], dict(kind="calm")),
 ("Winchell closed with a message to the teams. Quote, keep pushing hard, because this is the most important thing that you're going to be working on.",
  [C("TBD_robot_night", 16.0)], dict(kind="slow")),
 ("From a surgeon who sorted the wounded by hand, to a drone searching in the dark. The question is the same. Who needs help first.",
  [C("TBD_larrey_still", 15.0)], dict(kind="slow")),

 # ---------------- END ----------------
 ("Next time, on KEPT ALIVE: another place where the clock decided who lived. Stay with us.",
  [G("end", title="NEXT: THE SAVE", sub="SUBSCRIBE · KEPT ALIVE")], dict(kind="calm")),
 ("For education only. This is not medical advice. If you have a health concern, talk to a doctor.",
  [G("end", title="FOR EDUCATION ONLY", sub="NOT MEDICAL ADVICE")], dict(kind="calm", gap=2.0)),
]


# ====== PICTURE PLAN (2026-12-04): TBD ids replaced by real shots ======
IMGDIR = "/home/claude/work/s015/img"   # rebuilt by make_stills.py (public-domain scans via archive.org)
_PLAN = {"1": [["1029499", 226.0, None], ["1029499", 48.05, None], ["1029498", 239.87, None]], "2": [["1029498", 187, None], ["1029498", 508.15, None], ["1029498", 172.24, None], ["1029498", 612, None]], "23": [["1029278", 38, None], ["1029278", 76.41, None]], "24": [["1029498", 393, None], ["1029498", 698, None], ["1029279", 65.06, None], ["1029498", 716, None], ["1029498", 750.32, None]], "27": [["1029498", 112.46, None], ["1029498", 167.35, None], ["1029498", 306, None], ["1029278", 176.0, None], ["1029279", 124.29, None], ["1029498", 205, None], ["1029498", 342, None]], "29": [["1029278", 1, None], ["1029278", 21.82, None], ["1029279", 154.02, None]], "30": [["1029278", 70.04, None], ["1029278", 94.33, None], ["1029278", 81.67, None], ["1029278", 188, None]], "31": [["1029499", 240, None], ["1029499", 180.83, None], ["1029499", 880, None], ["1029499", 900, None], ["1029499", 262, None], ["1029499", 495, None]], "32": [["1029279", 31.23, None], ["1029279", 58.02, None], ["1029279", 69.7, None], ["1029279", 87.19, None]], "34": [["1029498", 527, None], ["1029498", 544, None], ["1029498", 480, None]], "37": [["1029279", 134.23, None], ["1029278", 128, None], ["1029278", 162, None], ["1029278", 205.3, None], ["1029498", 733, None], ["1029498", 19, None]], "40": [["1029498", 580.61, None], ["1029498", 646, None], ["1029498", 662.69, None], ["1029498", 742.01, None]], "41": [["1029499", 600.94, None], ["1029499", 642, None], ["1029499", 682, None], ["1029499", 742, None], ["1029499", 860.1, None]], "42": [["1029499", 702, None], ["1029499", 722, None]], "43": [["img", "larrey_face", "in"], ["1029499", 839.81, None]], "5": [["img", "larrey_pt", "in"], ["img", "memo_title", "pan"], ["img", "larrey_face", "in"]], "6": [["img", "eylau_a", "in"], ["img", "memo_p16", "pan"], ["img", "eylau_b", "in"]], "7": [["img", "memo_fa", "in"], ["img", "larrey_uni", "pan"], ["img", "memo_fa_line", "in"], ["img", "memo_p20", "pan"]], "11": [["img", "amb_types", "in"], ["img", "amb_shop", "pan"], ["img", "amb_citypt", "in"]], "12": [["img", "let_staff", "in"], ["img", "bearers", "in"], ["img", "amb_front", "pan"], ["img", "antietam_farm", "in"], ["img", "amb_train", "pan"]], "14": [["img", "amb57", "in"], ["img", "amb_parked", "pan"], ["img", "field_hosp", "in"]], "16": [["img", "corps_hosp", "in"], ["img", "red_rover", "pan"], ["img", "hosp_barracks", "in"], ["img", "amb_front", "in"]], "19": [["img", "memo_p20", "in"], ["img", "larrey_uni", "in"]], "20": [["img", "memo_title", "in"], ["img", "memo_p16", "in"], ["img", "memo_fa", "pan"]], "21": [["img", "hosp_barracks", "pan"], ["img", "amb_shop", "in"], ["img", "memo_p20", "pan"]]}
_TAG = {
 "mod": ("DARPA TRIAGE CHALLENGE FINALS · NOV 2026", "SIMULATED SCENARIOS · NOT A REAL EVENT"),
 "lar": ("LARREY · PORTRAIT PAINTING AND 1815 BOOK", "ILLUSTRATIVE · PUBLIC DOMAIN"),
 "eyl": ("ILLUSTRATIVE · 1807 PAINTING OF EYLAU", "NOT THE ARMY OF THE RHINE, 1792"),
 "cw":  ("CIVIL WAR PHOTOGRAPHS · ILLUSTRATIVE", "PHOTOGRAPHIC HISTORY OF THE CIVIL WAR, 1911"),
 "book": ("LARREY · MEMOIRS OF MILITARY SURGERY", "ENGLISH EDITION, 1815 · PUBLIC DOMAIN"),
}
_KIND = {5: "lar", 6: "eyl", 7: "book", 11: "cw", 12: "cw", 14: "cw", 16: "cw", 19: "book", 20: "book", 21: "cw", 43: "mod"}
def _apply():
    for k, shots in _PLAN.items():
        i = int(k) - 1; txt, _old, o = LINES[i]; new = []
        for a, b, c in shots:
            if a == "img": new.append(("img:" + b, 0, dict(kb=c)))
            else: new.append((a, b, dict(mode="fill", fy=0.5)))
        tag = _TAG[_KIND.get(int(k), "mod")]
        LINES[i] = (txt, new, dict(o, tag=tag))
_apply()

META = dict(
    case=CASE, label="KEPT ALIVE · THE SAVE", title="Triage",
    hint="Larrey, Dominique Jean Larrey, Letterman, Antietam, Manassas, Fredericksburg, Pamplin, Shackelford, Winchell, RoboScout, DART, Disruptors, Chiron, Delhi, Ivie, KBTX, Elenberg",
    imgs={k: IMGDIR + "/" + k + ".jpg" for k in sorted({b for v in _PLAN.values() for a, b, c in v if a == "img"})},
    mute_nat=sorted({sh[0] for _l in LINES for sh in _l[1] if not sh[0].startswith(("g:", "img:"))}),
    training=[],
    credit=("Footage (public domain, U.S. government): DARPA Triage Challenge Finals, Disaster City, Texas, November 2026, via DVIDS (video 1029278, 1029279, 1029498, 1029499) - the scenarios and casualties were simulated."
            r"\\NImages (public domain): Photographic History of the Civil War, vol. 7 (1911) and Larrey, Memoirs of Military Surgery (English edition, 1815), via Internet Archive; paintings of Larrey and of Eylau (1807, shown as illustration), via Internet Archive."
            r"\\NSources: DARPA Triage Challenge pages and news release (Nov 2026), KBTX, PMC11246613, EMJ 2006, National Park Service, health.mil. Graphics: KEPT ALIVE."
            r"\\NAppearance of U.S. government visual information does not imply endorsement. KEPT ALIVE is an independent channel, not affiliated with any government agency."
            r"\\NFor education only. This is not medical advice."),
)

# ---- pauses: relay QA needs the narration >= 12 dB over the pauses (mixcheck): music-only gaps of 1.9 s (as in 014)
for _i, (_t, _s, _o) in enumerate(LINES):
    if _i < len(LINES) - 1 and _o.get("gap", 0.45) < 1.9:
        _o["gap_old"] = _o.get("gap", 0.45); _o["gap"] = 1.9

# ---- subtitle display: number words -> digits (longest phrases first)
def _years():
    ones = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9}
    teens = {"ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15, "sixteen": 16, "seventeen": 17, "eighteen": 18, "nineteen": 19}
    tens = {"twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90}
    out = []
    for cw, c in (("seventeen", 17), ("eighteen", 18), ("twenty", 20)):
        for tw, t in tens.items():
            out.append((f"{cw} {tw}", f"{c}{t}"))
            for ow, o in ones.items(): out.append((f"{cw} {tw}-{ow}", f"{c}{t + o}"))
        for ow, o in ones.items(): out.append((f"{cw} oh {ow}", f"{c}0{o}"))
    return out
DISPLAY = _years() + [
 ("three point eight million dollars", "$3.8 million"), ("three hundred thousand dollars", "$300,000"), ("one point five million dollars", "$1.5 million"),
 ("five hundred thousand dollars", "$500,000"), ("one hundred fifty thousand dollars", "$150,000"), ("one million dollars", "$1 million"), ("twenty-five campaigns", "25 campaigns"),
 ("twenty-two thousand", "22,000"), ("twenty-eight years", "28 years"), ("eight hundred men", "800 men"), ("twenty-four to thirty-six hours", "24 to 36 hours"),
 ("twenty-four", "24"), ("thirty-six", "36"), ("twelve hours", "12 hours"), ("sixty years", "60 years"), ("Seventy years", "70 years"), ("three miles", "3 miles"),
 ("November thirteenth", "November 13th"), ("November fifth to the thirteenth", "November 5th to the 13th"), ("September seventeenth", "September 17th"), ("November fifth", "November 5th"),
]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))

# ---- moving background under cards (frozen-picture gate): dark blurred moving footage, lighten-blended (build_ep bg=(clip, start))
_BGS = [("1029498", 515.0), ("1029279", 103.0), ("1029499", 704.0), ("1029498", 548.0), ("1029279", 111.0), ("1029499", 722.0), ("1029498", 124.0), ("1029278", 36.0)]
_n = 0
for _i, (_t, _s, _o) in enumerate(LINES):
    _new = []
    for _sh in _s:
        if _sh[0].startswith("g:"):
            _c, _a = _BGS[_n % len(_BGS)]; _n += 1
            _sh = (_sh[0], _sh[1], dict(_sh[2], bg=(_c, _a + 3.0 * (_n // len(_BGS)))))
        _new.append(_sh)
    LINES[_i] = (_t, _new, _o)
