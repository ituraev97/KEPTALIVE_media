# KEPT ALIVE · OUTBREAK 018 — Yellow fever and the volunteers who let mosquitoes bite them (U.S. Army Yellow Fever Board, Cuba, 1900-1901)
# Each entry: (vo_text, shots, opts). shot: C(clip, start) | G(graphic, **opts). opts: gap, tag, kind (calm|punch|tense|slow|drive|question)
# Sources: see sources.md (Military Medicine 2001 supplement via DTIC ADA399177; NLM Reed/Carroll/Agramonte/Lazear Preliminary Note 1900; UVA Historical Collections exhibit; PBS American Experience; AMA J Ethics 2009; James Lind Library; PMC5208459). Written 2026-12-07 (START run); fact-checked 2026-12-07 by a separate agent (see sources.md '## Fact-check'). Voice NOT ordered.
# NO FILM OF THESE EVENTS EXISTS. Every clip below is ILLUSTRATIVE archive footage: label each shot 'ILLUSTRATIVE · NOT THIS EVENT' (+ year/place of the film). Never show an actual patient's face under illness words. No gore.
# ---- CLIP PLAN (clip id -> intended visual; footage task is separate; prefer archive.org public-domain / NARA / LOC / NLM / WRAIR-DVIDS) ----
# k18_open     : early-1900s tropical-hospital / tent-camp / screened-building feel; mosquito macro (Aedes aegypti, modern public-domain lab/CDC/USDA/DVIDS entomology footage, labelled 'TODAY')
# k18_mosq     : macro Aedes aegypti female biting/feeding on skin (PD lab footage, CDC PHIL / USDA / DVIDS), labelled 'TODAY · ILLUSTRATIVE'
# k18_havana   : Havana street/harbor/Malecon 1898-1905 (archive.org 'Havana' actualities, Spanish-American War era; LOC Edison/AM&B films), labelled with year
# k18_war      : US troops in Cuba 1898-1900 (Edison/LOC Spanish-American War actualities; Rough Riders, transports), labelled 'ILLUSTRATIVE · 1898'
# k18_hosp     : army hospital tents / wards of the era (LOC / NARA / NLM stills + Ken Burns) ; wards must show NO faces of patients
# k18_lab      : microscope / lab bench 1900s-1920s (archive.org medical-lab films, NLM) or modern WRAIR lab (DVIDS), labelled
# k18_portraits: public-domain portraits & stills (Reed, Carroll, Lazear, Agramonte, Finlay, Gorgas, Sternberg: NLM/LOC/Wikimedia Commons) as Ken-Burns stills - these are real PD portraits, allowed
# k18_camp     : tents/camp life of US Army 1898-1901 (LOC / NARA stills, Edison camp films), labelled; for Camp Lazear use the real 1900 Camp Lazear photographs (NLM/LOC/UVA PD) as stills
# k18_ship     : immigrant steamer / Spanish emigrants arriving, harbor (archive.org immigration films 1900s), labelled 'ILLUSTRATIVE · NOT CUBA' where applicable
# k18_clean    : sanitation: street sweepers, oil / pyrethrum fumigation, screening, water barrels (archive.org mosquito-control films 1920s-40s, USPHS, NARA), labelled by year
# k18_end      : Havana skyline / Walter Reed Army hospital today (DVIDS), or sea/harbor sunset; closing
C = lambda i, s, **k: (str(i), s, k)
G = lambda name, **k: ("g:" + name, 0, k)
CASE = "OUTBREAK · 018"
S = "<span style=\"color:#2BB3A3\">{}</span>"
SRC_PN = "SOURCE: REED, CARROLL, AGRAMONTE, LAZEAR, 'THE ETIOLOGY OF YELLOW FEVER: A PRELIMINARY NOTE' (1900)"
SRC_MM = "SOURCE: MILITARY MEDICINE 166, SUPPL. 1 (2001)"
SRC_AG = "SOURCE: AGRAMONTE, IN MILITARY MEDICINE 166, SUPPL. 1 (2001)"

LINES = [
 # ---------------- COLD OPEN ----------------
 ("December twenty-first, nineteen hundred. A farm outside Havana, Cuba. A civilian employee of the Army, John Moran, walks into a small wood-frame building, divided in two by a wire screen, and waits.",
  [C("k18_open", 0.5)], dict(kind="punch")),
 ("Fifteen mosquitoes that had fed on yellow fever patients have just been released into the larger half of the building. They are part of a test. Moran has agreed to be bitten. One of the Board's own members later wrote that he asked for no pay.",
  [C("k18_mosq", 0.5)], dict(kind="tense")),
 ("He is bitten. Four days later, on Christmas morning, he feels dizzy, with a headache. The Army doctors watching him will confirm what he has. It is yellow fever.",
  [C("k18_open", 14.0)], dict(kind="tense")),
 ("For centuries, nobody knew how yellow fever spread. This building was part of the experiment that changed that. This is the story of the U.S. Army Yellow Fever Board, and of the men who let the mosquitoes in.",
  [G("title", kicker=CASE, title="YELLOW FEVER", sub="THE MEN WHO " + S.format("LET THE MOSQUITOES IN"), size=190)], dict(kind="drive", gap=2.0)),

 # ---------------- I. THE FEVER ----------------
 ("First, the disease.",
  [G("chapter", case="CUBA · 1898 – 1900", n="I", t="THE FEVER")], dict(gap=1.0, kind="calm")),
 ("Yellow fever is a virus. In nineteen hundred, nobody knew that. Doctors knew the pattern. A sudden fever, aching, and in the worst cases a yellow tint to the skin, which gave the disease its name. Many of the sickest patients died.",
  [C("k18_hosp", 0.5)], dict(kind="calm")),
 ("Havana had lived with it for generations. One estimate puts the average at roughly four hundred sixty yellow fever deaths a year in the city between eighteen ninety and nineteen hundred. Another says the disease had been endemic there for a hundred and forty years.",
  [C("k18_havana", 0.5)], dict(kind="normal")),
 ("In eighteen ninety-eight, the United States went to war with Spain, and American soldiers came to Cuba. After the war the Army stayed to run the island. And the soldiers, like the Spanish immigrants who kept arriving, mostly had never been exposed to the disease.",
  [C("k18_war", 0.5)], dict(kind="normal")),
 ("The Military Medicine history of the Board says that between August and December of eighteen ninety-nine, over twelve thousand Spanish immigrants disembarked in Cuba. Newcomers like these usually had little immunity.",
  [G("stat", a="12,000+", b="ARRIVED FROM SPAIN, AUG – DEC 1899 · MOSTLY NOT IMMUNE", c=SRC_MM)], dict(kind="calm")),
 ("What caused it? The common belief was filth. Dirty streets, dirty clothing, dirty bedding. The Army cleaned Havana. And in nineteen hundred, an Army health report still counted three hundred and ten yellow fever deaths in the city.",
  [C("k18_havana", 12.0)], dict(kind="normal")),
 ("A Cuban doctor had suggested something stranger. On August fourteenth, eighteen eighty-one, Carlos Finlay presented his theory in Havana: that a mosquito carried yellow fever from one person to the next. According to the PBS timeline, he was met with silence.",
  [C("k18_portraits", 0.5)], dict(kind="calm")),

 # ---------------- II. THE BOARD ----------------
 ("Then, in nineteen hundred, the Army decided to test it.",
  [G("chapter", case="MAY – AUGUST 1900", n="II", t="THE BOARD")], dict(gap=1.0, kind="calm")),
 ("In May of nineteen hundred, Surgeon General George Sternberg set up a board of four. Major Walter Reed was its head. With him were James Carroll, Aristides Agramonte, and Jesse Lazear, a Johns Hopkins-trained scientist who had joined the Army to study tropical disease.",
  [C("k18_portraits", 12.0)], dict(kind="normal")),
 ("Lazear and Agramonte were already in Cuba. Reed and Carroll left Washington in late June. And Finlay himself helped the Board get its first mosquitoes.",
  [C("k18_lab", 0.5)], dict(kind="normal")),
 ("The mosquito had a name that changed over the years. Reed's board called it Culex fasciatus. Later it was Stegomyia, and today it is called Aedes aegypti.",
  [C("k18_mosq", 8.0)], dict(kind="calm")),
 ("An earlier clue came from Henry Rose Carter, who in eighteen ninety-eight noticed that in a Mississippi outbreak there was a delay of ten to seventeen days before one case led to another. That looked like something had to ripen somewhere in between. Reed later told Carter that his Mississippi work did more than anything else to impress him with the importance of an intermediate host.",
  [C("k18_lab", 10.0)], dict(kind="normal")),
 ("The first experiments were not conclusive. Then, on August twenty-seventh, nineteen hundred, James Carroll allowed a mosquito to bite him. It had earlier fed on yellow fever patients.",
  [C("k18_hosp", 10.0)], dict(kind="tense")),
 ("According to the Board's own report, he felt tired two days later and had fever on the thirty-first. Jaundice appeared on September third. He was seriously ill. He recovered.",
  [G("doc", header="REED, CARROLL, AGRAMONTE & LAZEAR · 1900", title="CARROLL · AUGUST 1900", tsize=60, body="Jaundice appeared on September 3d.", source=SRC_PN)], dict(kind="normal")),
 ("Carroll was not the only one. A soldier, William Dean, was bitten four days after Carroll, and he fell ill too.",
  [C("k18_hosp", 20.0)], dict(kind="calm")),

 # ---------------- III. LAZEAR ----------------
 ("Then the Board lost one of its own.",
  [G("chapter", case="SEPTEMBER 1900", n="III", t="JESSE LAZEAR")], dict(gap=1.0, kind="calm")),
 ("On August sixteenth, Lazear had been bitten by a mosquito that had been infected ten days earlier, and nothing happened. On September thirteenth, at Las Animas Hospital, while he was collecting blood from patients, another mosquito settled on his hand.",
  [C("k18_portraits", 24.0)], dict(kind="calm")),
 ("The Board's published report says that, because the earlier bite had done no harm, he deliberately let this one keep feeding. But a University of Virginia exhibit notes that Lazear himself never revealed the actual circumstances, so how it happened remains a matter of interpretation.",
  [G("doc", header="REED, CARROLL, AGRAMONTE & LAZEAR · 1900", title="LAZEAR · SEPTEMBER 13", tsize=60, body="...he deliberately allowed this particular mosquito, which had settled on the back of his hand, to remain until it had satisfied its hunger.", source=SRC_PN)], dict(kind="tense")),
 ("He felt ill on the evening of September eighteenth. He died on the evening of September twenty-fifth, nineteen hundred, of yellow fever, at Columbia Barracks, Cuba.",
  [C("k18_hosp", 30.0)], dict(kind="slow")),
 ("A month later, the Board's preliminary note was presented to the American Public Health Association meeting in Indianapolis. The paper's second conclusion was plain. In the Board's words, the mosquito serves as the intermediate host for the parasite of yellow fever.",
  [G("doc", header="PRELIMINARY NOTE · OCTOBER 1900", title="CONCLUSION 2", tsize=62, body="The mosquito serves as the intermediate host for the parasite of yellow fever.", source=SRC_PN)], dict(kind="normal")),
 ("But a few cases and a death were not enough for proof. Reed returned to Cuba in October, and this time he wanted a controlled experiment. He named it after the colleague he had lost.",
  [C("k18_camp", 0.5)], dict(kind="drive")),

 # ---------------- IV. CAMP LAZEAR ----------------
 ("Camp Lazear opened on November twentieth, nineteen hundred.",
  [G("chapter", case="NOV 1900 – JAN 1901", n="IV", t="CAMP LAZEAR")], dict(gap=1.0, kind="calm")),
 ("It stood in an open field about a mile from the town of Quemados, near the Army's Columbia Barracks. Floored hospital tents, and strict quarantine. The volunteers agreed to stay inside the camp for the length of the experiments.",
  [C("k18_camp", 10.0)], dict(kind="normal")),
 ("The Army built two small wood-frame buildings. One was for infected clothing and bedding. The other, divided by a wire screen, was for mosquitoes.",
  [C("k18_camp", 20.0)], dict(kind="normal")),
 ("The first test was against the old belief that filth spread yellow fever. Starting on November thirtieth, volunteers slept for twenty nights at a time in the clothing building, among bedding and clothes soiled by yellow fever patients. Seven men took part across three trials. None of them got sick.",
  [C("k18_camp", 30.0)], dict(kind="tense")),
 ("The mosquito building was different. And one of the first men in the camp to get yellow fever was Private John Kissinger of the Hospital Corps. He had been bitten on November twentieth with no result. Bitten again on December fifth, he had chills on the evening of December eighth. The case was of moderate severity.",
  [C("k18_lab", 20.0)], dict(kind="normal")),
 ("Agramonte later wrote that Kissinger volunteered in the interest of humanity and the cause of science.",
  [G("doc", header="MILITARY MEDICINE · 2001", title="PRIVATE JOHN KISSINGER", tsize=60, body="...in the interest of humanity and the cause of science.", source=SRC_AG)], dict(kind="calm")),
 ("Then came Moran, on December twenty-first, and his case opened this film. Altogether, the Camp Lazear experiments produced several cases. None of the volunteers died.",
  [C("k18_open", 22.0)], dict(kind="normal")),

 # ---------------- V. THE CONTRACT ----------------
 ("Not everyone was a soldier, and not everyone refused the money.",
  [G("chapter", case="THE CONSENT", n="V", t="THE CONTRACT")], dict(gap=1.0, kind="calm")),
 ("Some volunteers were Spanish immigrants, recently arrived in Cuba. The surviving consent papers are in Spanish, with English translations.",
  [C("k18_ship", 0.5)], dict(kind="calm")),
 ("The contract with Antonio Benigno, dated November twenty-sixth, nineteen hundred, survives. It says he would receive one hundred dollars in American gold. If he fell ill, he would receive a further hundred upon his recovery.",
  [G("doc", header="CONTRACT · ANTONIO BENIGNO · NOV 26, 1900", title="$100 IN AMERICAN GOLD", tsize=62, body="...binds himself not to leave the bounds of this camp during the period of the experiments.", source=SRC_MM)], dict(kind="drive")),
 ("If he died, two hundred dollars would be sent to his beneficiary. If he left camp during the experiments, he would forfeit the benefits. Other accounts give different sums for later volunteers, but the surviving contract says one hundred.",
  [C("k18_ship", 12.0)], dict(kind="normal")),
 ("Reed told others that the American volunteers had also given written consent. The University of Virginia's collection notes that no consent documents for the Americans appear to survive.",
  [C("k18_camp", 40.0)], dict(kind="normal")),
 ("After a case on December fifteenth, Agramonte recalled, many of the Spanish volunteers panicked and lost interest in the progress of science.",
  [C("k18_ship", 22.0)], dict(kind="normal")),
 ("So how should we judge it? On one side, there were written consent forms, doctors who tested the risk on themselves first, On the other, an article in the American Medical Association's Journal of Ethics argues that money, ignorance of the risks, and the promise of free medical care also played a part.",
  [C("k18_hosp", 40.0)], dict(kind="slow")),
 ("The first phase, that article says, was haphazard. It also says Dean may have been given a misleading account of the risks. And not every experiment of that time was run by Reed.",
  [C("k18_lab", 30.0)], dict(kind="normal")),
 ("In nineteen oh one, a Cuban doctor, Juan Guiteras, ran his own series in Havana. By the Military Medicine count, seven cases, while another source says eight people were inoculated. Three died, including an American nurse, Clara Maass. According to the Military Medicine history, the deaths led to an order to suspend such experiments.",
  [C("k18_hosp", 50.0)], dict(kind="slow")),
 ("The Camp Lazear volunteers all survived. But the line between consent and pressure, and between pay and persuasion, is the one modern research ethics were built to guard.",
  [C("k18_camp", 50.0)], dict(kind="calm")),

 # ---------------- VI. THE RESULT ----------------
 ("The proof was in. What would the Army do with it?",
  [G("chapter", case="1901", n="VI", t="HAVANA SCOURED")], dict(gap=1.0, kind="calm")),
 ("Reed reported the findings in Havana on February sixth, nineteen oh one, at the Pan-American Medical Congress. The paper followed in the Journal of the American Medical Association on February sixteenth.",
  [C("k18_portraits", 36.0)], dict(kind="normal")),
 ("And Finlay's old theory finally had evidence behind it. Finlay lived to see his idea proved. He died in Havana in nineteen fifteen.",
  [C("k18_portraits", 44.0)], dict(kind="calm")),
 ("The Army's chief sanitary officer in Havana was William Gorgas, who had long blamed filth. The plan, in a phrase quoted in the Military Medicine history, was to give Havana a good scouring and a bath. But Gorgas had seen the Board's work and, by his own account, was convinced that the mosquito could convey yellow fever.",
  [C("k18_clean", 0.5)], dict(kind="normal")),
 ("Mosquito control began in February nineteen oh one. The method was simple. Screen the rooms of the sick, so mosquitoes could not bite them and carry the virus on. Drain standing water. Cover or oil the rain barrels. Burn pyrethrum powder in sealed rooms to kill the insects.",
  [C("k18_clean", 12.0)], dict(kind="drive")),
 ("The numbers moved fast. The Military Medicine history says there were twelve yellow fever deaths in Havana in January and February of nineteen oh one, and then only six for the rest of the year.",
  [G("stat", a="12 → 6", b="HAVANA YELLOW FEVER DEATHS · JAN–FEB vs. 10 MONTHS OF 1901", c=SRC_MM)], dict(kind="drive")),
 ("The last yellow fever death in Havana was on September twenty-eighth, nineteen oh one. From that September until July of nineteen oh two, the history says, there was not even a single case.",
  [C("k18_clean", 24.0)], dict(kind="normal")),
 ("A disease that had been in Havana for well over a century was, in the words of that history, essentially wiped out within months.",
  [C("k18_havana", 24.0)], dict(kind="calm")),
 ("Walter Reed did not live to see what came next. He died on November twenty-third, nineteen oh two, aged fifty-one, of peritonitis after his appendix ruptured. Gorgas went on to the Panama Canal Zone in nineteen oh four, to repeat the work at a larger scale.",
  [C("k18_portraits", 52.0)], dict(kind="slow")),
 ("In nineteen oh nine the Army opened a hospital named for Reed. Camp Lazear is long gone. But the answer to a question that had stood for centuries came from a handful of volunteers, paid and unpaid, and from one man who died testing it.",
  [C("k18_end", 0.5)], dict(kind="calm")),
 ("This has been KEPT ALIVE. For education only. This is not medical advice. If you have a health concern, talk to a doctor.",
  [G("end", title="KEPT ALIVE", sub="FOR EDUCATION ONLY · NOT MEDICAL ADVICE")], dict(kind="calm")),
]

# ---- pauses: relay QA needs narration >= 12 dB over the pauses -> music-only gaps of 1.9 s (as 014-016)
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
    out += [("nineteen hundred", "1900"), ("eighteen eighty-one", "1881"), ("nineteen oh two", "1902"), ("nineteen oh one", "1901"), ("nineteen oh four", "1904")]
    return out
DISPLAY = _years() + [
 ("four hundred sixty", "460"), ("a hundred and forty years", "140 years"), ("twelve thousand", "12,000"), ("fourteen feet by twenty", "14 by 20 feet"),
 ("one hundred dollars", "$100"), ("two hundred dollars", "$200"), ("fifteen mosquitoes", "15 mosquitoes"), ("twenty nights", "20 nights"),
 ("a hundred and fifty days", "150 days"), ("ten to seventeen days", "10 to 17 days"), ("fifty-one", "51"),
]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
# hard terms: Aedes aegypti = "AY-deez ay-JIP-tie"; Quemados = "kay-MAH-dohs"; Tiscornia = "tees-KOR-nya"; Agramonte = "ah-gra-MON-tay"; Guiteras = "ghee-TEH-rahs"; Maass = "mahss"; Finlay = "FIN-lay"; Gorgas = "GOR-gus"

# ---- on-screen labels (per footage id; see labels.md). NO FILM OF THE 1900 EVENTS EXISTS: every shot is marked.
_TAG = {
 "open": ("CAMP LAZEAR 1900 PHOTO · MOSQUITO FILM, 1940s", "ILLUSTRATIVE · NOT THIS EVENT"),
 "mosq": ("MOSQUITO FILM, 1940s", "ILLUSTRATIVE · NOT THIS EVENT"),
 "havana": ("HAVANA 1898–1899 · EDISON FILMS", "ILLUSTRATIVE · NOT THIS EVENT"),
 "war": ("U.S. TROOPS, CUBA 1898 · EDISON FILMS", "ILLUSTRATIVE · NOT THIS EVENT"),
 "hosp": ("U.S. ARMY 1898 FILM · CAMP LAZEAR PHOTO", "ILLUSTRATIVE · NOT A HOSPITAL"),
 "lab": ("NIH LAB-DESIGN FILM, 1966", "ILLUSTRATIVE · NOT THIS EVENT"),
 "portraits": ("PUBLIC-DOMAIN PORTRAITS · KELLY, 1906", "HISTORICAL PHOTOS"),
 "camp": ("U.S. ARMY CAMPS 1898 · EDISON FILMS", "ILLUSTRATIVE · NOT THIS EVENT"),
 "ship": ("ELLIS ISLAND 1903 · ARMY TRANSPORT 1898", "ILLUSTRATIVE · NOT CUBA"),
 "clean": ("MOSQUITO CONTROL, U.S. 1936", "ILLUSTRATIVE · NOT HAVANA 1901"),
 "end": ("HAVANA HARBOR 1898 · EDISON FILM", "ILLUSTRATIVE · NOT THIS EVENT"),
}
for _i, (_t, _s, _o) in enumerate(LINES):
    for _sh in _s:
        if _sh[0].startswith("k18_"):
            LINES[_i] = (_t, _s, dict(_o, tag=_TAG[_sh[0][4:]])); break

# ---- de-duplicated source windows (variety gate 2026-12-10): non-overlapping offsets inside each composite (portraits/hosp keep their planned offsets)
_OFF = {"0|k18_open": 0.5, "1|k18_mosq": 0.5, "2|k18_open": 15.7, "6|k18_havana": 0.5, "7|k18_war": 0.5, "9|k18_havana": 16.5, "13|k18_lab": 0.5, "14|k18_mosq": 15.3, "15|k18_lab": 11.6, "24|k18_camp": 0.5, "26|k18_camp": 12.6, "27|k18_camp": 26.7, "28|k18_camp": 37.6, "29|k18_lab": 26.0, "31|k18_open": 24.4, "33|k18_ship": 0.5, "35|k18_ship": 9.6, "36|k18_camp": 55.8, "37|k18_ship": 24.1, "39|k18_lab": 32.2, "41|k18_camp": 66.9, "45|k18_clean": 0.5, "46|k18_clean": 19.8, "48|k18_clean": 38.2, "49|k18_havana": 32.4, "51|k18_end": 0.5}
for _i, (_t, _s, _o) in enumerate(LINES):
    LINES[_i] = (_t, [((_sh[0], _OFF.get(f'{_i}|{_sh[0]}', _sh[1]), _sh[2]) if not _sh[0].startswith('g:') else _sh) for _sh in _s], _o)

# ---- variety gate: two lines moved to unused footage windows
_REMAP = {39: ("k18_clean", 52.0), 40: ("k18_clean", 66.0)}
for _i, (_c, _a) in _REMAP.items():
    _t, _s, _o = LINES[_i]
    LINES[_i] = (_t, [(_c, _a, _s[0][2])] + list(_s[1:]), dict(_o, tag=_TAG[_c[4:]]))

# ---- moving background under cards (frozen-picture gate, 2026-12-10): dark blurred continuous archival film, lighten-blended
_BGS = [("k18_bg", x) for x in [0.5, 14.6, 18.4, 31.5, 36.9, 49.4, 53.5, 70.0, 85.8, 91.0, 98.2, 103.5, 117.9, 123.1, 135.2]]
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
    case=CASE, label="KEPT ALIVE · OUTBREAK", title="Yellow Fever",
    hint="Moran, Kissinger, Agramonte, Lazear, Carroll, Finlay, Gorgas, Guiteras, Maass, Benigno, Quemados, Aedes aegypti, Culex fasciatus",
    imgs={},
    mute_nat=sorted({sh[0] for _l in LINES for sh in _l[1] if not sh[0].startswith(("g:", "img:"))}),
    training=[],
    credit=("Archival film and photographs (public domain): see description. None of this material shows the events described; it is illustrative and marked on screen. Portraits: H. A. Kelly, Walter Reed and Yellow Fever (1906)."
            r"\NAppearance of U.S. government visual information does not imply endorsement. KEPT ALIVE is an independent channel, not affiliated with any government agency."
            r"\NFor education only. This is not medical advice."),
)
