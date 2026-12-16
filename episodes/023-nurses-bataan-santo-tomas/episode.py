# KEPT ALIVE · WAR MEDICINE · EP 23 — THE SAVE: The nurses of Bataan and Corregidor (Philippines 1941-45; Los Baños rescue 23 Feb 1945; named: Nash, Cobb, Bernatitus, Nesbit, Davison, Hennessey)
# Each entry: (vo_text, shots, opts). shot: C(clip, start) | G(graphic, **opts). opts: gap, tag, kind (calm|punch|tense|slow|drive|question)
# SOURCES (all opened 2026-12-14, see sources.md claim -> page): [NHHC-LB] Naval History and Heritage Command, "Navy Nurses Behind Enemy Lines in the Philippines"; [NWWII] National WWII Museum, "Nurse POWs: Angels of Bataan and Corregidor";
#   [CMH] Bellafaire, "The Army Nurse Corps" (U.S. Army Center of Military History, 1993; hyperwar copy; army.mil 233877 repeats it); [PAR] Manning, "The Angels of Mercy: The Army Nurse Corps on Bataan and Corregidor", Parameters 22 (1992); [MORTON] Morton, The Fall of the Philippines, ch. "The Last 27 Days" (CMH; corregidor.org mirror);
#   [USNI] Parker, "Thirteen Women in a Submarine", Proceedings, July 1950; [NHHC-B] NHHC biography of Capt. Ann Bernatitus; [AFMS-H] Air Force Medical Service History Office, "40 Years Ago: Last Nurse Survivor of Bataan Still on Active Duty Retires".
# FOOTAGE: placeholders k23_* (composites built later from archive.org public-domain NARA / Navy / Army film, see footage_plan.md). EVERY clip is ILLUSTRATIVE and labelled (1945 film never stands in for 1941-42). No patients, litters, wounds or blood on screen; no close-ups of infants.
# ---- CLIP PLAN (clip id -> intended visual; full windows in footage_plan.md) ----
# k23_losbanos : CS-3274 "Rescue: Allied Prisoners, Los Banos" (U.S. Army Air Forces 'Combat Subjects' film; = the Feb 1945 raid itself, its aftermath: amphibious tractors, trucks, freed internees in wide shots)     -> 'U.S. ARMY AIR FORCES FILM OF THE LOS BAÑOS RESCUE, FEB 1945'
# k23_honolulu : NARA 78607 "Ex-POW nurses interviewed in Honolulu" 1945 colour (nurses at a beauty parlour, seated group; faces of ex-prisoners, healthy)                                                   -> 'U.S. NAVY FILM · EX-POW NURSES, HONOLULU, 1945'
# k23_corr45   : NPC-11138 + NPC-8609 + ADC-3352 + ADC-1916b Corregidor Feb-Apr 1945 (ships, coast, paratroopers dropping, flag raising)                                                                    -> 'CORREGIDOR, FEB-APRIL 1945 · NOT 1942'
# k23_manila   : ARC-39051 + ARC-39055(pd-zero) + ARC-39048? Manila Jan-Mar 1945 (streets, ruins) and Universal newsreel Santo Tomas liberation (optional; older PD tag)                                      -> 'MANILA, 1945 NEWSREEL · NOT 1941-42'
# k23_camp     : ADC-3491b "Show for Internees, Santo Tomas" 23 Feb 1945 (stage, crowd, band) + BPR-1083 "Interviewing Philippine Internees" 1945 (wide crowd/tent exteriors only)                        -> 'SANTO TOMAS / MANILA, 1945 FILM · ILLUSTRATIVE'
# k23_sea      : ARC-38909 (United News, May-June 1942: U.S. Navy launch, Navy nurses in white summer uniforms 'NOT PHILIPPINES') + NPC-7719 Fort Drum 1945 exteriors                                       -> 'UNITED NEWS, JUNE 1942 · NOT THE PHILIPPINES'
C = lambda i, s, **k: (str(i), s, k)
G = lambda name, **k: ("g:" + name, 0, k)
CASE = "WAR MEDICINE · EP 23"
S = "<span style=\"color:#D63A2F\">{}</span>"
SRC_NHHC = "SOURCE: U.S. NAVY, NAVAL HISTORY AND HERITAGE COMMAND"
SRC_NW = "SOURCE: THE NATIONAL WWII MUSEUM"
SRC_PAR = "SOURCE: MANNING, PARAMETERS (U.S. ARMY WAR COLLEGE), 1992"
SRC_CMH = "SOURCE: U.S. ARMY CENTER OF MILITARY HISTORY, THE ARMY NURSE CORPS"

LINES = [
 # ---------------- COLD OPEN ----------------
 ("February twenty-third, nineteen forty-five. Los Baños, a prison camp on the island of Luzon, in the Philippines, deep behind Japanese lines. Around seven in the morning, American paratroopers drop on the camp. Navy nurse Margaret Nash hears gunfire and explosions, and does not realize it is a rescue. When she sees a paratrooper land, she runs to him and asks one question. Do you have any food?",
  [C("k23_losbanos", 1.2)], dict(kind="punch")),
 ("Her chief nurse, Lieutenant Commander Laura Cobb, tells two of the nurses to look after the camp's two newborn girls. Protect the babies with all your life. The group travels to a beach two miles away. There, Japanese gunners open fire, and Nash lies down on the sand over the baby in her care, a girl just three days old. The National WWII Museum counts seventy-seven American military nurses taken prisoner in the Philippines, and says that all seventy-seven survived.",
  [C("k23_losbanos", 24.95)], dict(kind="tense")),
 ("By that morning, the eleven Navy nurses at Los Baños had been prisoners for more than three years. Through all of it, they kept working as nurses. This is their story, and the story of the Army nurses captured with them. How did they live? It begins on the first morning of the war, in a hospital that ran out of floor.",
  [G("title", kicker=CASE, title="THE SAVE", sub="THE NURSES OF " + S.format("BATAAN") + " AND CORREGIDOR", size=190)], dict(kind="drive", gap=2.0)),

 # ---------------- I. THE FIRST DAY ----------------
 ("First, the first day of the war.",
  [G("chapter", case="DECEMBER 1941", n="I", t="THE FIRST DAY")], dict(gap=1.0, kind="calm")),
 ("December eighth, nineteen forty-one. Japanese bombers hit the American bases near Manila. At the Navy hospital at Cañacao, the wounded arrive within hours. The hospital runs out of beds, then cots, then floor space, and patients are laid out on the lawns. When the raids come closer, nurses and orderlies carry as many as they can down to the basements. The next day, the staff moves the patients again, to the Army's Sternberg Hospital, in Manila.",
  [C("k23_manila", 0.0)], dict(kind="normal")),
 ("At Sternberg Hospital, First Lieutenant Josie Nesbit is the acting chief nurse. The Army has about a hundred military nurses in the Manila area. At the end of December, American troops give up Manila. General Douglas MacArthur declares it an open city, and the Army's history says he orders the nurses to Corregidor. The eleven Navy nurses never receive orders to evacuate. They stay with their patients, and in January the Japanese Army marches in.",
  [C("k23_manila", 28.08)], dict(kind="normal")),

 # ---------------- II. BATAAN ----------------
 ("Then, Bataan.",
  [G("chapter", case="DECEMBER 1941 – APRIL 1942", n="II", t="BATAAN")], dict(gap=1.0, kind="calm")),
 ("From Corregidor, forty-five American nurses go to the Bataan Peninsula to open two emergency hospitals. On Christmas Eve, twenty-four Army nurses and one Navy nurse, Lieutenant Ann Bernatitus, reach Hospital Number One, near Limay, along with twenty-five Filipino nurses. Next day, twenty more Army nurses go to Hospital Number Two, near Lamao. Number Two is mostly open air, spread over three acres of jungle, under a roof of trees.",
  [C("k23_corr45", 0.0)], dict(kind="normal", tag=("CORREGIDOR / MANILA BAY, 1945 FILM · ARCHIVAL", "ILLUSTRATIVE · NOT BATAAN, NOT 1941-42"))),
 ("The patients keep coming. By the end of February, the Parameters article says, each hospital holds nearly three thousand. By the first of March, malaria alone is bringing in five hundred or more admissions a day. The Army's own history says that more than twelve hundred battle casualties needing major surgery reach Hospital Number One in a single month.",
  [G("stat", a="NEARLY 3,000 EACH", b="PATIENTS IN EACH OF BATAAN'S TWO FIELD HOSPITALS BY THE END OF FEBRUARY 1942 · MALARIA ADMISSIONS REACHED 500 OR MORE A DAY BY MARCH 1", c=SRC_PAR)], dict(kind="drive")),
 ("The counts for the end of March differ by source. One Army summary says hospitals built for about a thousand patients held more than five thousand each. Parameters says seven thousand patients in all, plus four thousand more in a provisional hospital. Supplies shrink while the numbers rise. Malaria and dysentery spread among patients who are already weak.",
  [C("k23_corr45", 27.86)], dict(kind="normal")),
 ("On March thirtieth, Parameters says, Japanese aircraft bomb Hospital Number One. The Army's summary dates it March twenty-ninth, and says more than a hundred patients were killed or wounded. Japan later claimed it was an accident. The nurses carry on.",
  [C("k23_corr45", 50.0)], dict(kind="tense")),
 ("As Bataan collapses, Parameters says, an officer tells Josie Nesbit that only the American nurses are being evacuated from Hospital Number One. She answers that if the Filipino nurses stay, she stays too. In the end, American and Filipino nurses leave together, on a bus to Mariveles.",
  [C("k23_corr45", 65.52)], dict(kind="normal")),

 # ---------------- III. CORREGIDOR ----------------
 ("Then, Corregidor.",
  [G("chapter", case="APRIL – MAY 1942", n="III", t="CORREGIDOR")], dict(gap=1.0, kind="calm")),
 ("Just before Bataan falls, around April ninth, the nurses are moved to the island fortress of Corregidor. Its hospital is a tunnel, Malinta Tunnel. It starts at five hundred beds and grows to a thousand. Bombs send shock waves through the rock and fill the air with dust. One nurse the Army quotes calls the place pretty ghastly. The nurses never know when the lights will go out.",
  [C("k23_corr45", 84.04)], dict(kind="tense")),
 ("April twenty-ninth is the Japanese emperor's birthday, and Morton's official Army history says the air and artillery attacks on Corregidor reach their height that day. That evening, twenty nurses are told to be ready to leave by nine-thirty. Parameters says two PBY flying boats take off, each carrying ten nurses and fifteen other passengers.",
  [C("k23_sea", 0.0)], dict(kind="tense", tag=("UNITED NEWS, JUNE 1942 · U.S. NAVY · ARCHIVAL", "ILLUSTRATIVE · NOT THE PBYS, NOT CORREGIDOR"))),
 ("Morton adds that, the same night, two Navy PBYs flew in from Australia with some medicine and seven hundred forty mechanical fuses. An empty gesture, he writes, for a garrison under the heaviest bombardment of the war.",
  [C("k23_corr45", 108.42)], dict(kind="normal")),
 ("Only one of the two planes carrying the nurses reaches Australia. The other is damaged landing on Lake Lanao, on the island of Mindanao, and everyone aboard is captured. Ten nurses are among them. Of twenty seats out of Corregidor, ten become prison.",
  [G("stat", a="20 SEATS", b="NURSES BOARDED TWO PBYS AT CORREGIDOR, APRIL 29, 1942 · ONE PLANE REACHED AUSTRALIA, THE OTHER WAS DAMAGED LANDING ON LAKE LANAO", c=SRC_PAR)], dict(kind="drive")),
 ("Four days later, on May third, the submarine USS Spearfish stops outside the mine channel for about an hour. Morton says it takes twenty-five passengers, all that could be crowded in. A passenger's own account, published in nineteen fifty, lists eleven Army nurses, one Navy nurse and one civilian woman. The Army histories differ: ten Army nurses, eleven Army nurses, or about thirteen nurses in all. The Navy nurse is Ann Bernatitus.",
  [C("k23_corr45", 122.16)], dict(kind="normal")),
 ("That passenger, Captain T. C. Parker, writes that the Spearfish had to dive almost at once, to evade Japanese patrol vessels, and stayed under for twenty-two hours. The crew greeted the women with hot coffee and a single-layer chocolate cake. The voyage took seventeen days and covered three thousand miles.",
  [C("k23_corr45", 149.94)], dict(kind="normal")),
 ("Corregidor surrenders on May sixth. The Army Center of Military History says fifty-five Army nurses are still working in the tunnel hospital. Sources count the Army nurses taken prisoner a little differently, from about sixty to sixty-seven. The National WWII Museum's total, Army and Navy together, is seventy-seven.",
  [G("timeline", kicker="APRIL – MAY 1942 · CORREGIDOR", title="THE WAY OUT", events=[dict(y="APR 29", t="Two PBYs: 10 nurses each"), dict(y="AFTER", t="One PBY reaches Australia; one is captured"), dict(y="MAY 3", t="Submarine USS Spearfish: 25 passengers"), dict(y="MAY 6", t="Corregidor surrenders"), dict(y="JULY", t="Army nurses to Santo Tomas")], active=3, footer=SRC_CMH)], dict(kind="drive")),

 # ---------------- IV. THE CAMPS ----------------
 ("Next, the camps.",
  [G("chapter", case="1942 – 1945", n="IV", t="THE CAMPS")], dict(gap=1.0, kind="calm")),
 ("In July, the Army nurses are taken to Santo Tomas, a university campus in Manila turned into an internment camp. The eleven Navy nurses have been there since March. The Japanese classed the nurses as civilians, the Navy history says, and the Parameters article says as Red Cross workers. That put them in an internment camp instead of a military prison. The Navy history quotes two historians who say the nurses were, at least at first, more fortunate than military captives.",
  [C("k23_camp", 0.0)], dict(kind="normal")),
 ("Their senior nurse is Captain Maude Davison, fifty-seven at capture, with decades of service behind her, including World War One. Second in command is Lieutenant Josie Nesbit, forty-seven. The National WWII Museum says the Army Nurse Corps leadership is largely credited with the group's survival. The nurses keep a regular schedule, four-hour shifts every day, which the museum says gave them purpose and a reason to survive.",
  [C("k23_camp", 28.46)], dict(kind="normal")),
 ("An internee doctor, Dr. Charles Leach, and a group of interned nurses had set up a makeshift hospital at Santo Tomas, and the Navy nurses joined it. In an overcrowded camp, disease spreads quickly. The Navy history says that in one short period nearly every child in camp caught measles, whooping cough, or both. The museum says the nurses also ran a public health campaign in the most unsanitary conditions.",
  [C("k23_camp", 54.68)], dict(kind="normal")),
 ("In May nineteen forty-three, the Japanese move part of the camp to Los Baños, forty miles away. Laura Cobb and her ten Navy nurses go with Dr. Leach. There, with other internees, they fit out a twenty-five-bed infirmary. Roofing sheets become basins. Cans become bedpans. The Navy history says they distilled medicines from herbs, flowers and roots on the grounds, and even made a cough remedy from onions and fruit sugar.",
  [C("k23_camp", 80.54)], dict(kind="normal")),
 ("By nineteen forty-four, people at Los Baños are starving. By nineteen forty-five, the ration is five hundred grams of low-grade rice a day, the Navy history says. The nurses are starving too. They keep working, right up to the rescue. A historian the Navy cites says women in captivity used work to keep themselves and others alive.",
  [C("k23_camp", 109.14)], dict(kind="slow")),

 # ---------------- V. THE RESCUES ----------------
 ("Finally, the rescues.",
  [G("chapter", case="FEBRUARY 1945", n="V", t="THE RESCUES")], dict(gap=1.0, kind="calm")),
 ("February third, nineteen forty-five. The Parameters article says the U.S. Eighth Cavalry Regiment enters Santo Tomas and liberates the prisoners held there. Nine days later, on February twelfth, the Army nurses, in new uniforms to replace their worn-out clothes, climb into trucks to leave Manila, headed home.",
  [C("k23_manila", 55.68)], dict(kind="normal")),
 ("Los Baños is still behind enemy lines. About three weeks later comes the raid we began with. The Navy history says paratroopers, an infantry battalion and Filipino guerrillas free about twenty-one hundred prisoners, and fifty-four amphibious tractors carry them toward safety. The nurses stay at their posts, even treating a wounded paratrooper, until it is time to go.",
  [C("k23_losbanos", 54.85)], dict(kind="drive")),
 ("On Nash's tractor, confusion sends the vehicle off before the doors are closed. Water rushes in. We held the babies over our heads, she remembers, wondering after all this if we were going to drown. Someone gets the doors shut just in time. Within an hour or so, the tractors outrun the gunfire.",
  [C("k23_losbanos", 78.99)], dict(kind="tense")),
 ("At the U.S. Army camp, a doctor tells Nash the baby will need penicillin. What's that, she asks. In prison, she had missed the news of the new drug. Then she eats a bit of lunch, her first meal in months, and joins the other Navy nurses for ten days of tending wounded soldiers from the battle still raging nearby.",
  [C("k23_losbanos", 97.65)], dict(kind="normal")),

 # ---------------- VI. THE COUNT ----------------
 ("Last, the count.",
  [G("chapter", case="THE COUNT", n="VI", t="HOW THEY LIVED")], dict(gap=1.0, kind="calm")),
 ("The National WWII Museum says all seventy-seven nurses survived their imprisonment, from the spring of nineteen forty-two to February nineteen forty-five. The Parameters article says all the nurses came home, on average thirty-two pounds lighter, and weakened by malaria and other illness.",
  [G("stat", a="ALL 77", b="AMERICAN MILITARY NURSES TAKEN PRISONER IN THE PHILIPPINES SURVIVED · NATIONAL WWII MUSEUM COUNT (ARMY AND NAVY)", c=SRC_NW)], dict(kind="drive")),
 ("So how? No source gives one answer. But the sources name things that helped. The Japanese classed the nurses as civilians, so they went to internment camps. The museum credits their leaders, and a work schedule that gave the days a purpose. And the Navy history's historian says work itself helped women in captivity stay alive. None of these is proof of a cause.",
  [C("k23_honolulu", 0.0)], dict(kind="normal", tag=("U.S. NAVY FILM · EX-POW NURSES, HONOLULU, 1945", "NARA DESCRIPTION OF THE FILM"))),
 ("The Navy nurses flew into San Francisco on March tenth, nineteen forty-five. Margaret Nash says the tables held all the food in the world, but she could not eat it. She was swollen with beriberi, and doctors found tuberculosis. It took her years to recover.",
  [C("k23_honolulu", 23.85)], dict(kind="slow")),
 ("The museum says that after liberation the nurses got little recognition as military prisoners of war, and that most of them said they had done nothing extraordinary. I don't consider myself a hero, said Lieutenant Colonel Madeline Ullom. None of us do. Maude Davison received the Distinguished Service Medal in two thousand and one, after her death.",
  [C("k23_honolulu", 40.55)], dict(kind="slow")),
 ("Ann Bernatitus, who got out by submarine, was back in the Pacific in nineteen forty-five, aboard the hospital ship USS Relief, as chief of its nursing service, and took part in the Okinawa invasion. She served in the Navy until nineteen fifty-nine.",
  [C("k23_sea", 20.78)], dict(kind="normal", tag=("UNITED NEWS, JUNE 1942 · U.S. NAVY · ARCHIVAL", "ILLUSTRATIVE · NOT THE USS RELIEF"))),
 ("One more name. Helen Hennessey, an Army nurse, served on Bataan, was captured on Corregidor, and was held at Santo Tomas. She stayed in uniform, trained as a flight nurse, and flew in Japan in the late nineteen forties. When she retired, on January thirty-first, nineteen sixty-seven, the Air Force Medical Service says, she was the last active-duty Air Force nurse who had served at the Battle of Bataan.",
  [C("k23_honolulu", 60.99)], dict(kind="calm")),
 ("Next time on KEPT ALIVE: the Navy's answer at sea, the hospital ship.",
  [C("k23_corr45", 170.6)], dict(kind="calm")),
 ("This has been KEPT ALIVE: more stories from Army medical history.",
  [C("k23_losbanos", 117.53)], dict(kind="calm")),
 ("For education only. This is not medical advice. If you have a health concern, talk to a doctor.",
  [G("end", title="KEPT ALIVE", sub="FOR EDUCATION ONLY · NOT MEDICAL ADVICE")], dict(kind="calm")),
]
# lines with empty text are on-screen cards only: drop them from the voice spec
LINES = [l for l in LINES if l[0]]

# ---- pauses: relay QA needs narration >= 12 dB over the pauses -> music-only gaps of 1.9 s (as 014-022)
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
 ("twenty-one hundred", "2,100"), ("seven hundred forty", "740"), ("five hundred grams", "500 grams"), ("seven thousand", "7,000"), ("four thousand more", "4,000 more"),
 ("more than five thousand", "more than 5,000"), ("more than twelve hundred", "more than 1,200"), ("five hundred or more", "500 or more"), ("nearly three thousand", "nearly 3,000"),
 ("three thousand miles", "3,000 miles"), ("seventy-seven", "77"), ("fifty-four", "54"), ("fifty-five", "55"), ("fifty-seven", "57"), ("forty-seven", "47"), ("forty-five", "45"),
 ("twenty-five-bed", "25-bed"), ("twenty-five passengers", "25 passengers"), ("twenty-five Filipino", "25 Filipino"), ("twenty-four Army", "24 Army"), ("twenty-two hours", "22 hours"),
 ("thirty-two pounds", "32 pounds"), ("seventeen days", "17 days"), ("twenty-one hundred prisoners", "2,100 prisoners"), ("thirty-first", "31st"), ("twenty-ninth", "29th"),
 ("twenty-third", "23rd"), ("twenty nurses", "20 nurses"), ("twenty more", "20 more"), ("forty miles", "40 miles"), ("ten nurses", "10 nurses"), ("eleven Navy", "11 Navy"),
 ("eleven Army", "11 Army"), ("Number One", "No. 1"), ("Number Two", "No. 2"), ("a hundred military", "100 military"), ("three days old", "3 days old"), ("ten days", "10 days"),
]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
# hard terms: Los Baños = "lohs BAHN-yohs"; Cañacao = "kahn-yah-KAH-oh"; Corregidor = "kuh-REG-ih-dor"; Bataan = "buh-TAN"; Limay = "lee-MY"; Lamao = "lah-MAH-oh"; Malinta; Santo Tomas = "SAN-toh toh-MAHS"; Lanao = "LAH-now"; Mindanao; Bernatitus = "bur-NAT-ih-tus"; Hennessey; Davison; Nesbit; Cobb; Nash; Leach; Ullom = "UL-um"; PBY = "P-B-Y"; Spearfish

# ---- on-screen labels (per footage id). All footage is illustrative: no film of the specific events is claimed except k23_losbanos (a film of the Feb 1945 Los Baños rescue itself).
_TAG = {
 "losbanos": ("U.S. ARMY AIR FORCES FILM OF THE LOS BAÑOS RESCUE, FEB 1945", "ARCHIVAL · AFTERMATH, NOT THE PARATROOPER DROP · NO NURSES IDENTIFIED"),
 "honolulu": ("U.S. NAVY FILM · EX-POW NURSES, HONOLULU, 1945", "NARA DESCRIPTION OF THE FILM · ARCHIVAL"),
 "corr45": ("CORREGIDOR / MANILA BAY, 1945 FILM · ARCHIVAL", "ILLUSTRATIVE · NOT 1942"),
 "manila": ("MANILA, 1945 NEWSREEL / ARMY FILM · ARCHIVAL", "ILLUSTRATIVE · NOT 1941-42"),
 "camp": ("SANTO TOMAS / MANILA, 1945 FILM · ARCHIVAL", "ILLUSTRATIVE · NOT THE NURSES' ROUTINE"),
 "sea": ("UNITED NEWS, JUNE 1942 · U.S. NAVY · ARCHIVAL", "ILLUSTRATIVE · NOT THE PHILIPPINES"),
}
for _i, (_t, _s, _o) in enumerate(LINES):
    for _sh in _s:
        if _sh[0].startswith("k23_"):
            LINES[_i] = (_t, _s, dict(_o, tag=_o.get('tag') or _TAG[_sh[0][4:]])); break

# ---- moving background under cards (frozen-picture gate)
_BGS = [("k23_corr45", 0.0), ("k23_losbanos", 80.0), ("k23_manila", 22.0), ("k23_camp", 0.0), ("k23_corr45", 78.0), ("k23_losbanos", 66.0), ("k23_losbanos", 29.0), ("k23_sea", 0.0), ("k23_camp", 60.0), ("k23_corr45", 40.0), ("k23_manila", 0.0), ("k23_honolulu", 62.0)]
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
    hint="Los Baños, Cañacao, Corregidor, Bataan, Limay, Lamao, Malinta, Santo Tomas, Lanao, Mindanao, Margaret Nash, Laura Cobb, Ann Bernatitus, Josie Nesbit, Maude Davison, Helen Hennessey, Madeline Ullom, Charles Leach, Spearfish, Parker, MacArthur, PBY, Sternberg",
    imgs={},
    mute_nat=sorted({sh[0] for _l in LINES for sh in _l[1] if not sh[0].startswith(("g:", "img:"))}),
    training=[],
    credit=("Archival film (public domain, U.S. National Archives / U.S. Navy / U.S. Army Air Forces / United News via the Internet Archive): see description. Footage is illustrative and marked on screen; only the Los Baños film shows the 1945 rescue itself. Sources of facts: Naval History and Heritage Command; National WWII Museum; U.S. Army Center of Military History; Manning, Parameters (1992); Morton, The Fall of the Philippines; Air Force Medical Service History Office."
            r"\NAppearance of U.S. government visual information does not imply endorsement. KEPT ALIVE is an independent channel, not affiliated with any government agency."
            r"\NFor education only. This is not medical advice."),
)
