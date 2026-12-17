# KEPT ALIVE · WAR MEDICINE · EP 24 — OUTBREAK: Malaria in the WWII Pacific and the Cairns volunteers (Australia/New Guinea/Solomons 1942-44; named: Fairley, Mackerras, MacArthur, Russell, Cantlie)
# Each entry: (vo_text, shots, opts). shot: C(clip, start) | G(graphic, **opts). opts: gap, tag, kind (calm|punch|tense|slow|drive|question)
# SOURCES (all opened 2026-12-16, see sources.md claim -> page): [PMVI] Hoff (ed.), Preventive Medicine in World War II, Vol. VI, Communicable Diseases: Malaria (Office of the Surgeon General, U.S. Army, 1963; foreword by Lt. Gen. Heaton, ch. I by Paul F. Russell; NLM OCR copy);
#   [NAVMED] Military Malaria Control in the Field, NAVMED 142 (U.S. Navy, South Pacific, GPO 1944; NLM OCR copy); [MSMR] Military Health System, MSMR, "Post-infection symptoms in U.S. soldiers with malaria during the Second World War" (health.mil, 2026);
#   [ADB] Australian Dictionary of Biography, "Fairley, Sir Neil Hamilton"; [MJA] Prosser & Clark, Med J Aust 2011;194(8), "The war on malaria and Nora Heysen's documentation..."; [AWM-F] Australian War Memorial film record F07251 "Malaria research unit"; [AWM-B] AWM, "The War on Malaria" (2010).
# FOOTAGE: placeholders k24_* (composites built later from archive.org public-domain NARA/Navy/Army/PHS film, see footage_plan.md). EVERY clip is ILLUSTRATIVE and labelled: no film of Cairns, of the volunteers or of the Australian units exists in the set. No patients, wounds, blood or faces of the ill on screen.
# ---- CLIP PLAN (clip id -> intended visual; full windows in footage_plan.md) ----
# k24_lab    : Malaria1944 (U.S. Public Health Service, 1944; pond edges, mosquito macro, ditching and spraying; US South)      -> '1944 U.S. PUBLIC HEALTH SERVICE FILM · ILLUSTRATIVE · NOT THE PACIFIC'
# k24_news   : gov.archives.arc.38935 + gov.archives.arc.38929 (United News 1942-43, New Guinea) + ADC-164 (New Georgia jungle 1943) -> 'UNITED NEWS / ARMY FILM, 1942-43 · NEW GUINEA / SOLOMONS · ILLUSTRATIVE'
# k24_base   : NPC-1210a + NPC-1840 + NPC-4222 + BPR-1130 (Navy/Marine films: Munda and Segi Point 1943, Henderson Field Dec 1942)  -> 'U.S. NAVY FILM · SOLOMON ISLANDS, 1942-43 · ILLUSTRATIVE'
# k24_home   : HealthEducationAgainstMalaria (U.S. Public Health Service, 1944; spraying a pond, public meetings)                 -> '1944 U.S. PUBLIC HEALTH SERVICE FILM · UNITED STATES · NOT THE PACIFIC'
# k24_later  : gov.archives.arc.657291 'Malaria Prevention' (U.S. Army, 1967; patrols in jungle, no patients)                      -> '1967 U.S. ARMY FILM · NOT WWII'
C = lambda i, s, **k: (str(i), s, k)
G = lambda name, **k: ("g:" + name, 0, k)
CASE = "WAR MEDICINE · EP 24"
S = "<span style=\"color:#D63A2F\">{}</span>"
SRC_ADB = "SOURCE: AUSTRALIAN DICTIONARY OF BIOGRAPHY"
SRC_AWM = "SOURCE: AUSTRALIAN WAR MEMORIAL"
SRC_PMVI = "SOURCE: U.S. ARMY, PREVENTIVE MEDICINE IN WWII, VOL. VI"
SRC_MSMR = "SOURCE: MILITARY HEALTH SYSTEM, MSMR, 2026"

LINES = [
 # ---------------- COLD OPEN ----------------
 ("Cairns, Queensland, Australia, nineteen forty-three. Neil Hamilton Fairley, an Australian Army doctor, asks soldiers for a favor. Let infected mosquitoes bite you, so that doctors can learn whether a daily tablet could hold off malaria in a war. He explains the dangers first. About seven hundred men, the Australian War Memorial says, pass through his unit in two years.",
  [C("k24_lab", 0.0)], dict(kind="punch", tag=("1944 U.S. PUBLIC HEALTH SERVICE FILM · UNITED STATES", "ILLUSTRATIVE · NOT CAIRNS, NOT AUSTRALIA"))),
 ("The Dictionary of Biography gives the numbers. In the Papuan campaign, the Australian army's malaria rate had been as high as two thousand four hundred ninety-six per thousand per year, an annual rate. By December nineteen forty-three it was seven hundred forty. By November nineteen forty-four, twenty-six. This is the story of a daily tablet, an order about who was responsible, and the numbers that fell alongside them.",
  [G("stat", a="2,496 → 26", b="AUSTRALIAN ARMY MALARIA RATE, PER 1,000 PER YEAR (ANNUAL RATE): PAPUAN CAMPAIGN → NOVEMBER 1944 (740 IN DECEMBER 1943)", c=SRC_ADB)], dict(kind="tense")),
 ("But first, how bad it got. It begins with a general's arithmetic.",
  [G("title", kicker=CASE, title="THE CAIRNS VOLUNTEERS", sub="MALARIA IN THE " + S.format("PACIFIC") + " WAR", size=150)], dict(kind="drive", gap=2.0)),

 # ---------------- I. THE ARITHMETIC ----------------
 ("First, the arithmetic.",
  [G("chapter", case="MAY 1943", n="I", t="THE THIRD DIVISION")], dict(gap=1.0, kind="calm")),
 ("May nineteen forty-three. General Douglas MacArthur tells Dr. Paul F. Russell, a malaria expert who later writes the opening chapter of the Army's official history: Doctor, this will be a long war if for every division I have facing the enemy, I must count on a second division in hospital with malaria, and a third division convalescing. The Army's history prints Russell's recollection of the quote. Military planners estimated that keeping one division in contact with the enemy took at least three, maybe five, because of malaria.",
  [C("k24_news", 0.0)], dict(kind="normal")),
 ("The numbers behind that worry are huge. In the first six months of nineteen forty-two, one thousand one hundred eighty-four malaria cases are recorded among six thousand five hundred Australians at Port Moresby, in New Guinea. The U.S. Army's history lists rates among U.S. forces that reached four thousand per thousand at Milne Bay in late nineteen forty-two, and twenty-seven hundred per thousand on the island of Efate, in the second month of occupation.",
  [G("stat", a="4,000 PER 1,000", b="U.S. ARMY HISTORY: MALARIA RATE AT MILNE BAY, NEW GUINEA, LATE 1942 · 2,700 PER 1,000 ON EFATE IN THE SECOND MONTH OF OCCUPATION", c=SRC_PMVI)], dict(kind="drive")),
 ("In Papua, the Medical Journal of Australia says, an epidemic breaks out by November nineteen forty-two. The weekly rate climbs from thirty-three men per thousand to eighty-two per thousand by December. Irregular supplies of quinine are part of the reason. Port Moresby had looked like a dry coast, so at first the danger was underestimated.",
  [C("k24_news", 31.22)], dict(kind="tense")),
 ("By June nineteen forty-three, the Australian War Memorial says, an estimated twenty-five thousand Australians in Papua and New Guinea have caught malaria. In nineteen forty-three alone, a military health journal reports, over one hundred thousand malaria cases are recorded among U.S. forces in the South and Southwest Pacific. Deaths were very low. The problem was bodies that could not fight.",
  [C("k24_news", 52.48)], dict(kind="normal")),
 ("On Guadalcanal, three field hospitals of the Americal Division count their patients from November nineteen forty-two to February nineteen forty-three. Malaria is about half of all the disease cases. A Navy manual from the South Pacific adds a number from earlier, on Bataan. It estimates that eighty-five percent of American forces there had become infected.",
  [C("k24_base", 0.0)], dict(kind="normal")),
 ("And the Army's own history admits that some of it was man-made. On Guadalcanal, the Navy manual says, over half of the malaria mosquito breeding in the rainy season took place in pools that people made: truck ruts, blocked streams, borrow pits, abandoned foxholes and bomb craters.",
  [C("k24_base", 21.5)], dict(kind="slow")),

 # ---------------- II. NO QUININE ----------------
 ("Next, the missing drug.",
  [G("chapter", case="1942 – 1943", n="II", t="NO QUININE")], dict(gap=1.0, kind="calm")),
 ("Quinine was the old remedy. February nineteen forty-two, Fairley is in Java, and manages to buy a hundred and twenty tons of it. It is loaded onto two ships. Neither reaches Australia. Fairley himself escapes on one of the last ships to get through. The U.S. Army history says the Allies were cut off from Indonesia, the main source of quinine.",
  [C("k24_news", 77.14)], dict(kind="tense")),
 ("Early in nineteen forty-three, the Dictionary says, MacArthur sets up a combined committee on tropical medicine, hygiene and sanitation, at Fairley's urging, with Fairley as its chairman. The same general who worries about a third division had earlier that year listened to the doctor who might shrink it.",
  [C("k24_news", 99.12)], dict(kind="normal")),
 ("So Fairley travels to London and Washington, to press for a second drug, atebrin, also called Atabrine, which the Army history says German chemists had developed. Allied chemists solved its manufacture, and it was soon in large production. But there was, the Army history says, some confusion about whether it could be used to prevent malaria, instead of treating it. Until the experiments in Australia.",
  [C("k24_lab", 24.04)], dict(kind="normal")),

 # ---------------- III. CAIRNS ----------------
 ("Then, Cairns.",
  [G("chapter", case="JUNE 1943", n="III", t="CAIRNS")], dict(gap=1.0, kind="calm")),
 ("The twenty-third of June, nineteen forty-three. The Australian War Memorial's record says an experimental group for research into malaria is set up at the Fifth Australian Camp Hospital in Cairns. Its name is the Land Headquarters Medical Research Unit. Its single goal, the Dictionary says, is to study how malaria works and how to prevent it with drugs, using human volunteers.",
  [C("k24_lab", 49.74)], dict(kind="normal", tag=("1944 U.S. PUBLIC HEALTH SERVICE FILM · UNITED STATES", "ILLUSTRATIVE · NOT CAIRNS, NOT AUSTRALIA"))),
 ("The Dictionary names Fairley as the unit's director. The Medical Journal of Australia says the first experiments were directed by its entomologist, Major Josephine Mackerras. Mosquito pupae are collected in New Guinea and flown to Cairns, where they grow up in special laboratories. Soldiers who carry the parasite are exposed to the adult mosquitoes. Then the mosquitoes are used to infect healthy volunteers from across Australia, while they take the drug.",
  [C("k24_lab", 73.64)], dict(kind="normal", tag=("1944 U.S. PUBLIC HEALTH SERVICE FILM · UNITED STATES", "ILLUSTRATIVE · NOT CAIRNS, NOT AUSTRALIA"))),
 ("Then the drug is tested where it matters. Long marches with full equipment. Extremes of heat and cold. Little food and water, and no sleep. The Dictionary says the findings have never been challenged. The Dictionary counts several hundred volunteers infected from nineteen forty-three to nineteen forty-five, and none died. Counts differ by source.",
  [C("k24_news", 116.74)], dict(kind="drive", tag=("ARMY FILM, NEW GEORGIA JUNGLE, 1943", "ILLUSTRATIVE · NOT THE AUSTRALIAN TRIALS"))),
 ("What did they find? Fairley reports it in June nineteen forty-four. In the trials, a daily tablet of atebrin, taken without fail, held off the vivax form of the disease, and cleared the falciparum form. The Dictionary says this was true even on long, exhausting marches. But the journal adds a warning from the same conference. When the tablets stopped, the vivax malaria came back.",
  [G("stat", a="1 TABLET A DAY", b="AS REPORTED BY FAIRLEY, JUNE 1944: IN THE TRIALS, DAILY ATEBRIN HELD OFF VIVAX MALARIA AND CLEARED FALCIPARUM MALARIA · VIVAX RETURNED WHEN TREATMENT STOPPED · HISTORY, NOT ADVICE", c=SRC_ADB + " · MJA 2011")], dict(kind="drive")),
 ("The sources I read name Fairley and Mackerras. They do not name the volunteers. Another source, the artist Nora Heysen, painted portraits of some of them, because their courage impressed her. The Medical Journal of Australia says the trials ran six weeks.",
  [C("k24_lab", 100.5)], dict(kind="slow", tag=("1944 U.S. PUBLIC HEALTH SERVICE FILM · UNITED STATES", "ILLUSTRATIVE · NOT CAIRNS, NOT THE VOLUNTEERS"))),

 # ---------------- IV. THE ORDER ----------------
 ("Now, the order.",
  [G("chapter", case="1943 – 1944", n="IV", t="WHO IS RESPONSIBLE")], dict(gap=1.0, kind="calm")),
 ("Knowing the drug works is not enough. A soldier has to take it, every day. The Australian army's answer, the Dictionary says, is an order. The proper dose must be taken regularly, and the responsibility belongs to the unit commander, not to the medical officer.",
  [C("k24_news", 139.9)], dict(kind="normal")),
 ("The U.S. Army history quotes a British account of one commander. You doctors think you can prevent malaria, but you can't, he said. I can, and I'm going to. That declaration, the history says, was a vital turning point. And it quotes Sir Neil Cantlie, the British Army's director general of medical services, on the change. For the first time, a combat officer could be considered unfit to command because his men had been made ineffective by disease.",
  [C("k24_base", 39.42)], dict(kind="normal")),
 ("Not everyone was ready to rely on tablets alone. At that same conference in June nineteen forty-four, the journal says, Major James English of the First Australian Corps reported that field malariologists worried about total reliance on atebrin. Supplies on a battlefield are irregular, and tests had shown the vivax form returned when treatment stopped.",
  [C("k24_home", 0.0)], dict(kind="normal", tag=("1944 U.S. PUBLIC HEALTH SERVICE FILM · UNITED STATES", "ILLUSTRATIVE · NOT THE PACIFIC"))),
 ("The Dictionary calls the results dramatic, and the rates fell alongside the order. From two thousand four hundred ninety-six per thousand, down to seven hundred forty in December nineteen forty-three. Down to twenty-six in November nineteen forty-four. And Lord Louis Mountbatten, the supreme allied commander in Southeast Asia, adopts the Australian orders, with similar results. The Dictionary calls the control of malaria a turning point in the war in Burma and the islands.",
  [G("timeline", kicker="AUSTRALIAN ARMY · MALARIA PER 1,000 MEN PER YEAR", title="THE ORDER AND THE RATE", events=[dict(y="PAPUA", t="Papuan campaign peak: 2,496 a year"), dict(y="JUN 1943", t="Cairns research unit set up"), dict(y="DEC 1943", t="Rate: 740"), dict(y="JUN 1944", t="Fairley reports the results"), dict(y="NOV 1944", t="Rate: 26")], active=4, footer=SRC_ADB)], dict(kind="drive")),

 # ---------------- V. THE AMERICANS ----------------
 ("And the Americans.",
  [G("chapter", case="1943 – 1945", n="V", t="THE AMERICAN ARMY")], dict(gap=1.0, kind="calm")),
 ("On September twenty-first, nineteen forty-three, the U.S. War Department orders an anti-malaria detail in every company-size unit. At least two enlisted men, one of them a noncommissioned officer, trained to mend nets and screens, oil puddles, ditch, and kill mosquitoes by hand and spray. The Army history says the commander's responsibility was repeated in the same order.",
  [C("k24_home", 21.16)], dict(kind="normal")),
 ("By the end of the war, one hundred fifty-nine malaria control units and sixty-eight survey units had served overseas, the history says. About three hundred fifty officers and twenty-five hundred enlisted men were assigned to malaria control. It says malaria rates dropped dramatically after their peak in nineteen forty-three, and in most theaters the drop paralleled the growth of that organization.",
  [G("stat", a="159 + 68", b="U.S. ARMY MALARIA CONTROL UNITS AND SURVEY UNITS SERVED OVERSEAS · ABOUT 350 OFFICERS AND 2,500 ENLISTED MEN · RATES FELL AFTER THE 1943 PEAK", c=SRC_PMVI)], dict(kind="drive")),
 ("Two new weapons help. The Army's surgeon general writes that DDT was produced in large quantities and used in all theaters with outstanding success. And the Army Air Forces provided planes and crews to spray large areas of ground. Dr. Russell writes that the greatest advances of the war in the study of malaria were the synthetic drugs and the long-lasting insecticides.",
  [C("k24_lab", 117.34)], dict(kind="normal", tag=("1944 U.S. PUBLIC HEALTH SERVICE FILM · UNITED STATES", "ILLUSTRATIVE · NOT THE PACIFIC · NOT THE ARMY"))),
 ("The Navy manual for officers in the South Pacific sums up the defense in two words: malaria discipline. In active jungle combat, it says, there are no mosquito control programs. Then prevention is a matter of how well each officer knows what he can do to protect his men, and how well each man uses his clothes, his repellent and his spray.",
  [C("k24_home", 44.68)], dict(kind="normal")),
 ("Still, the cost was enormous. The Army's surgeon general writes, in the foreword to the official history, that malaria alone caused five hundred thousand Army hospital admissions in World War Two. And in nineteen forty-three, military health historians count more than thirty-three hundred malaria evacuations to the United States from the South Pacific alone.",
  [G("stat", a="500,000", b="HOSPITAL ADMISSIONS FOR MALARIA IN THE U.S. ARMY IN WORLD WAR II · THE ARMY HISTORY'S FOREWORD", c=SRC_PMVI)], dict(kind="drive")),

 # ---------------- VI. WHAT IT LEFT ----------------
 ("Last, what it left.",
  [G("chapter", case="THE COST", n="VI", t="WHAT IT LEFT")], dict(gap=1.0, kind="calm")),
 ("The tablets did not end malaria. The vivax form could relapse, even months after a soldier left the jungle, and the military health journal says many men at Guadalcanal and New Guinea had more than ten relapses. Divisions pulled out of the Solomons or New Guinea were of little use for at least six months. The hard part was not treating the sick. It was getting them back.",
  [C("k24_base", 66.14)], dict(kind="slow")),
 ("The Cairns tests were not the last word, either. The Medical Journal of Australia reports an outbreak among Australians at Aitape and Wewak, and calls its investigation one of the first studies of drug resistance in humans. By the end of the war the Australian antimalarial units were disbanded, and DDT and new drugs had changed malaria control.",
  [C("k24_news", 157.12)], dict(kind="normal")),
 ("The Army history ends on a warning. Effective malaria control, it says, will fail unless commanders at every level are malaria conscious. And it adds that memory is a sieve: the lessons of one war are rarely remembered in the next. A military health journal warned in two thousand twenty-six that future medical officers could face situations like the South Pacific in nineteen forty-three.",
  [C("k24_later", 0.0)], dict(kind="normal")),
 ("Neil Fairley lived until nineteen sixty-six. A memorial stone to the work of the Cairns unit was unveiled in nineteen seventy-two, near the site of the wartime laboratories. In nineteen sixty-eight, two Royal Colleges of Physicians created a medal in his name. As for the volunteers, they did something simple. They went first.",
  [C("k24_later", 23.3)], dict(kind="calm")),
 ("Next time on KEPT ALIVE: the Navy's answer at sea, the hospital ship.",
  [C("k24_base", 89.42)], dict(kind="calm")),
 ("This has been KEPT ALIVE: more stories from Army medical history.",
  [C("k24_news", 178.26)], dict(kind="calm")),
 ("For education only. This is not medical advice. If you have a health concern, talk to a doctor.",
  [G("end", title="KEPT ALIVE", sub="FOR EDUCATION ONLY · NOT MEDICAL ADVICE")], dict(kind="calm")),
]
# lines with empty text are on-screen cards only: drop them from the voice spec
LINES = [l for l in LINES if l[0]]

# ---- pauses: relay QA needs narration >= 12 dB over the pauses -> music-only gaps of 1.9 s (as 014-023)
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
 ("two thousand four hundred ninety-six", "2,496"), ("one thousand one hundred eighty-four", "1,184"), ("six thousand five hundred", "6,500"), ("four thousand per thousand", "4,000 per 1,000"),
 ("twenty-seven hundred per thousand", "2,700 per 1,000"), ("twenty-five thousand", "25,000"), ("over one hundred thousand", "over 100,000"), ("five hundred thousand", "500,000"),
 ("more than thirty-three hundred", "more than 3,300"), ("one hundred fifty-nine", "159"), ("sixty-eight survey", "68 survey"), ("three hundred fifty officers", "350 officers"), ("twenty-five hundred enlisted", "2,500 enlisted"),
 ("seven hundred forty", "740"), ("about seven hundred", "about 700"), ("a hundred and twenty tons", "120 tons"), ("eighty-five percent", "85 percent"), ("per thousand", "per 1,000"),
 ("twenty-six", "26"), ("thirty-three men", "33 men"), ("eighty-two per", "82 per"), ("First Australian Corps", "1st Australian Corps"), ("thirty-three hundred", "3,300"), ("twenty-third", "23rd"), ("twenty-first", "21st"), ("Fifth Australian", "5th Australian"), ("six weeks", "6 weeks"), ("six months", "6 months"), ("more than ten relapses", "more than 10 relapses"),
]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
# hard terms: Cairns = "KANZ" (one syllable, rhymes with fans); Papua = "PAP-oo-uh"; Milne Bay = "MILN bay"; Efate = "eh-FAH-tay"; Guadalcanal = "gwah-dul-kuh-NAL"; Mackerras = "muh-KAIR-us"; Fairley = "FAIR-lee"; atebrin = "AT-uh-brin"; Atabrine = "AT-uh-breen"; Plasmodium; vivax = "VY-vax"; falciparum = "fal-SIP-uh-rum"; Cantlie = "KANT-lee"; Aitape = "eye-TAH-pay"; Wewak = "WEH-wak"; Mountbatten; Heysen = "HY-sun"; Americal = "uh-MAIR-ih-kul"

# ---- on-screen labels (per footage id). All footage is illustrative: no film of Cairns, the volunteers or Australian units is claimed.
_TAG = {
 "lab": ("1944 U.S. PUBLIC HEALTH SERVICE FILM · UNITED STATES", "ILLUSTRATIVE · NOT THE PACIFIC"),
 "news": ("UNITED NEWS / ARMY FILM, 1942-43 · NEW GUINEA / SOLOMONS", "ILLUSTRATIVE · NOT THE EVENT NAMED"),
 "base": ("U.S. NAVY / MARINE FILM · SOLOMON ISLANDS, 1942-43", "ILLUSTRATIVE · NOT THE EVENT NAMED"),
 "home": ("1944 U.S. PUBLIC HEALTH SERVICE FILM · UNITED STATES", "ILLUSTRATIVE · NOT THE PACIFIC, NOT THE ARMY"),
 "later": ("1967 U.S. ARMY FILM · NOT WWII", "ILLUSTRATIVE · TRAINING FILM, VIETNAM ERA"),
}
for _i, (_t, _s, _o) in enumerate(LINES):
    for _sh in _s:
        if _sh[0].startswith("k24_"):
            LINES[_i] = (_t, _s, dict(_o, tag=_o.get('tag') or _TAG[_sh[0][4:]])); break

# ---- moving background under cards (frozen-picture gate)
_BGS = [("k24_news", 185.0), ("k24_base", 97.5), ("k24_lab", 141.0), ("k24_home", 66.0), ("k24_news", 191.0), ("k24_base", 104.0), ("k24_lab", 147.0), ("k24_news", 197.0), ("k24_base", 111.0), ("k24_home", 74.0), ("k24_home", 82.0), ("k24_news", 203.0), ("k24_base", 118.0), ("k24_home", 90.0)]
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
    case=CASE, label="KEPT ALIVE · WAR MEDICINE", title="The Cairns Volunteers",
    hint="Cairns, Papua, Milne Bay, Efate, Guadalcanal, Bataan, Port Moresby, Aitape, Wewak, Neil Hamilton Fairley, Josephine Mackerras, Paul F. Russell, MacArthur, Cantlie, Mountbatten, Nora Heysen, Americal, atebrin, Atabrine, quinine, Plasmodium, vivax, falciparum, DDT",
    imgs={},
    mute_nat=sorted({sh[0] for _l in LINES for sh in _l[1] if not sh[0].startswith(("g:", "img:"))}),
    training=[],
    credit=("Archival film (public domain, U.S. National Archives / U.S. Navy / U.S. Army / U.S. Public Health Service / United News via the Internet Archive): see description. Footage is illustrative and marked on screen; no film of Cairns or of the volunteers is shown. Sources of facts: Australian Dictionary of Biography; Australian War Memorial; Medical Journal of Australia (2011); U.S. Army, Preventive Medicine in World War II, Vol. VI (1963); U.S. Navy, NAVMED 142 (1944); Military Health System MSMR (2026)."
            r"\NAppearance of U.S. government visual information does not imply endorsement. KEPT ALIVE is an independent channel, not affiliated with any government agency."
            r"\NFor education only. This is not medical advice."),
)
