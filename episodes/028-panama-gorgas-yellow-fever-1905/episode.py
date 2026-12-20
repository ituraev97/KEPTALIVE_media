# KEPT ALIVE · WAR MEDICINE · EP 28 — THE SAVE: Panama, 1905 — Col. William C. Gorgas, yellow fever, and the order to remove him (named: William C. Gorgas; Theodore Roosevelt, John F. Wallace, John F. Stevens, Theodore Shonts, Admiral John G. Walker, William H. Welch, Alexander Lambert, Charles A. L. Reed, George Goethals; NO patient is named)
# Each entry: (vo_text, shots, opts). shot: C(clip, start) | G(graphic, **opts). opts: gap, tag, kind (calm|punch|tense|slow|drive|question)
# SOURCES (all opened 2026-12-20, see sources.md claim -> page): [GM] W. C. Gorgas, "Sanitary Work on the Isthmus of Panama During the Last Three Years", Medical Record, 18 May 1907 (NLM collections, nlmuid-101648340-bk);
#   [GS] W. C. Gorgas, Sanitation in Panama (1915), chs. I-VII only (Project Gutenberg text via relay; the Panama chapters were NOT in the copy we could open); [NC] T. W. Martin, "Doctor William Crawford Gorgas of Alabama and the Panama Canal", Newcomen Society address, 1947 (NLM collections, nlmuid-2935038RX349-leaf);
#   [SU] P. S. Sutter, "'The First Mountain to Be Removed': Yellow Fever Control and the Construction of the Panama Canal", Environmental History 21(2), 2016 (NIH PMC8932943, wayback copy); [CDC] CDC Malaria history "The Panama Canal" (wayback copy);
#   [HK] E. Chaves-Carballo, "Death, disease, and discrimination during the construction of the Panama Canal (1904-1914)", Hektoen International, 2021; [SI] Smithsonian Institution Libraries, "Make the Dirt Fly!" bug-war page; [EB] EBSCO Research Starters "William Crawford Gorgas";
#   [AL] Encyclopedia of Alabama "William Crawford Gorgas"; [GL] GlobalSecurity.org "Panama Canal Sanitation 1903-1914" (wayback copy, text of an Army medical history); [NLM2] NLM nlmuid-2933044RX60 (Gorgas biographical sketch, OCR).
# FOOTAGE: placeholders k28_* (composites to be built later from Library of Congress / NARA / Duhem films on archive.org, PD mark; windows in footage_plan.md). NO film of the 1905 epidemic, of a patient, or of the 1905 mosquito crews with a date is in our set: EVERY clip is ILLUSTRATIVE and chipped.
C = lambda i, s, **k: (str(i), s, k)
G = lambda name, **k: ("g:" + name, 0, k)
CASE = "WAR MEDICINE · EP 28"
S = "<span style=\"color:#D63A2F\">{}</span>"
SRC_NC = "SOURCE: NEWCOMEN SOCIETY ADDRESS, 1947 (NLM COLLECTION)"
SRC_GM = "SOURCE: W. C. GORGAS, MEDICAL RECORD, 1907 (NLM)"
SRC_CDC = "SOURCE: CDC, MALARIA HISTORY: THE PANAMA CANAL"
SRC_HK = "SOURCE: HEKTOEN INTERNATIONAL, 2021"
SRC_SU = "SOURCE: P. S. SUTTER, ENVIRONMENTAL HISTORY, 2016 (NIH PMC)"

LINES = [
 # ---------------- COLD OPEN ----------------
 ("Panama, June, nineteen oh-five. Yellow fever is surging on the Isthmus, with sixty-two cases in a single month, by one physician's count. By one account, frightened men crowd the steamship offices to buy tickets home. By one account, before the month is out, the chief engineer of the American canal resigns. And in the months that follow, by several accounts, the men who run the project try to remove the doctor in charge of fighting the disease, a colonel who insists that yellow fever comes down to one small mosquito.",
  [C("k28_dig", 0.0)], dict(kind="punch")),
 ("His name is William Crawford Gorgas. If the commission is right, he is wasting the government's money. If he is right, the American canal may end the way the French one did. This is the story of the summer the Panama Canal nearly failed a second time, told from a National Library of Medicine collection, a Smithsonian exhibit, the CDC's own history pages, and Gorgas's own words. It is also a story about who the mosquito campaign was really for, and about what the sources do not agree on.",
  [G("stat", a="62 CASES", b="IN ONE MONTH · PANAMA, JUNE 1905 · ONE PHYSICIAN'S COUNT, QUOTED IN 1947 · 13 CASES IN ALL OF JULY-DECEMBER 1904", c=SRC_NC)], dict(kind="tense")),
 ("Panama, nineteen oh-five.",
  [G("title", kicker=CASE, title="PANAMA 1905", sub="YELLOW FEVER · THE CANAL · " + S.format("ONE COLONEL"), size=150)], dict(kind="drive", gap=2.0)),

 # ---------------- I. THE FRENCH ----------------
 ("First, the French.",
  [G("chapter", case="1881 – 1889", n="I", t="THE FRENCH")], dict(gap=1.0, kind="calm")),
 ("In eighteen eighty-one, a French company begins digging a canal across Panama. Gorgas later wrote that it kept about nineteen thousand laborers on the Isthmus, twenty-two hundred of them white, and that it failed after some seven years. By his count, about twelve hundred of its white employees died of yellow fever in a single hospital, Ancon, in those years, out of a force that never passed three thousand men. Estimates of all the deaths differ. One medical history gives twenty-two thousand for the French effort. A Smithsonian exhibit says as many as twenty thousand workers died across the French and American periods together.",
  [C("k28_dig", 36.3)], dict(kind="normal")),

 # ---------------- II. THE COLONEL ----------------
 ("Now, the colonel.",
  [G("chapter", case="1854 – 1901", n="II", t="THE COLONEL")], dict(gap=1.0, kind="calm")),
 ("William Crawford Gorgas is born in eighteen fifty-four, near Mobile, Alabama, the son of an Army officer, and becomes an Army doctor. In eighteen eighty-two he is posted to Fort Brown, Texas, where, by one account, he finds twenty-three hundred cases of yellow fever. He catches it himself. So does a young woman he treats there, the sister-in-law of the post commander. Both recover, and in eighteen eighty-five they marry. Survivors of yellow fever are immune for life, and years later Gorgas writes that being immune is why he asks to go to Havana.",
  [C("k28_people", 0.0)], dict(kind="normal", tag=("LIBRARY OF CONGRESS FILM, TITLED 'DR. WILLIAM GORGAS' (190?) · THEN LOC FILMS, PANAMA 1906 AND 1910", "THE LOC TITLES THE MAN 'DR. WILLIAM GORGAS' · THE OTHER SHOTS ARE ILLUSTRATIVE · NOT FORT BROWN OR HAVANA"))),
 ("But in Havana, he is wrong, and he says so. Like most doctors of his day, he first believes yellow fever is a filth disease, so the troops scrub the city. By his own account, Havana is cleaner than any city had ever been, and in nineteen hundred there are more cases than in several years. Then the Army's Reed Board, whose volunteers we met in an earlier episode, shows that a mosquito carries the disease. In February nineteen oh-one, Gorgas's department turns on the mosquito: it screens the sick, fumigates houses, covers or drains water. By his account, the last Havana case comes that September, with one exception since.",
  [C("k28_town", 0.0)], dict(kind="normal")),

 # ---------------- III. THE ISTHMUS ----------------
 ("Panama, nineteen oh-four.",
  [G("chapter", case="1904", n="III", t="THE ISTHMUS")], dict(gap=1.0, kind="calm")),
 ("In nineteen oh-four, the United States takes over the canal, and Gorgas, a colonel since nineteen oh-three, becomes its chief sanitary officer. He finds about forty thousand people in the canal strip, in two cities and twenty-two villages. Colon has no water supply and Panama City depends on stored rainwater, so nearly every house keeps barrels and tanks, and in that heat, he writes, mosquitoes breed all year. Thousands of newcomers who have never had yellow fever are about to arrive. He concludes that the canal will probably not be finished unless its workers are protected from it.",
  [C("k28_town", 44.8)], dict(kind="normal")),
 ("But the commission that runs the project is mostly in Washington, and by several accounts its chairman, Rear Admiral John Walker, cares most about economy and about avoiding any hint of graft. One history says Walker flatly tells Gorgas he is wrong: yellow fever, the admiral insists, comes from filth. Gorgas is allotted fifty thousand dollars for his first supplies. Years later he is quoted as saying that the admiral would take a requisition and put it in a drawer, where it could sit for an indefinite time.",
  [C("k28_people", 38.6)], dict(kind="tense")),

 # ---------------- IV. THE SUMMER OF 1905 ----------------
 ("The summer of nineteen oh-five.",
  [G("chapter", case="JUNE – SEPTEMBER 1905", n="IV", t="THE FLIGHT")], dict(gap=1.0, kind="calm")),
 ("From July through December of nineteen oh-four, only thirteen yellow fever cases appear. Then thousands of new workers who have never had the disease arrive, and it flares. By one physician's count, June of nineteen oh-five brings sixty-two cases in a month. At Ancon Hospital, where yellow fever cases are admitted, two hundred forty-six are recorded between mid-nineteen oh-four and the end of nineteen oh-six, and about a third of those patients die.",
  [C("k28_dig", 78.0)], dict(kind="normal")),
 ("One older account says that frightened men flock to the steamship offices, and that the exodus is more than ninety percent of the American force. We could not trace that figure to a count, so treat it as one writer's estimate. By the same account, the chief engineer, John Wallace, resigns on June twenty-fifth. And on July seventh, by another history, crews begin fumigating Panama City house by house, in a campaign that will last six weeks.",
  [C("k28_people", 75.0)], dict(kind="tense")),

 # ---------------- V. THE DECISION ----------------
 ("The decision.",
  [G("chapter", case="SPRING – SUMMER 1905", n="V", t="THE DECISION")], dict(gap=1.0, kind="calm")),
 ("In March, the Journal of the American Medical Association publishes the report of Dr. Charles Reed of Cincinnati, a former president of the association, who had inspected the Isthmus. It blames the commission for delays, and praises Gorgas. In April, President Roosevelt names a new commission, chaired by Theodore Shonts. But the pressure on Gorgas does not ease. By one account, Shonts and the governor of the Canal Zone ridicule the mosquito theory and say Gorgas must go. The new chief engineer, John Stevens, replies that if Gorgas is removed, he will not come back to the Isthmus.",
  [C("k28_people", 107.0)], dict(kind="normal")),
 ("A recommendation to remove Gorgas, one source says, reaches Secretary of War William Howard Taft, who agrees and sends it on to the president with the name of a possible successor. Roosevelt asks the dean of the Johns Hopkins medical school, William Welch, who answers that no one else is as well qualified. Then, by that account, Roosevelt asks his own physician, Alexander Lambert, who tells him that if he backs Gorgas against the mosquito, he gets his canal, and if he falls back on the old methods, he fails as the French did. Roosevelt orders the commission to support Gorgas.",
  [C("k28_people", 147.2)], dict(kind="drive")),
 ("Accounts differ on how it began. Another history says Roosevelt himself, after reading Dr. Reed's report, had decided to replace Gorgas, and changed course on the same kind of advice. A third says it was the new chairman who tried to remove him. All agree on the ending: the president backed Gorgas.",
  [G("doc", header="THREE ACCOUNTS OF THE ATTEMPT TO REMOVE GORGAS, 1905", title="WHO WANTED HIM GONE?", tsize=62, body="Newcomen address, 1947: the commission recommended removal; Taft forwarded it. Encyclopedia of Alabama: Roosevelt planned to replace him. EBSCO: the new chairman tried to get rid of him. All three: Roosevelt backed him.", source=SRC_NC)], dict(kind="slow")),

 # ---------------- VI. THE CAMPAIGN ----------------
 ("What the campaign was.",
  [G("chapter", case="1905", n="VI", t="THE CAMPAIGN")], dict(gap=1.0, kind="calm")),
 ("By Gorgas's own description, the towns are split into small districts, so an inspector can reach every house twice a week. Crews make water barrels and cisterns mosquito-proof, at public expense, and oil any water they cannot remove. Doctors must report every case of fever among newcomers. The sick are moved to screened wards, or their houses are screened, and then the house and its neighbors are fumigated. One account says that by November nineteen oh-five Gorgas has four thousand men, and has ordered ninety thousand dollars' worth of window-screen wire, though his whole budget had earlier been fifty thousand dollars a year.",
  [C("k28_san", 0.0)], dict(kind="drive")),
 ("Not everyone welcomes it. Residents get a few days' notice, must leave for hours, and return to houses that were filled with pyrethrum or sulphur smoke. Some floors are scorched. Some residents pretend to be sick, or hide the water jars the inspectors want emptied. One account says Stevens moves nearly his whole digging force onto municipal and sanitary work, and that by the end of September the epidemic, and the panic with it, are over.",
  [C("k28_dig", 108.1)], dict(kind="normal")),

 # ---------------- VII. THE LAST CASE ----------------
 ("So when did it end?",
  [G("chapter", case="THE RECORDS", n="VII", t="THE LAST CASE")], dict(gap=1.0, kind="calm")),
 ("A 1947 address tells a story from late September nineteen oh-five: Gorgas walks into a room at Ancon Hospital and tells the doctors that is the last case of yellow fever they will ever see. We could not trace it to a primary record. Gorgas's own nineteen oh-seven article says the disease stayed on the Isthmus until December nineteen oh-five, and that one more case came in May nineteen oh-six, in a man who was not a canal employee. A physician writing in twenty twenty-one gives December seventh, nineteen oh-six. A historian says only that by nineteen oh-six it was gone.",
  [G("timeline", kicker="PANAMA · WHEN WAS THE LAST YELLOW FEVER CASE? THE SOURCES DISAGREE", title="FOUR ANSWERS", events=[dict(y="SEP 1905", t="Anecdote in a 1947 address: 'the last case'"), dict(y="DEC 1905", t="Gorgas, 1907: disease on the Isthmus until then"), dict(y="MAY 1906", t="Gorgas, 1907: one case, not an employee"), dict(y="DEC 7 1906", t="Hektoen, 2021: last case recorded")], active=2, footer="DATES DIFFER BETWEEN SOURCES")], dict(kind="slow")),
 ("A critic, Gorgas wrote, called it luck, since Panama had gone years without yellow fever before. He answered that, with four times as many people at risk as the French ever had, there had now been fifteen months without a case among his employees, and that the same measures had ended the disease in Havana. No one can run history twice. This is evidence from timing and from Havana, not a controlled test. But it fits what the Reed Commission had confirmed: that a mosquito carries the virus.",
  [C("k28_town", 85.4)], dict(kind="normal")),

 # ---------------- VIII. WHO IT PROTECTED ----------------
 ("Who it protected.",
  [G("chapter", case="THE LIMITS", n="VIII", t="WHO IT PROTECTED")], dict(gap=1.0, kind="calm")),
 ("It is also fair to ask who the campaign was for. A history published through the National Library of Medicine argues that yellow fever control in Panama protected mainly a nonimmune outside workforce, because many people who grew up in Panama's cities were already immune. It says Gorgas repeatedly made clear the work was about protecting white Americans, keeping wages reasonable, and holding political support for the canal. Many Panamanians resisted. Inspectors emptied the household water jars they relied on in the dry season, and sulphur smoke could stain their belongings.",
  [C("k28_dig", 139.4)], dict(kind="normal")),
 ("The risks were not shared equally. White skilled workers were paid on a gold roll, and others on a silver roll at about half the wage, and sick wards were segregated. For the first half of nineteen oh-six, one medical history gives death rates of fifty-nine per thousand for non-white employees, against seventeen per thousand for white employees. It puts the deaths of the American period at fifty-six hundred nine, and its review of autopsies lists respiratory illness first, then malaria and accidents.",
  [G("stat", a="59 vs 17", b="DEATHS PER 1,000 EMPLOYEES, FIRST HALF OF 1906: NON-WHITE VS WHITE · 5,609 DEATHS IN THE AMERICAN PERIOD (ONE MEDICAL HISTORY) · GOLD ROLL AND SILVER ROLL PAY", c=SRC_HK)], dict(kind="slow")),

 # ---------------- IX. MALARIA ----------------
 ("The longer fight.",
  [G("chapter", case="1906 – 1913", n="IX", t="MALARIA")], dict(gap=1.0, kind="calm")),
 ("Malaria is a different mosquito and a harder fight. In nineteen oh-six, one history says, it affected about eighty-two percent of the workforce. A table in a nineteen forty-seven address puts the rate at eight hundred twenty-one cases per thousand employees in nineteen oh-six, and seventy-six per thousand in nineteen thirteen. The CDC's history says deaths from malaria among employees fell from eleven point five nine per thousand in November nineteen oh-six to one point two three in December nineteen oh-nine, and also says malaria was never eliminated.",
  [G("stat", a="821 → 76", b="MALARIA CASES PER 1,000 EMPLOYEES, 1906 → 1913 · TABLE IN A 1947 ADDRESS · 1906 = ABOUT 82% OF THE WORKFORCE PER HEKTOEN · MALARIA WAS CONTROLLED, NOT ELIMINATED", c=SRC_NC)], dict(kind="normal")),
 ("The crews drained pools, cut grass, oiled the water they could not drain, and screened buildings. Gorgas himself wrote that malaria stayed the main cause of sickness, even when the sick rate in hospitals fell below twenty per thousand in March nineteen oh-seven.",
  [C("k28_town", 121.7)], dict(kind="normal")),

 # ---------------- X. WHAT CAME AFTER ----------------
 ("What came after.",
  [G("chapter", case="1906 – 1920", n="X", t="WHAT CAME AFTER")], dict(gap=1.0, kind="calm")),
 ("In November nineteen oh-six, Roosevelt visits Panama and, by one history, praises Gorgas's work. Soon afterward Gorgas is made a member of the canal commission. In nineteen oh-seven, by most accounts, George Goethals takes over, and Gorgas answers to a chairman who presses him on cost. Goethals is reported to have told him that every mosquito killed cost ten dollars. Gorgas, the story goes, answered: but what if one of those ten-dollar mosquitoes were to bite you? The exchange is told as reported, not documented.",
  [C("k28_people", 188.5)], dict(kind="normal")),
 ("The canal opens in August nineteen fourteen. Gorgas, by then the Army's Surgeon General, is promoted to major general the next year. He dies in London in July nineteen twenty, at sixty-five. In his nineteen oh-seven article he wrote that he saw no reasonable doubt of a direct relation of cause and effect between the sanitary measures and the health of the Isthmus. Historians since have asked a question his article did not: who was protected, and who paid.",
  [G("doc", header="W. C. GORGAS, MEDICAL RECORD, MAY 18, 1907", title="CAUSE AND EFFECT", tsize=72, body="\"I think that there can be no reasonable doubt that there is a direct relation of cause and effect between the sanitary measures taken by our Government and the present health conditions on the Isthmus.\"", source=SRC_GM)], dict(kind="calm")),
 ("Next time on KEPT ALIVE: another true story of people holding back a deadly disease.",
  [C("k28_dig", 176.5)], dict(kind="calm")),
 ("This has been KEPT ALIVE: more stories from American medical history.",
  [C("k28_town", 140.6)], dict(kind="calm")),
 ("For education only. This is not medical advice. If you have a health concern, talk to a doctor.",
  [G("end", title="KEPT ALIVE", sub="FOR EDUCATION ONLY · NOT MEDICAL ADVICE")], dict(kind="calm")),
]
LINES = [l for l in LINES if l[0]]

# ---- pauses: relay QA needs narration >= 12 dB over the pauses -> music-only gaps of 1.9 s (as 014-027)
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
        for ow, o in ones.items():
            out.append((f"{cw} oh {ow}", f"{c}0{o}")); out.append((f"{cw} oh-{ow}", f"{c}0{o}"))
    out += [("nineteen hundred", "1900"), ("nineteen fourteen", "1914"), ("nineteen twenty", "1920"), ("twenty twenty-one", "2021")]
    return out
DISPLAY = _years() + [
 ("sixty-two cases", "62 cases"), ("thirteen yellow fever cases", "13 yellow fever cases"), ("two hundred forty-six", "246"), ("about a third", "about a third"),
 ("nineteen thousand laborers", "19,000 laborers"), ("twenty-two hundred", "2,200"), ("twelve hundred", "1,200"), ("three thousand men", "3,000 men"),
 ("twenty-two thousand", "22,000"), ("twenty thousand workers", "20,000 workers"), ("twenty-three hundred cases", "2,300 cases"), ("about forty thousand people", "about 40,000 people"),
 ("fifty thousand dollars", "$50,000"), ("ninety thousand dollars", "$90,000"), ("four thousand men", "4,000 men"), ("ten dollars", "$10"), ("ten-dollar", "$10"), ("fifty thousand", "50,000"),
 ("fifty-nine per thousand", "59 per 1,000"), ("seventeen per thousand", "17 per 1,000"), ("fifty-six hundred nine", "5,609"), ("eight hundred twenty-one cases per thousand", "821 cases per 1,000"),
 ("seventy-six per thousand", "76 per 1,000"), ("eleven point five nine per thousand", "11.59 per 1,000"), ("one point two three", "1.23"), ("twenty per thousand", "20 per 1,000"),
 ("eighty-two percent", "82 percent"), ("ninety percent", "90 percent"), ("ninety thousand", "90,000"), ("June twenty-fifth", "June 25"), ("July seventh", "July 7"), ("December seventh", "December 7"),
 ("one and a half", "1.5"), ("sixty-five", "65"), ("six weeks", "6 weeks"), ("fifteen months", "15 months"), ("four times", "4 times"), ("twice a week", "twice a week"), ("thirty-five", "35"),
]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
# hard terms (respell for TTS in tts_spec only if the voice mispronounces): Gorgas = "GOR-gus"; Ancon = "AN-kon"; Colon = "koh-LOHN" (city) ; Culebra = "koo-LAY-bra"; Magoon = "muh-GOON"; Shonts = "SHONTS"; Goethals = "GO-thulz"; Welch = "WELCH"; pyrethrum = "py-REE-thrum"; Wallace; Stevens; Lambert; Cincinnati; Reed Board; Mobile (the Alabama city = "moh-BEEL"); Isthmus = "IS-mus"; Aedes not spoken.

# ---- on-screen labels (per footage key). NONE of the clips shows the 1905 epidemic, a patient, or a dated 1905 mosquito crew.
_TAG = {
 "dig":    ("LIBRARY OF CONGRESS · DUHEM FILMS (PRELINGER ARCHIVES), PANAMA CANAL FILMS 1912-1927", "ILLUSTRATIVE · NOT THE 1905 EPIDEMIC · NOT THESE WORKERS · CANAL DIGGING, LATER YEARS"),
 "people": ("LIBRARY OF CONGRESS FILMS · PANAMA, 1906 AND 1910 · A 1927 CANAL FILM", "ILLUSTRATIVE · NOT THE EVENTS DESCRIBED · NOT THE COMMISSION"),
 "town":   ("LIBRARY OF CONGRESS AND NATIONAL ARCHIVES FILMS · PANAMA CANAL ZONE, 1919-1921", "ILLUSTRATIVE · NOT 1904 · NOT HAVANA · NOT THE PEOPLE DESCRIBED"),
 "san":    ("FROM A 1927 FILM, 'THE STORY OF THE PANAMA CANAL' (LIBRARY OF CONGRESS)", "ILLUSTRATIVE · MOSQUITO-CONTROL WORK AS SHOWN IN 1927 · NOT A DATED 1905 CREW"),
}
for _i, (_t, _s, _o) in enumerate(LINES):
    for _sh in _s:
        if _sh[0].startswith("k28_"):
            LINES[_i] = (_t, _s, dict(_o, tag=_o.get('tag') or _TAG[_sh[0][4:]])); break

# ---- moving background under cards (frozen-picture gate): spare tail of each composite, see footage_plan.md (offsets patched by plan_offsets.py apply)
_BGS = [("k28_dig", 185.5), ("k28_town", 148.1), ("k28_people", 224.0)]  # per-card spare offsets: base + 7.5 s * (use number of that composite)
_n = 0; _use = {}
def _bg(_c):
    _k = _use.get(_c, 0); _use[_c] = _k + 1
    return (_c, round(dict(_BGS)[_c] + 7.5 * _k, 1))   # a different spare offset for every card of one composite
for _i, (_t, _s, _o) in enumerate(LINES):
    _new = []
    for _sh in _s:
        if _sh[0].startswith("g:"):
            _c = "k28_town" if _sh[0] == "g:timeline" else _BGS[_n % len(_BGS)][0]
            if _sh[0] != "g:timeline": _n += 1
            _sh = (_sh[0], _sh[1], dict(_sh[2], bg=_bg(_c)))
        _new.append(_sh)
    LINES[_i] = (_t, _new, _o)

META = dict(
    case=CASE, label="KEPT ALIVE · WAR MEDICINE", title="Panama, 1905",
    hint="Gorgas, William Crawford Gorgas, Panama, Isthmus, Ancon, Colon, Panama City, Culebra, Isthmian Canal Commission, Walker, Wallace, Stevens, Shonts, Magoon, Goethals, Roosevelt, Taft, Welch, Lambert, Johns Hopkins, Reed, Cincinnati, Havana, Fort Brown, Texas, Mobile, Alabama, pyrethrum, sulphur, Library of Congress, Smithsonian, Surgeon General",
    imgs={},
    mute_nat=sorted({sh[0] for _l in LINES for sh in _l[1] if not sh[0].startswith(("g:", "img:"))}),
    training=[],
    credit=("Archival film (public domain, Library of Congress / U.S. National Archives / Duhem Motion Picture Co. via the Internet Archive): see description. Footage is illustrative and marked on screen; no film of the 1905 epidemic is shown. Sources of facts: W. C. Gorgas, Medical Record, 1907 (National Library of Medicine); Newcomen Society address, 1947 (NLM); P. S. Sutter, Environmental History, 2016 (NIH PMC); CDC malaria history; Hektoen International; Smithsonian Institution Libraries."
            r"\NAppearance of U.S. government visual information does not imply endorsement. KEPT ALIVE is an independent channel, not affiliated with any government agency."
            r"\NFor education only. This is not medical advice."),
)
