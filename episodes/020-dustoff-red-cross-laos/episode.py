# KEPT ALIVE · WAR MEDICINE · EP 20 — THE SAVE: Dust Off and the red cross — why Army air ambulances were not supposed to carry guns, and what it cost in Cambodia and Laos (1964-1973)
# Each entry: (vo_text, shots, opts). shot: C(clip, start) | G(graphic, **opts). opts: gap, tag, kind (calm|punch|tense|slow|drive|question)
# SOURCES: Dorland & Nanney, "Dust Off: Army Aeromedical Evacuation in Vietnam" (U.S. Army Center of Military History, 1982), printed pp. 84-88, 102-106, 106-113, 113-114, 115-117; Congressional Medal of Honor Society pages for Louis R. Rocco and Dennis M. Fujii (rank + award facts only). See sources.md (claim -> page). Written 2026-12-11. Fact-checked 2026-12-11 by a separate agent (see factcheck.md); fixes applied. Voice NOT ordered.
# FOOTAGE: placeholders k20_* (composites built later from archive.org public-domain Army/USAF/NARA films, see footage_plan.md). Every clip is ILLUSTRATIVE and labelled; no film of the described events is claimed. No gore, no patient/wounded footage.
# ---- CLIP PLAN (clip id -> intended visual; full source windows in footage_plan.md) ----
# k20_open  : artillery crews at Quang Tri fire support bases (XXIV Corps film 1971) + aerial jungle with fire-support strikes (101st Abn film 1971)           -> 'XXIV CORPS / 101ST ABN FILMS, 1971 · NOT THIS EVENT'
# k20_heli  : UH-1D troop helicopters landing / taking off at landing zones and flight lines (101st Abn Cambodia 1970; 101st 1971 pad)                        -> 'UH-1D TROOP HELICOPTERS, 1970-71 · NOT AIR AMBULANCES'
# k20_fly   : air-to-air UH-1D flights over river valleys and paddies (1st Cav (Airmobile) Binh Dinh, May 1967, black and white)                            -> '1ST CAV FILM, 1967 · NOT AN AIR AMBULANCE'
# k20_cambo : 1st Cav in Cambodia, 25-26 May 1970 (patrols, jungle cache, UH-1D and CH-47 at a clearing) - the day the Rocco rescue went in (25 May); NOT the rescue                  -> '1ST CAV IN CAMBODIA, 25 MAY 1970 · NOT THE RESCUE'
# k20_laos  : XXIV Corps documentary 1971: aerial Quang Tri, FSB Bastogne signs, guns, C-130 at Dong Ha airfield                                            -> 'XXIV CORPS FILM, QUANG TRI 1971 · NOT LAM SON 719 ITSELF'
# k20_khe   : Khe Sanh airstrip, C-130, parachute drops, aerial (Marine/USAF films of the 1968 siege)                                                        -> 'KHE SANH, 1968 FILMS · NOT 1971'
# k20_map   : Laos / Route 9 / Khe Sanh map shots from the USAF film 'Airpower at Khe Sanh' (1968)                                                           -> 'MAP, 1968 USAF FILM'
# k20_cargo : CH-47 Chinook slingloads and landings (1st Cav Cambodia 1970; NVA invasion film 1972)                                                         -> 'CH-47 CARGO HELICOPTERS, 1970-72 FILMS'
# k20_air   : aerial views from Army helicopters over paddies, roads and coast (1970 Cambodia/S. Vietnam film; 1971 cockpit views; 1972 aerial)             -> 'AERIAL VIEWS, ARMY FILMS 1970-72'
# k20_pages : page scans of the Army history (pp. 85, 86-87, 113, 117) with yellow highlight, slow push-in                                                 -> 'U.S. ARMY CENTER OF MILITARY HISTORY, 1982 (PAGE SCAN)'
# k20_end   : dusk helicopter flights and coast aerials (1970-72 films) for the last chapter                                                                  -> '1970-72 ARMY FILMS · NOT 1973'
C = lambda i, s, **k: (str(i), s, k)
G = lambda name, **k: ("g:" + name, 0, k)
CASE = "WAR MEDICINE · EP 20"
S = "<span style=\"color:#D63A2F\">{}</span>"
SRC_DO = "SOURCE: DORLAND & NANNEY, DUST OFF (U.S. ARMY CMH, 1982)"

LINES = [
 # ---------------- COLD OPEN ----------------
 ("February eighteenth, nineteen seventy-one. Laos. A Dust Off air ambulance lands at a fire base under attack, loads wounded South Vietnamese Rangers, and lifts off. A mortar round explodes in front of the cockpit. The helicopter crashes.",
  [C("k20_open", 0.2)], dict(kind="punch")),
 ("A rescue ship lands under heavy gunship cover and takes the rest of the crew. But a mortar barrage pins down the crew chief, Dennis Fujii. He is wounded. He waves the helicopter away. Now he is the only American on a fire base, surrounded by two North Vietnamese regiments.",
  [C("k20_heli", 0.2)], dict(kind="tense")),
 ("That afternoon he finds a working radio and calls himself Papa Whiskey. For the next seventeen hours he is the nerve center of the base. He directs Air Force gunships, flareships, and jets onto the enemy, bringing the fire to within twenty meters of the perimeter.",
  [C("k20_open", 62.2)], dict(kind="tense")),
 ("An air ambulance is not supposed to carry guns. International custom and the Geneva Conventions say so. But in Vietnam, the red cross on its side did not stop the enemy fire. In two months in Laos, ten air ambulances were destroyed. This is the story of why Dust Off flew anyway.",
  [G("title", kicker=CASE, title="THE SAVE", sub="DUST OFF AND THE " + S.format("RED CROSS"), size=200)], dict(kind="drive", gap=2.0)),

 # ---------------- I. THE RULE ----------------
 ("First, the rule.",
  [G("chapter", case="THE GENEVA CONVENTIONS", n="I", t="THE RULE")], dict(gap=1.0, kind="calm")),
 ("International custom and the Geneva Conventions, which the United States considered itself bound to observe, said an ambulance must not carry arms or ammunition, and must not engage in combat. The Army's own history says that in Vietnam, that policy became unrealistic.",
  [G("doc", header="U.S. ARMY CENTER OF MILITARY HISTORY · 1982", title="THE POLICY BECAME UNREALISTIC", tsize=64, body="International custom and the Geneva Conventions dictated that an ambulance not carry arms or ammunition and not engage in combat. But in Vietnam the frequent enemy fire at air ambulances marked with red crosses made this policy unrealistic.", source=SRC_DO)], dict(kind="normal")),
 ("In the first two years, the threat was small. The Fifty-seventh Air Ambulance Detachment, the first Dust Off unit to arrive in Vietnam, flew five helicopters a total of only two thousand eight hundred hours in nineteen sixty-two and sixty-three. No pilot or crewman was wounded or killed in action. To log their minimum flight time, and buy some insurance against a lucky enemy hit, the pilots flew two ships on every mission.",
  [C("k20_fly", 0.2)], dict(kind="calm")),
 ("That ended in late nineteen sixty-four. As the American buildup began, the unit went back to single ships, and most of the units that joined it did the same. One helicopter, alone over enemy ground.",
  [C("k20_fly", 20.2)], dict(kind="normal")),
 ("So the crews began to set the rule aside. Early in the war, they began taking along forty-five-caliber pistols, M fourteen rifles, and sometimes M seventy-nine grenade launchers. Ground crews installed extra armor plating on the backs and sides of the pilots' seats.",
  [C("k20_pages", 0.2)], dict(kind="normal")),

 # ---------------- II. THE TARGET ----------------
 ("Then the enemy got better weapons.",
  [G("chapter", case="1964 – 1967", n="II", t="THE TARGET")], dict(gap=1.0, kind="calm")),
 ("A Viet Cong document captured in early nineteen sixty-four described American helicopters. The type used to transport commanders or casualties, it said, looks like a ladle. And it added: it is good to fire at the engine section when it is hovering or landing.",
  [C("k20_heli", 20.2)], dict(kind="tense")),
 ("Late in nineteen sixty-four, North Vietnam began supplying the Viet Cong with Chinese copies of the Soviet AK forty-seven assault rifle. In late nineteen sixty-six, Dust Off crews began flying hoist missions. The Army history says the new weapons and the hoists caused a dramatic increase in enemy hits on air ambulances in nineteen sixty-seven.",
  [C("k20_air", 0.2)], dict(kind="normal")),
 ("Many pilots thought the red crosses made things worse. They believed the crosses improved the enemy's aim, and there was pressure to remove them. The unit commanders resisted. They argued that without the markings, the aircraft would look like transports, and could not be kept dedicated to a medical mission. The crosses stayed for the rest of the war.",
  [C("k20_pages", 20.2)], dict(kind="slow")),
 ("One unit took another road. The First Cavalry Division's air ambulance platoon hung two M sixty machine guns on straps from the roof over the cargo doors, and later installed fixed mountings, with a gunner usually riding as a fifth crewman. Other units tried to arrange gunship escorts, but the history says those were hard to get all war.",
  [C("k20_fly", 40.2)], dict(kind="normal")),
 ("None of this reduced the rate of losses. The history says it only kept that rate from reaching a prohibitive level. Once the buildup got under way in nineteen sixty-five, any pilot who served a full one-year tour could expect his aircraft to be hit by the enemy at least once.",
  [G("stat", a="AT LEAST ONCE", b="HOW OFTEN A FULL ONE-YEAR-TOUR AIR AMBULANCE PILOT COULD EXPECT HIS AIRCRAFT TO BE HIT · ONCE THE 1965 BUILDUP BEGAN", c=SRC_DO)], dict(kind="drive")),

 # ---------------- III. CAMBODIA ----------------
 ("Now, a morning in Cambodia.",
  [G("chapter", case="MAY 24, 1970", n="III", t="CAMBODIA")], dict(gap=1.0, kind="calm")),
 ("The Army history says two South Vietnamese airborne companies, on a sweep five miles inside the Cambodian border, have beaten back a dawn attack. They have eight casualties. An air ambulance of the First Cavalry Division, call sign Medevac Two, takes the mission. Aboard is Louis Rocco, a medical adviser who rides along whenever his duties allow.",
  [C("k20_cambo", 0.2)], dict(kind="normal")),
 ("Two Cobra gunships, a team called the Blue Max, arrive overhead as escort. The helicopter's pilot briefs them and starts his approach.",
  [C("k20_cambo", 20.2)], dict(kind="normal")),
 ("Just as he drops toward the landing zone, North Vietnamese soldiers hidden in the trees open fire. The pilot is hit. The copilot takes the controls and lifts out again. At fifty feet the engine stalls, and the helicopter crashes back to the ground.",
  [C("k20_heli", 40.2)], dict(kind="punch")),
 ("One Cobra hovers over the smoking wreck, spinning and firing, until its ammunition runs out. It has taken twenty-nine hits.",
  [C("k20_cambo", 40.2)], dict(kind="tense")),
 ("Rocco has a fractured wrist and hip. He crawls clear, realizes the crew is still inside, and goes back. He pulls the pilot out and carries him twenty meters across open ground to the South Vietnamese perimeter, then brings out the rest of the crew one by one. The enemy is shooting at anyone who moves.",
  [C("k20_cambo", 60.2)], dict(kind="tense")),
 ("Three more air ambulances try to reach them that day. Two are shot up and forced to land in nearby fields. A third is hit, but nurses its helicopter home. Night falls. The enemy attacks the small perimeter three times.",
  [C("k20_heli", 60.2)], dict(kind="slow")),
 ("The next morning, howitzers lay down a smoke screen. The First Cavalry borrows three Dust Off helicopters from other units. They go in, with three Cobras on each side. The first takes out the downed crew. The second takes South Vietnamese wounded. An enemy rocket hits the third as it takes off, but the crew brings it down safely.",
  [C("k20_cambo", 80.2)], dict(kind="drive")),
 ("Nine pilots and crewmen from the rescue received the Silver Star. Louis Rocco received the Medal of Honor.",
  [G("stat", a="9 SILVER STARS · 1 MEDAL OF HONOR", b="AWARDED FOR THE RESCUE OF A DOWNED AIR AMBULANCE CREW · NEAR KATUM, MAY 24-25, 1970", c=SRC_DO)], dict(kind="calm")),

 # ---------------- IV. LAOS ----------------
 ("Nine months later came Laos.",
  [G("chapter", case="FEBRUARY – APRIL 1971", n="IV", t="LAOS")], dict(gap=1.0, kind="calm")),
 ("In February nineteen seventy-one, South Vietnamese troops crossed into Laos to strike enemy bases and supply lines. U.S. forces were forbidden to set foot on Laotian soil. So the United States supplied the sky: B fifty-two bombers, and some six hundred fifty Army helicopters. Laos turned into Dust Off's greatest test in the Vietnam war.",
  [C("k20_map", 0.2)], dict(kind="drive")),
 ("Medical planners learned of the operation only in the last days of January. The North Vietnamese had spread some seven hundred fifty medium antiaircraft machine guns along Route Nine and the Xe Pon valley. Every landing zone had a heavily armed team of ten to twelve men assigned to it.",
  [C("k20_laos", 0.2)], dict(kind="tense")),
 ("So a one-ship pickup became a production. A command ship, gunships, and the air ambulance launched together. They flew through a corridor of friendly artillery and air strikes, steered around antiaircraft sites, and returned by a different route. Many Dust Off crews went back to flying every mission in pairs, so one crew could recover the other if it went down.",
  [C("k20_cargo", 0.2)], dict(kind="normal")),
 ("It did not run smoothly at first. On February twenty-fourth, the response time rose to seven hours, because the gunship protection was late. The next day, the corps gave Dust Off the highest priority for gunships. And on twenty-four of the forty-four days of the operation, low clouds and poor visibility delayed flights.",
  [C("k20_khe", 0.2)], dict(kind="slow")),

 # ---------------- V. PAPA WHISKEY ----------------
 ("Back to the fire base.",
  [G("chapter", case="FIRE BASE RANGER NORTH · FEBRUARY 1971", n="V", t="PAPA WHISKEY")], dict(gap=1.0, kind="calm")),
 ("Finally, an all-out rescue attempt began. A fleet of twenty-one helicopters descended on the base. The commander, Lieutenant Colonel William Peachey, prepared to send down a single ship rather than risk a formation. Fujii asked that as many of the South Vietnamese wounded as possible be taken out before him. Peachey ordered him onto the first ship that landed.",
  [C("k20_laos", 20.2)], dict(kind="drive")),
 ("Major James Lloyd and Captain David Nelson broke from the formation, dropped into the valley, and flew up a slope to the base, hugging the trees. Fujii climbed aboard with fourteen Rangers. The enemy opened fire as they lifted off. The helicopter caught fire and filled with smoke. The pilots put it down at another Ranger base, four kilometers away, and everyone jumped out. No one was injured.",
  [C("k20_heli", 80.2)], dict(kind="punch")),
 ("On February twenty-second, a hundred hours after he was wounded, Fujii was admitted to the Eighty-fifth Evacuation Hospital at Phu Bai. The Army history says he helped save one hundred twenty-two Rangers, and that his Silver Star was later upgraded to a Distinguished Service Cross. Fifty-one years later, in July twenty twenty-two, President Biden presented him the Medal of Honor.",
  [G("stat", a="17 HOURS ON THE RADIO", b="PAPA WHISKEY · FIRE BASE RANGER NORTH, LAOS · MEDAL OF HONOR PRESENTED JULY 5, 2022", c="SOURCES: DORLAND & NANNEY, DUST OFF (1982); CONGRESSIONAL MEDAL OF HONOR SOCIETY")], dict(kind="calm")),
 ("By early April, Dust Off and Medevac ships had flown some fourteen hundred missions and evacuated forty-two hundred patients. Six crewmen were killed and fourteen wounded. Ten air ambulances were destroyed, about one out of every ten aircraft lost in the operation.",
  [G("stat", a="10 AIR AMBULANCES DESTROYED", b="ABOUT 1 IN 10 AIRCRAFT LOST IN THE OPERATION · ~1,400 MISSIONS · 4,200 PATIENTS · 6 CREWMEN KILLED, 14 WOUNDED", c=SRC_DO)], dict(kind="drive")),

 # ---------------- VI. THE WHITE HELICOPTER ----------------
 ("Then the Army tried one last idea.",
  [G("chapter", case="AUGUST 1971 – JANUARY 1973", n="VI", t="THE WHITE HELICOPTER")], dict(gap=1.0, kind="calm")),
 ("From January nineteen seventy through April nineteen seventy-one, the air ambulance combat loss rate was about two and a half times the rate for all Army helicopters. The history says: something had to be done.",
  [G("stat", a="2.5X", b="AIR AMBULANCE COMBAT LOSS RATE VS. ALL ARMY HELICOPTERS · JAN 1970 – APR 1971", c=SRC_DO)], dict(kind="drive")),
 ("The Geneva Conventions did not require white paint. For their first nine years in Vietnam, Army air ambulances were plain olive drab, marked only by red crosses on small white squares. In August nineteen seventy-one, the medical command won approval to paint some of them white. The command was also allowed to try to tell the enemy: thousands of posters, and millions of leaflets dropped over enemy-held territory.",
  [C("k20_air", 20.2)], dict(kind="normal")),
 ("The most elaborate leaflet said that these new white helicopters, like all medical helicopters, are not armed, do not carry ammunition, and have only one mission: to save endangered lives, without distinction as to civilians or soldiers, friend or foe.",
  [C("k20_pages", 40.2)], dict(kind="normal")),
 ("There was a price. All weapons had to come off the air ambulances, and gunships could no longer fly close support. The history admits that an enemy soldier still set on shooting down any U.S. helicopter would now find white ones excellent targets against forests, hills, and mountains. Unless the information campaign worked, the ambulances would meet more resistance, not less.",
  [C("k20_fly", 60.2)], dict(kind="tense")),
 ("The test began on October first, nineteen seventy-one. In November, the medical command was cleared to paint all fifty of its remaining air ambulances white. But the test ended the next April, too late and with too few helicopters to prove anything. The white ones had at least not proven more dangerous than the olive drab.",
  [C("k20_heli", 100.2)], dict(kind="normal")),
 ("Then, in April nineteen seventy-two, the enemy brought a new weapon to South Vietnam: the Soviet SA seven, a heat-seeking missile about five feet long. And most pilots could not fly low enough, except at the pickup zone, for anyone on the ground to see white paint or a red cross. Between July nineteen seventy-two and January nineteen seventy-three, the enemy fired eight of those missiles at white air ambulances.",
  [C("k20_air", 40.2)], dict(kind="tense")),
 ("In January nineteen seventy-three, the Army ordered every air ambulance in Vietnam repainted in a dull charcoal green, a paint that reflects little of the engine's infrared radiation. So the white helicopters gave way to charcoal green.",
  [C("k20_end", 0.2)], dict(kind="slow")),

 # ---------------- VII. THE COST ----------------
 ("So what did it all cost?",
  [G("chapter", case="THE ARMY'S COUNT", n="VII", t="THE COST")], dict(gap=1.0, kind="calm")),
 ("About fourteen hundred Army officers served as air ambulance pilots in the war. About forty were killed by hostile fire, or by crashes caused by it. Another hundred eighty were wounded or injured by it. Forty-eight more were killed, and about two hundred injured, in crashes the enemy did not cause, many at night and in bad weather. Slightly more than a third of the aviators became casualties in their work.",
  [C("k20_pages", 60.2)], dict(kind="normal")),
 ("The air ambulance loss rate to hostile fire was three point three times that of all other helicopter missions in the war. Even compared with nonmedical helicopters on combat missions, it was one point five times as high. A hoist mission drew an enemy hit once every forty-four trips. A standard mission, once every three hundred eleven.",
  [G("stat", a="3.3X", b="AIR AMBULANCE LOSS RATE TO HOSTILE FIRE VS. ALL OTHER HELICOPTER MISSIONS · 1.5X VS. NONMEDICAL COMBAT MISSIONS", c=SRC_DO)], dict(kind="drive")),
 ("And what did it buy? From May nineteen sixty-two through March nineteen seventy-three, the air ambulances moved between eight hundred fifty thousand and nine hundred thousand people. The history says up to a hundred twenty thousand U.S. Army soldiers wounded in action and admitted to a medical facility, ninety percent of the total, were probably carried by air ambulance.",
  [G("stat", a="850,000 TO 900,000", b="PEOPLE MOVED BY ARMY AIR AMBULANCES · MAY 1962 – MARCH 1973 · INCLUDING VIETNAMESE CIVILIANS AND MILITARY", c=SRC_DO)], dict(kind="drive")),

 # ---------------- VIII. THE LAST FLIGHT ----------------
 ("And the end.",
  [G("chapter", case="1972 – 1973", n="VIII", t="THE LAST FLIGHT")], dict(gap=1.0, kind="calm")),
 ("In June nineteen seventy-two, the First Cavalry's air ambulance platoon stood down. In February nineteen seventy-three, three of the last four Dust Off detachments followed. The Fifty-seventh, the first to arrive in Vietnam, and once commanded by Major Charles Kelly, was the last to leave.",
  [C("k20_end", 20.2)], dict(kind="normal")),
 ("On March eleventh, nineteen seventy-three, it flew the last Dust Off mission in Vietnam. The patient had appendicitis.",
  [C("k20_end", 40.2)], dict(kind="slow")),
 ("At one in the morning on March twenty-ninth, the last members of the Fifty-seventh boarded buses for the flight home. The drivers stopped fifty feet from a floodlit jet, and kept the doors shut while two lines formed, Americans, South Vietnamese, North Vietnamese, and Viet Cong, members of the commission supervising the peace treaty. One at a time, the men of the Fifty-seventh walked between them.",
  [C("k20_end", 60.2)], dict(kind="slow")),
 ("Dust Off personnel, the Army history says, comported themselves with courage and honor, proving that a band of brave and dedicated pilots and crewmen could make this new mode of medical evacuation work extremely well, even against well-prepared enemy ground fire.",
  [C("k20_end", 80.2)], dict(kind="calm")),
 ("This has been KEPT ALIVE: more stories from Army medical history.",
  [C("k20_end", 100.2)], dict(kind="calm")),
 ("For education only. This is not medical advice. If you have a health concern, talk to a doctor.",
  [G("end", title="KEPT ALIVE", sub="FOR EDUCATION ONLY · NOT MEDICAL ADVICE")], dict(kind="calm")),
]

# ---- pauses: relay QA needs narration >= 12 dB over the pauses -> music-only gaps of 1.9 s (as 014-019)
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
 ("two thousand eight hundred hours", "2,800 hours"), ("fourteen hundred", "1,400"), ("forty-two hundred", "4,200"),
 ("eight hundred fifty thousand", "850,000"), ("nine hundred thousand", "900,000"), ("a hundred twenty thousand", "120,000"),
 ("six hundred fifty", "650"), ("seven hundred fifty", "750"), ("one hundred twenty-two", "122"), ("a hundred hours", "100 hours"),
 ("three hundred eleven", "311"), ("forty-four trips", "44 trips"), ("forty-four days", "44 days"), ("twenty-four of the", "24 of the"),
 ("a hundred eighty", "180"), ("Another hundred eighty", "Another 180"), ("two hundred injured", "200 injured"),
 ("three point three times", "3.3 times"), ("one point five times", "1.5 times"), ("two and a half times", "2.5 times"),
 ("forty-five-caliber", ".45-caliber"), ("M fourteen", "M14"), ("M seventy-nine", "M79"), ("M sixty", "M60"), ("AK forty-seven", "AK-47"),
 ("B fifty-two", "B-52"), ("SA seven", "SA-7"), ("Route Nine", "Route 9"), ("Eighty-fifth", "85th"), ("Sixty-first", "61st"), ("Fifty-seventh", "57th"),
 ("twenty-nine hits", "29 hits"), ("twenty meters", "20 meters"), ("fifty feet", "50 feet"), ("fifty air ambulances", "50 air ambulances"),
 ("thirty-two South", "32 South"), ("eleven passengers", "11 passengers"), ("twenty-one helicopters", "21 helicopters"), ("fourteen Rangers", "14 Rangers"),
 ("seventeen hours", "17 hours"), ("Seven hours", "7 hours"), ("seven hours", "7 hours"), ("ten air ambulances", "10 air ambulances"), ("Ten air ambulances", "10 air ambulances"),
 ("five miles", "5 miles"), ("five feet", "5 feet"), ("fifty feet from", "50 feet from"), ("four kilometers", "4 kilometers"),
 ("ten to twelve men", "10 to 12 men"), ("two lines", "2 lines"), ("ninety percent", "90 percent"), ("forty-eight", "48"),
 ("Nine pilots", "9 pilots"), ("one out of every ten", "1 out of every 10"), ("Six crewmen", "6 crewmen"), ("fourteen wounded", "14 wounded"),
]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
# hard terms: Fujii = "foo-JEE-ee"; Rocco = "ROH-koh"; Katum = "kah-TOOM"; Peachey = "PEE-chee"; Xe Pon = "seh PAWN"; Quang Tri = "kwahng TREE"; Khe Sanh = "keh SAHN"; Phu Bai = "foo BYE"; Medevac = "MED-eh-vack"; Cauberreaux (not spoken); Geneva = "juh-NEE-vuh"; Cobra; Huey; Kelly; Chinook

# ---- on-screen labels (per footage id). All footage is illustrative: no film of the specific events is claimed.
_TAG = {
 "open": ("XXIV CORPS AND 101ST AIRBORNE FILMS, 1971 · ARCHIVAL", "ILLUSTRATIVE · NOT THIS EVENT"),
 "heli": ("UH-1D TROOP HELICOPTERS, 1970-71 FILMS · ARCHIVAL", "ILLUSTRATIVE · NOT AIR AMBULANCES"),
 "fly": ("1ST CAVALRY (AIRMOBILE) FILM, 1967 · ARCHIVAL", "ILLUSTRATIVE · NOT AN AIR AMBULANCE"),
 "cambo": ("1ST CAVALRY IN CAMBODIA, MAY 25-26, 1970 · ARCHIVAL", "NOT THE RESCUE"),
 "laos": ("XXIV CORPS FILM, QUANG TRI, 1971 · ARCHIVAL", "ILLUSTRATIVE · NOT LAOS"),
 "khe": ("KHE SANH, 1968 FILMS · ARCHIVAL", "ILLUSTRATIVE · NOT 1971"),
 "map": ("U.S. AIR FORCE FILM, 1968 · MAP", "MAP · KHE SANH AND ROUTE 9"),
 "cargo": ("CH-47 CARGO HELICOPTERS, 1970-72 FILMS · ARCHIVAL", "ILLUSTRATIVE · NOT AIR AMBULANCES"),
 "air": ("AERIAL VIEWS FROM ARMY HELICOPTERS, 1970-72 · ARCHIVAL", "ILLUSTRATIVE · NOT THIS EVENT"),
 "pages": ("U.S. ARMY CENTER OF MILITARY HISTORY, 1982 · PAGE SCAN", "DOCUMENT"),
 "end": ("ARMY HELICOPTER FILMS, 1970-72 · ARCHIVAL", "ILLUSTRATIVE · NOT 1973"),
}
for _i, (_t, _s, _o) in enumerate(LINES):
    for _sh in _s:
        if _sh[0].startswith("k20_"):
            LINES[_i] = (_t, _s, dict(_o, tag=_TAG[_sh[0][4:]])); break

# ---- moving background under cards (frozen-picture gate): dark blurred continuous archival film, lighten-blended
_BGS = [("k20_fly", 12.2), ("k20_air", 30.2), ("k20_heli", 90.2), ("k20_cambo", 100.2), ("k20_fly", 70.2), ("k20_laos", 40.2), ("k20_cargo", 50.2), ("k20_air", 55.2), ("k20_open", 45.2), ("k20_fly", 90.2), ("k20_heli", 120.2), ("k20_cambo", 110.2), ("k20_cargo", 70.2), ("k20_laos", 60.2), ("k20_end", 5.2), ("k20_khe", 30.2)]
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
    hint="Fujii, Rocco, Peachey, Katum, Xe Pon, Quang Tri, Khe Sanh, Phu Bai, Medevac, Geneva, Cobra, Chinook, Huey, Kelly, Lloyd, Nelson, Blue Max, SA-7, AK-47, Dust Off",
    imgs={},
    mute_nat=sorted({sh[0] for _l in LINES for sh in _l[1] if not sh[0].startswith(("g:", "img:"))}),
    training=[],
    credit=("Archival film and photographs (public domain, U.S. National Archives / U.S. Army / U.S. Air Force via the Internet Archive): see description. Footage is illustrative and marked on screen; it does not show the specific events described. Source of facts: Dorland and Nanney, Dust Off: Army Aeromedical Evacuation in Vietnam (U.S. Army Center of Military History, 1982); Medal of Honor facts: Congressional Medal of Honor Society."
            r"\NAppearance of U.S. government visual information does not imply endorsement. KEPT ALIVE is an independent channel, not affiliated with any government agency."
            r"\NFor education only. This is not medical advice."),
)
