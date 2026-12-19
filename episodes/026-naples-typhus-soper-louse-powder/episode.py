# KEPT ALIVE · WAR MEDICINE · EP 26 — OUTBREAK: typhus in Naples, December 1943 - January 1944, and the louse-powder teams of Fred L. Soper (named: Soper, Davis, Riehl, Crichton, Fox, Bishop, Rosi; patients are NOT named)
# Each entry: (vo_text, shots, opts). shot: C(clip, start) | G(graphic, **opts). opts: gap, tag, kind (calm|punch|tense|slow|drive|question)
# SOURCES (all opened 2026-12-18, see sources.md claim -> page): [AJH] Soper, Davis, Markham, Riehl, "Typhus fever in Italy, 1943-1945, and its control with louse powder", Am J Hyg 45(3):305-334, May 1947 (NLM Profiles in Science, Fred L. Soper Papers, nlmuid-101584650X40);
#   [REP] "Report on the control of typhus in Naples, Italy, December 9, 1943 to January 2nd, 1944" (typed team report, NLM Soper Papers, nlmuid-101584650X123; OCR is rough: only legible numbers used);
#   [NLM] NLM Profiles in Science feature "World War II: Typhus Fever and Malaria in the Mediterranean"; [LIFE] NLM item record "Typhus in Naples", Life 28 Feb 1944 (two pages, nlmuid 101584650X84/85);
#   [NU] Northwestern Galter Library exhibit "Typhus and Malaria Commissions" (Reno Rosi, 12th General Hospital Unit); [EPA] EPA "DDT - A Brief History and Status"; [CDC] CDC "Typhus Fevers Basics".
# FOOTAGE: placeholders k26_* (composites to be built later from NARA / Naval Photographic Center / Army films on archive.org, PD mark; windows in footage_plan.md). NO film of the dusting itself is in our set: EVERY clip is ILLUSTRATIVE and chipped.
C = lambda i, s, **k: (str(i), s, k)
G = lambda name, **k: ("g:" + name, 0, k)
CASE = "WAR MEDICINE · EP 26"
S = "<span style=\"color:#D63A2F\">{}</span>"
SRC_AJH = "SOURCE: SOPER ET AL., AM. J. HYGIENE, 1947 (NLM)"
SRC_REP = "SOURCE: TYPHUS CONTROL TEAM REPORT, NAPLES, 1944 (NLM)"
SRC_NLM = "SOURCE: NATIONAL LIBRARY OF MEDICINE, PROFILES IN SCIENCE"
SRC_EPA = "SOURCE: U.S. EPA, DDT: A BRIEF HISTORY AND STATUS"

LINES = [
 # ---------------- COLD OPEN ----------------
 ("Naples, Monday, January tenth, nineteen forty-four. In this one day, the city's typhus teams make seventy-two thousand, six hundred twenty-two dustings. The method is simple and strange. A worker with a hand pump pushes a tube up a sleeve, down a collar, into the clothes of a person who does not undress, and blows in a powder meant to kill body lice. Twenty-six days earlier, on the first day of dusting, the count was seven hundred.",
  [C("k26_naples", 0.0)], dict(kind="punch")),
 ("That is the highest day in the paper's daily table. In the week ending January sixteenth, the teams made more than four hundred thirty-five thousand dustings in and around Naples. By the end of May, more than three million. Most of the people being dusted were not patients. They were ordinary Neapolitans, in the winter after the Germans left, in a city where typhus was spreading through the air-raid shelters. This is the story of how the typhus team got there, and of what its own doctors said they could prove, and could not.",
  [G("stat", a="72,622", b="DUSTINGS IN NAPLES ON JAN. 10, 1944 · 700 ON DEC. 15 · 435,721 IN THE WEEK ENDING JAN. 16 · 3,008,457 IN AND AROUND NAPLES, DEC. 1943 TO MAY 1944 · APPLICATIONS OF POWDER, NOT NUMBER OF PEOPLE", c=SRC_AJH)], dict(kind="tense")),
 ("Typhus in Naples, from the doctors' own report.",
  [G("title", kicker=CASE, title="TYPHUS IN NAPLES", sub="DECEMBER " + S.format("1943") + " – JANUARY 1944", size=150)], dict(kind="drive", gap=2.0)),

 # ---------------- I. THE SHELTERS ----------------
 ("First, the shelters.",
  [G("chapter", case="SEPTEMBER – NOVEMBER 1943", n="I", t="THE SHELTERS")], dict(gap=1.0, kind="calm")),
 ("Naples is a city of nearly a million people, and by the autumn of nineteen forty-three it has been bombed for months. The tenement districts around the port are badly damaged, and many families live underground, in air-raid shelters, mostly old stone quarries. The authors of the nineteen forty-seven paper estimate their capacity at two hundred twenty thousand people, and say it was severely taxed by the raids. Then, on September twenty-third, the Germans order the port zone cleared. About three hundred thousand people have to leave their homes in a single day.",
  [C("k26_naples", 28.0)], dict(kind="normal")),
 ("Typhus arrives with the war. A study by a Naples doctor, the typhus team's first report says, found no typhus in the city in the five years before nineteen forty-three. The nineteen forty-seven paper dates the first Naples cases to military hospitals in March, and follows the disease into a prison, Poggioreale, in the summer of nineteen forty-three. Bombs had hit the prison, it had no shelters, and its inmates were almost all infested with lice. On September thirtieth, before leaving, the paper says, the Germans opened the prison doors, and the infested inmates went into shelters that were already overcrowded. With the city in chaos, the paper says, this serious situation went unchallenged.",
  [C("k26_civ", 0.0)], dict(kind="normal")),
 ("The disease is carried by body lice, which live in the seams of clothing, and which spread easily where people are crowded, undernourished, and without baths or laundry. The numbers begin to move in November. Nine cases with onset in the week ending November seventh. By late November, more than thirty a week. In the first nine days of December, forty-one cases are reported, after fifty-five in all of November. The team's first report says that, although these figures were later modified, there was no doubt about the trend, or about the imminence of a serious epidemic.",
  [C("k26_naples", 59.9)], dict(kind="tense")),

 # ---------------- II. THE DOCTOR ----------------
 ("Now, the doctor.",
  [G("chapter", case="EGYPT AND ALGERIA, 1943", n="II", t="THE DOCTOR AND THE POWDER")], dict(gap=1.0, kind="calm")),
 ("The man who comes to Naples is Fred Soper, a Rockefeller Foundation doctor who, in nineteen forty-three, is assigned to the United States of America Typhus Commission. Its project begins that February by testing the Army's standard louse powder, called MYL, in two Egyptian villages where typhus is present. Dusting the seams of the villagers' clothes works well at first. Soper himself falls ill with typhus, and spends six weeks in the hospital. In the National Library of Medicine's account, he later called the whole project his lousy adventure.",
  [C("k26_port", 0.0)], dict(kind="normal")),
 ("While he is ill, later trials do worse, maybe because the powder was poorly made or had gone bad. The commission's chief, General Leon Fox, decides that louse powder is useless for villages, and concentrates on hospitals. Soper disagrees. He goes to Algiers with the Rockefeller Foundation's typhus team. There, the Pasteur Institute gives them space, and access to nearly one thousand prisoners at a prison for controlled tests of two powders, MYL and the new DDT.",
  [C("k26_port", 32.8)], dict(kind="normal")),
 ("Both work. MYL kills lice faster, DDT keeps working longer. And the team solves a practical problem. To dust a person without undressing them, they pump powder up sleeves, down necklines and waistbands, so the air between cloth and skin spreads it. Soper writes the procedure down. It becomes the basis of an Army circular on typhus control issued in late nineteen forty-three. Villagers, the National Library of Medicine says, turned up eagerly. The powder even gained a reputation among villagers as a remedy for sleeplessness, because people who were no longer itching finally slept.",
  [C("k26_naples", 400.0)], dict(kind="normal")),

 # ---------------- III. DECEMBER ----------------
 ("Then, December.",
  [G("chapter", case="DECEMBER 1943", n="III", t="THE FIRST WEEKS")], dict(gap=1.0, kind="calm")),
 ("By December ninth, Soper is in Naples, in meetings about the typhus situation with the Allied Military Government's public health office, under a British colonel, W. H. Crichton. At a meeting on December tenth, the ground rules are set. The team is to limit itself to delousing, with case-finding and reporting left to the city health department. Staff and transport will come from the city. Beyond two cars for the doctors, the promised transport is a pool of nineteen motorcycle tricycles from the air-raid defense service, and, the report notes, very few of them were available, and those that were proved unreliable.",
  [C("k26_naples", 93.0)], dict(kind="normal")),
 ("Powder is the next problem. Official information says the Army has only two hundred thousand tins of MYL in its stores, and no DDT. The team's report says that a personal visit to the supply dump found between five and six hundred thousand tins. Fifty tons of DDT have been ordered, but will not arrive until January. And there are almost no hand pumps, until someone finds a small stock of the little Hudson dusters. On December seventeenth, the team is allowed to draw up to two hundred thousand tins.",
  [C("k26_naples", 131.6)], dict(kind="drive")),
 ("The work begins on December fifteenth, from a borrowed headquarters at the provincial laboratory. The first field job is a train. Seven hundred passengers are dusted before they leave on the first passenger train out of Naples since the Allied occupation, so that typhus does not travel with them. The next day the squads start visiting the homes of reported cases. They dust the family, the whole building, and anyone from the courtyard who wants it. And they keep finding cases nobody had reported.",
  [C("k26_civ", 41.5)], dict(kind="normal")),
 ("The numbers in those first two weeks are small. On December twenty-third, seven hundred thirteen dustings. And in the week ending December twenty-sixth, the same week in which the paper says the epidemic reaches its peak, with two hundred twenty-four new cases in Naples, the teams make a total of eight thousand eight hundred sixty-four.",
  [G("stat", a="224 CASES", b="NEW CIVILIAN TYPHUS CASES WITH ONSET IN NAPLES, WEEK ENDING DEC. 26, 1943 (THE PEAK) · 8,864 DUSTINGS THAT WEEK · 435,721 THE WEEK ENDING JAN. 16", c=SRC_AJH)], dict(kind="slow")),

 # ---------------- IV. THE SHELTERS AT NIGHT / STATIONS ----------------
 ("Night, in the shelters.",
  [G("chapter", case="LATE DECEMBER 1943", n="IV", t="THE NIGHT TEAMS")], dict(gap=1.0, kind="calm")),
 ("On December twenty-seventh, the teams go into the shelters. The work has to be done between six in the evening and midnight, when the shelters are fullest, so the workers need curfew passes, flashlights and night transport. Six teams, each with a physician and twelve dusters, make the rounds of eighty to ninety shelters, every week at first, and later every two weeks. They are meant to cover about ten thousand people a week.",
  [C("k26_naples", 162.7)], dict(kind="tense")),
 ("The next day, December twenty-eighth, the first two public dusting stations open, in a hospital and a school. At the hospital, the paper counts one hundred seven dustings on the first day, and one thousand six hundred twenty-five on the seventh. At the school, eight hundred thirty-seven on the first day, and three thousand five hundred eighty-five on the seventh. The paper says the stations became popular overnight, and that soon the sight of people on the street with powdered hair and clothes was too common to cause comment.",
  [C("k26_civ", 70.0)], dict(kind="normal")),
 ("A Northwestern University library exhibit says that Reno Rosi, an American from the Twelfth General Hospital, was one of the few American soldiers assigned to direct Italian civilian staff at the dusting stations, because he spoke Italian. It says he later recalled thousands of malnourished, unclean Italians huddled in bomb shelters, clamoring for the magic louse-killing powder.",
  [C("k26_naples", 444.0)], dict(kind="calm")),

 # ---------------- V. JANUARY ----------------
 ("And then, January.",
  [G("chapter", case="JANUARY 1944", n="V", t="THE BIG WEEK")], dict(gap=1.0, kind="calm")),
 ("On January third, the Typhus Commission takes over active control, under Colonel Harry Bishop, and Soper's team continues the mass dusting. The scale changes at once. January third, sixteen thousand two hundred fourteen dustings. January fifth, twenty-eight thousand five hundred thirty-four. January seventh, forty-two thousand five hundred ninety-five. January tenth, seventy-two thousand six hundred twenty-two.",
  [G("timeline", kicker="NAPLES · DUSTINGS PER DAY, DEC. 1943 – JAN. 1944", title="THE CLIMB", events=[dict(y="DEC 15", t="First day: 700, a train"), dict(y="JAN 3", t="16,214"), dict(y="JAN 5", t="28,534"), dict(y="JAN 7", t="42,595"), dict(y="JAN 10", t="72,622")], active=4, footer=SRC_AJH)], dict(kind="drive")),
 ("By January fifteenth, thirty-three stations are working, with about thirteen workers each. On that day, each one averaged one thousand six hundred eleven dustings. Together they used about two thousand five hundred pounds of powder. Each station has a foreman, a daily record and a supervisor, usually an Italian physician, who visits twice a day. A flying squadron starts work outside the city on January eighth.",
  [C("k26_naples", 187.7)], dict(kind="normal")),
 ("Then comes a question nobody can answer in the moment. Is it working? The paper tells us what the team saw. New cases fall in January, and by the week ending March fifth, the weekly number with onset in Naples is ten. Final cases in the city occur in April. Outside it, in May.",
  [C("k26_port", 120.1)], dict(kind="slow")),

 # ---------------- VI. THE COUNT ----------------
 ("What it counted.",
  [G("chapter", case="JULY 1943 – JUNE 1944", n="VI", t="THE COUNT")], dict(gap=1.0, kind="calm")),
 ("The final count, with duplicates removed, is one thousand four hundred three civilian cases in Naples, and three hundred eighteen deaths. Around the city, five hundred eleven more. With Italian military personnel, prisoners and unverified cases, two thousand twenty cases and four hundred twenty-nine deaths. The authors warn that reporting was incomplete, so that rates calculated from these numbers would have little meaning. Typhus in young children, they think, was probably reported less well.",
  [G("stat", a="2,020 CASES", b="TYPHUS CASES IN NAPLES AND ITS SURROUNDINGS, JULY 1943 TO JUNE 1944 · 429 DEATHS · 1,403 CIVILIAN CASES AND 318 DEATHS IN NAPLES ITSELF · THE AUTHORS SAY REPORTING WAS INCOMPLETE", c=SRC_AJH)], dict(kind="slow")),
 ("What did the powder do? The authors are careful. By the authors' estimate, the number of undeclared cases in the city peaked about fifteen days after the home-dusting squads began, before the mass stations could have mattered. In one district, Fuorigrotta, the epidemic was almost over by January fifth. For Fuorigrotta, their conclusion: one cannot prove that dusting was wholly responsible, but it was, they say, an important contributing factor. In their reading, dusting the family and neighbors of each case was an important part, and the stations and the shelter teams supplemented it.",
  [C("k26_naples", 212.8)], dict(kind="normal")),
 ("They also admit what the powder did not do. In a survey in July nineteen forty-four, in a district hit hard by typhus, a little more than half the children were found with lice, although the free dusting stations were a short walk away. Mass dusting in Naples, they write, was not a louse eradication project. It was a way of reducing lice enough to stop typhus passing from person to person. In the shelters, in late August, after routine dusting there had stopped in June, nearly half the children had lice.",
  [G("stat", a="53%", b="OF CHILDREN SURVEYED IN ONE HEAVILY HIT NAPLES DISTRICT (PALLONETTO SANTA LUCIA) HAD LICE IN JULY 1944 · NEARLY HALF OF THE CHILDREN IN THE SHELTERS IN LATE AUGUST, AFTER ROUTINE DUSTING THERE STOPPED IN JUNE · THE AUTHORS: THE DUSTING WAS A TYPHUS CONTROL MEASURE, NOT A LOUSE ERADICATION PROJECT", c=SRC_AJH)], dict(kind="tense")),

 # ---------------- VII. WHAT CHANGED ----------------
 ("Last, what changed.",
  [G("chapter", case="1944 – TODAY", n="VII", t="WHAT CHANGED")], dict(gap=1.0, kind="calm")),
 ("In America, Life magazine ran a two-page picture feature on the dusting on February twenty-eighth, nineteen forty-four. In Italy, the work went on. Between June nineteen forty-four and March nineteen forty-five, the team investigated twenty-four typhus cases and two deaths, most of them probably the flea-borne murine type. That fall, it held meetings with provincial health officers across liberated Italy, showed them how to dust, and left an emergency supply of powder and dust guns, in case typhus came back.",
  [C("k26_port", 139.2)], dict(kind="normal")),
 ("One of the two powders, DDT, has a long afterlife. The Environmental Protection Agency says it was first used with great effect against typhus, malaria and other insect-borne diseases, among military and civilian populations. In nineteen seventy-two, the agency canceled its use in the United States, citing harm to wildlife and possible risks to human health. Today it is classed as a probable human carcinogen, and a global treaty bans all uses except a limited exemption for controlling malaria mosquitoes.",
  [C("k26_naples", 247.0)], dict(kind="slow")),
 ("The Centers for Disease Control and Prevention says epidemic typhus today is uncommon, and is spread by body lice. The record we have of Naples is not a triumphant film. It is a typed report and a journal paper, with the numbers by day, and a team that wrote down both what it did and what it could not prove.",
  [C("k26_port", 170.3)], dict(kind="calm")),
 ("Next time on KEPT ALIVE: another story of how medicine keeps people alive under pressure.",
  [C("k26_naples", 278.0)], dict(kind="calm")),
 ("This has been KEPT ALIVE: more stories from American medical history.",
  [C("k26_civ", 98.7)], dict(kind="calm")),
 ("For education only. This is not medical advice. If you have a health concern, talk to a doctor.",
  [G("end", title="KEPT ALIVE", sub="FOR EDUCATION ONLY · NOT MEDICAL ADVICE")], dict(kind="calm")),
]
LINES = [l for l in LINES if l[0]]

# ---- pauses: relay QA needs narration >= 12 dB over the pauses -> music-only gaps of 1.9 s (as 014-025)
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
 ("seventy-two thousand, six hundred twenty-two", "72,622"), ("seventy-two thousand six hundred twenty-two", "72,622"), ("four hundred thirty-five thousand", "435,000"),
 ("sixteen thousand two hundred fourteen", "16,214"), ("twenty-eight thousand five hundred thirty-four", "28,534"), ("forty-two thousand five hundred ninety-five", "42,595"),
 ("eight thousand eight hundred sixty-four", "8,864"), ("three thousand five hundred eighty-five", "3,585"), ("one thousand six hundred twenty-five", "1,625"), ("one thousand six hundred eleven", "1,611"),
 ("one thousand four hundred three", "1,403"), ("two thousand twenty cases", "2,020 cases"), ("four hundred twenty-nine", "429"), ("three hundred eighteen", "318"), ("five hundred eleven", "511"),
 ("five hundred eighty-five", "585"), ("seven hundred thirteen", "713"), ("eight hundred thirty-seven", "837"), ("two hundred twenty-four", "224"), ("two hundred twenty thousand", "220,000"),
 ("three hundred thousand", "300,000"), ("two hundred thousand", "200,000"), ("five and six hundred thousand", "500,000 and 600,000"), ("two thousand five hundred pounds", "2,500 pounds"),
 ("one hundred seven", "107"), ("seven hundred passengers", "700 passengers"), ("Seven hundred", "700"), ("the count was seven hundred", "the count was 700"), ("more than three million", "more than 3 million"),
 ("fifty tons", "50 tons"), ("nineteen motorcycle", "19 motorcycle"), ("twenty-four typhus cases", "24 typhus cases"), ("thirty-three stations", "33 stations"), ("twenty-six days", "26 days"),
 ("forty-one cases", "41 cases"), ("fifty-five", "55"), ("twenty-four cases", "24 cases"), ("twenty-seventh", "27th"), ("twenty-eighth", "28th"), ("twenty-third", "23rd"), ("twenty-sixth", "26th"),
 ("sixteenth", "16th"), ("seventeenth", "17th"), ("fifteenth", "15th"), ("thirtieth", "30th"), ("fifth", "5th"), ("seventh", "7th"), ("eighth", "8th"), ("ninth", "9th"), ("tenth", "10th"), ("third", "3rd"),
]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
# hard terms: Soper = "SOH-per"; Poggioreale not spoken; Crichton = "KRY-tun"; Fuorigrotta = "fwor-ee-GROT-ah"; Rosi = "ROH-zee"; MYL = "M-Y-L"; DDT = "D-D-T"; Neapolitans = "nee-uh-POL-ih-tunz"

# ---- on-screen labels (per footage key). NONE of the clips shows the dusting itself.
_TAG = {
 "naples": ("U.S. NAVY FILM · NAPLES, OCT. 1943", "BOMB DAMAGE BEFORE THE EPIDEMIC · ILLUSTRATIVE · NO FILM OF THE DUSTING"),
 "civ":    ("FILMS OF ITALIAN CIVILIANS, 1943-44", "ILLUSTRATIVE · NOT THE DUSTING · PLACE NOT CONFIRMED AS NAPLES"),
 "port":   ("U.S. NAVY / ARMY FILMS · NAPLES AND OTHER PORTS, 1943-45", "ILLUSTRATIVE · NOT THE EVENT NAMED"),
}
for _i, (_t, _s, _o) in enumerate(LINES):
    for _sh in _s:
        if _sh[0].startswith("k26_"):
            LINES[_i] = (_t, _s, dict(_o, tag=_o.get('tag') or _TAG[_sh[0][4:]])); break

# ---- moving background under cards (frozen-picture gate): spare tail of each composite, see footage_plan.md (offsets patched by plan_offsets.py apply)
_BGS = [("k26_naples", 286.3), ("k26_civ", 105.8), ("k26_port", 189.6)]  # per-card spare offsets: base + 7.5 s * (use number of that composite)
_n = 0; _use = {}
def _bg(_c):
    _k = _use.get(_c, 0); _use[_c] = _k + 1
    return (_c, round(dict(_BGS)[_c] + 7.5 * _k, 1))   # a different spare offset for every card of one composite
for _i, (_t, _s, _o) in enumerate(LINES):
    _new = []
    for _sh in _s:
        if _sh[0].startswith("g:"):
            _c = "k26_port" if _sh[0] == "g:timeline" else _BGS[_n % len(_BGS)][0]
            if _sh[0] != "g:timeline": _n += 1
            _sh = (_sh[0], _sh[1], dict(_sh[2], bg=_bg(_c)))
        _new.append(_sh)
    LINES[_i] = (_t, _new, _o)

META = dict(
    case=CASE, label="KEPT ALIVE · WAR MEDICINE", title="Typhus in Naples",
    hint="Naples, Soper, Fred Soper, Crichton, Fox, Bishop, Rosi, Rockefeller Foundation, Typhus Commission, MYL, DDT, Algiers, Pasteur Institute, Fuorigrotta, Cotugno, Hudson duster, Life, typhus, Neapolitans",
    imgs={},
    mute_nat=sorted({sh[0] for _l in LINES for sh in _l[1] if not sh[0].startswith(("g:", "img:"))}),
    training=[],
    credit=("Archival film (public domain, U.S. National Archives / U.S. Naval Photographic Center / U.S. Army via the Internet Archive): see description. Footage is illustrative and marked on screen; no film of the dusting in Naples is shown. Sources of facts: Soper, Davis, Markham and Riehl, American Journal of Hygiene, 1947, and the typhus control team report (National Library of Medicine, Fred L. Soper Papers); NLM Profiles in Science; U.S. EPA; CDC."
            r"\NAppearance of U.S. government visual information does not imply endorsement. KEPT ALIVE is an independent channel, not affiliated with any government agency."
            r"\NFor education only. This is not medical advice."),
)
