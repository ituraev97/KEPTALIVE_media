# KEPT ALIVE · WAR MEDICINE · EP 27 — THE SAVE: the first helicopter rescue in combat, Burma, April 1944 (named: Lt. Carter Harman; Philip Cochran, John Alison; the three British soldiers and the American sergeant pilot are NOT named on air)
# Each entry: (vo_text, shots, opts). shot: C(clip, start) | G(graphic, **opts). opts: gap, tag, kind (calm|punch|tense|slow|drive|question)
# SOURCES (all opened 2026-12-19, see sources.md claim -> page): [DO] Dorland & Nanney, Dust Off: Army Aeromedical Evacuation in Vietnam, U.S. Army Center of Military History 1982, ch. I (archive.org dustoffarmyaerom00dorl_0);
#   [AF] AFLCMC history office "This Week in AFLCMC History, April 22-28, 2024" (aflcmc.af.mil); [AS] Air & Space/Smithsonian "In 1940s Burma, a New Kind of Flying Machine Joined the War: The Helicopter" (wayback copy);
#   [DMN] Robert F. Dorr, "The First Helicopter Rescue", Defense Media Network, 21 Jun 2022; [HN] HistoryNet "How the First Helicopter Rescue Mission Saved Allied Special Forces During WWII";
#   [PJ] Swopes, "21-25 April 1944 1st Helicopter Rescue" (pjhistory.org / This Day in Aviation); [HM] Friends of The Helicopter Museum, "The First Helicopter Combat Rescue" (wayback copy); [SA] Igor I Sikorsky Historical Archives "The World's First Military Combat Rescue"; [WH] Warfare History Network "Helicopters in World War II" (Dorr).
# FOOTAGE: placeholders k27_* (composites to be built later from NARA / Army / Ford / United News films on archive.org, PD mark; windows in footage_plan.md). NO film of the rescue itself is in our set: EVERY clip is ILLUSTRATIVE and chipped.
C = lambda i, s, **k: (str(i), s, k)
G = lambda name, **k: ("g:" + name, 0, k)
CASE = "WAR MEDICINE · EP 27"
S = "<span style=\"color:#D63A2F\">{}</span>"
SRC_DO = "SOURCE: U.S. ARMY CENTER OF MILITARY HISTORY, 1982"
SRC_AF = "SOURCE: U.S. AIR FORCE HISTORY OFFICE (AFLCMC), 2024"
SRC_AS = "SOURCE: AIR & SPACE MAGAZINE (SMITHSONIAN)"
SRC_DMN = "SOURCE: DEFENSE MEDIA NETWORK, R. F. DORR, 2022"

LINES = [
 # ---------------- COLD OPEN ----------------
 ("Burma, April, nineteen forty-four. Four men are hiding in the jungle, behind Japanese lines. Three are British soldiers, wounded or sick. The fourth is the American pilot who crashed trying to fly them out. There is no road. No plane can land near them. The one machine that can reach them can carry only one passenger at a time, and no helicopter has ever done this in combat. Its pilot is a young lieutenant with a music degree from Princeton.",
  [C("k27_jungle", 0.0)], dict(kind="punch")),
 ("He will need four trips. Somewhere in the next two days, in the jungle heat, his engine will overheat and refuse to restart, and he will spend a night on a sandbar, not knowing whether the Japanese are closing in on the men he has left behind. This is the story of the first helicopter rescue in combat, told from an Army history, an Air Force history office, and accounts that quote the pilot himself. It is also the story of what those sources do not agree on.",
  [G("stat", a="4 TRIPS", b="FOUR MEN RESCUED ONE AT A TIME · BURMA, APRIL 1944 · A YR-4B HELICOPTER, ONE PASSENGER PER TRIP · THE SOURCES DISAGREE ON SEVERAL DATES AND DETAILS", c=SRC_AF)], dict(kind="tense")),
 ("The first helicopter rescue.",
  [G("title", kicker=CASE, title="THE EGGBEATER", sub="BURMA · APRIL " + S.format("1944"), size=150)], dict(kind="drive", gap=2.0)),

 # ---------------- I. A SECRET WEAPON ----------------
 ("First, a secret weapon.",
  [G("chapter", case="1943 – MARCH 1944", n="I", t="THE AIR COMMANDOS")], dict(gap=1.0, kind="calm")),
 ("In late nineteen forty-three, the Army Air Forces builds a new kind of unit, the First Air Commando Group, led by two young officers, Philip Cochran and John Alison. Its job is to fly British irregular troops, called Chindits, deep into the jungle behind Japanese lines, to keep them supplied, and to fly their wounded out. On March fifth, nineteen forty-four, gliders towed by transport planes begin landing troops in a jungle clearing named Broadway.",
  [C("k27_air", 0.0)], dict(kind="normal")),
 ("Alison also wants helicopters. Years later, he remembered going to Wright Field, in Ohio, where the Army tested them, and being told no. The machines, a manager said, were not ready for real-world conditions. Their rotor blades were wood, glued in layers, and in a hot climate they might come apart. Alison answered that the Air Commandos could test them in real conditions, and then rescue people in the jungle. In the end, the Air Commandos got their helicopters. Several were shipped to India, though the sources do not agree on how many.",
  [C("k27_jungle", 271.5)], dict(kind="normal")),

 ("The Army's medical side had the same idea. Its own history says that in August nineteen forty-three, the Army Surgeon stated that he intended to evacuate wounded men from the front lines to airfields by helicopter, and that successful tests of a litter-carrying helicopter that November supported the decision. But helicopters were not yet abundant, the history says, and the plan came to nothing.",
  [C("k27_air", 57.7)], dict(kind="normal")),
 ("The machine itself is the Sikorsky YR-4B. It has two seats, a fabric-covered body of welded steel tubes, and one engine mounted behind the cabin. Someone calls it a shoebox with windows. Its cruising speed is about sixty-five miles an hour. By one magazine's count, when Harman flies it, it is one of only about thirty helicopters owned by the whole Army Air Forces, and none has ever been used to rescue anyone in a war.",
  [C("k27_jungle", 301.8)], dict(kind="normal")),

 # ---------------- II. THE LIEUTENANT ----------------
 ("Now, the lieutenant.",
  [G("chapter", case="1943 – MARCH 1944", n="II", t="THE LIEUTENANT")], dict(gap=1.0, kind="calm")),
 ("The man who will fly one is Carter Harman, born in Brooklyn in nineteen eighteen, a Princeton graduate in music composition. In the Army Air Forces he becomes a flight instructor on biplanes. Then an officer asks for volunteers, men under a hundred fifty pounds, to learn to fly helicopters. Harman, who weighed about a hundred twenty-five pounds when he enlisted, volunteers. In October nineteen forty-three, at the Sikorsky plant in Connecticut, he becomes, he later said, the seventh Army pilot to fly a helicopter solo.",
  [C("k27_jungle", 330.3)], dict(kind="normal")),
 ("Then comes the journey. By Harman's count, six dismantled helicopters leave on cargo planes, and only four reach India. Other accounts give other numbers. One transport crashes in a storm. In India, mechanics assemble the machines outdoors, in heat and dust, with few tools. In March, a helicopter crashes on a flight there, and one of the four helicopter pilots is killed. Another is wounded, flying a different plane. By April, Harman is the only qualified helicopter pilot in the whole theater.",
  [C("k27_air", 141.7)], dict(kind="tense")),

 # ---------------- III. APRIL 21 ----------------
 ("Then, April twenty-first.",
  [G("chapter", case="APRIL 21–25, 1944", n="III", t="SEND THE EGGBEATER")], dict(gap=1.0, kind="calm")),
 ("On April twenty-first, an L-one liaison plane, flown by an Air Commando sergeant, is carrying three British soldiers away from the fighting, wounded or sick, when, by most accounts, Japanese ground fire hits it. The sergeant crash-lands in a rice paddy, deep inside enemy territory. The four men crawl and climb into the jungle, and hide. Japanese soldiers search around the wreck, and pass so close, the sergeant said later, that the men could have reached out and touched them. Another American plane flies over and drops a note: move up the mountain, Japanese nearby.",
  [C("k27_jungle", 26.6)], dict(kind="tense")),
 ("A light plane spots them, and finds the only place nearby where a plane can land, a sandbar on a river. But the wounded men cannot reach it, and a ground rescue is days away. Planes drop supplies and messages, aiming at a white parachute the sergeant has spread out as a marker. By one account, the wounded men grow much worse. From the Air Commando strip, Aberdeen, the call goes out: send the eggbeater, the crews' nickname for the helicopter. Harman is hundreds of miles away, in India.",
  [C("k27_jungle", 60.2)], dict(kind="normal")),
 ("The helicopter can fly about a hundred miles on its fuel. The Air Force history office counts more than seven hundred miles from his base to the rescue site, though other accounts say about five hundred. The route crosses mountains up to five thousand feet, right at the machine's limit. Harman strips it down, puts four cans of extra fuel in the passenger seat, and sets out, landing again and again to refill. By his own account, it takes about twenty-four hours to reach Taro, in northern Burma, where mechanics fit an extra tank. Then he flies on another hundred twenty-five miles. He lands at Aberdeen on the morning of April twenty-fifth.",
  [C("k27_jungle", 414.5)], dict(kind="drive")),
 ("Here is that distance, in numbers.",
  [G("stat", a="700+ MILES", b="AIR FORCE COUNT, BASE IN INDIA TO THE RESCUE SITE IN BURMA · OTHER ACCOUNTS SAY ABOUT 500 · A YR-4B WITH ABOUT 100 MILES OF RANGE · 600 MILES TO TARO · ABERDEEN ON THE MORNING OF APRIL 25", c=SRC_AF)], dict(kind="slow")),

 # ---------------- IV. THE SANDBAR ----------------
 ("The sandbar.",
  [G("chapter", case="APRIL 25, 1944", n="IV", t="THE SANDBAR")], dict(gap=1.0, kind="calm")),
 ("At Aberdeen, Harman learns the plan. A river nearby has a sandbar big enough for light planes. The helicopter cannot lift all four men at once. It can carry one passenger at a time from a clearing near their hiding place to the sandbar, where an L-five will take each man on to Aberdeen. Four men means four trips. And the heat is the enemy. By one account, the temperature is over a hundred degrees, and the thin, hot, humid air robs the engine of power. Harman said the helicopter was exceedingly vulnerable to gunfire.",
  [C("k27_supply", 0.0)], dict(kind="normal")),
 ("An L-five leads him to the clearing. The sergeant, who has never seen a helicopter, comes out of the trees. Harman later reported that he went crazy at the sight of it. The helicopter lifts the most seriously injured British soldier, straining and shaking in the heat, and carries him to the sandbar. Harman goes back, and brings out a second.",
  [C("k27_jungle", 89.0)], dict(kind="drive")),
 ("Then, as he lands on the sandbar with the second man, the engine seizes. It has overheated, and it will not start. Harman has to spend the night there. In the jungle, the sergeant said later, he and one British soldier heard patrols moving all around them, and did not sleep. Harman wonders, as he recalled it, whether this is the night the Japanese overrun them.",
  [C("k27_supply", 32.2)], dict(kind="tense")),

 # ---------------- V. THE LAST TRIPS ----------------
 ("The last trips.",
  [G("chapter", case="APRIL 26, 1944", n="V", t="THE LAST TRIPS")], dict(gap=1.0, kind="calm")),
 ("The next morning, the engine starts. Harman flies back to the clearing, and carries out the third British soldier. Then he goes in for the sergeant. As he comes down, soldiers burst out of the trees a thousand feet away, waving rifles. It is too late, Harman thinks. The sergeant climbs aboard. The helicopter, threatening to seize again, sinks back toward the jungle. Then Harman finds full power, and climbs away.",
  [C("k27_air", 208.7)], dict(kind="punch")),
 ("Back at Aberdeen, they learn who the soldiers were. They were Chindits, British troops who had broken through the jungle to rescue their own. Harman never saw a Japanese soldier. Four men, four trips, one passenger at a time, over about two days.",
  [G("doc", header="CARTER HARMAN, AS QUOTED BY DEFENSE MEDIA NETWORK, 2022", title="WE WERE ESCAPING FROM OUR OWN GUYS", tsize=62, body="When I bounded off the ground with [the sergeant] on board, we were escaping from our own guys.", source=SRC_DMN)], dict(kind="normal")),

 # ---------------- VI. WHAT THE RECORDS SAY ----------------
 ("What the records say.",
  [G("chapter", case="THE SOURCES", n="VI", t="WHAT THE RECORDS SAY")], dict(gap=1.0, kind="calm")),
 ("For a famous first, the record is thinner than you might expect. The dates differ. The Air Force history office says Harman completed the rescue on April twenty-fifth. Several accounts put the flights on the twenty-fifth and twenty-sixth. The Sikorsky archives say the twenty-sixth and twenty-seventh. And the Army's medical history says that on April twenty-third, Harman took the helicopter to pick up the stranded party.",
  [G("timeline", kicker="BURMA, APRIL 1944 · THE SOURCES DISAGREE ON THE DATES", title="WHO SAYS WHEN", events=[dict(y="APR 21", t="L-1 crashes; four men hide"), dict(y="APR 23", t="Army medical history: Harman's mission"), dict(y="APR 25", t="Harman reaches Aberdeen; Air Force: done"), dict(y="APR 26", t="Several accounts: the last trips"), dict(y="APR 27", t="Sikorsky archives: the last day")], active=2, footer="DATES DIFFER BETWEEN SOURCES")], dict(kind="slow")),
 ("The details differ, too. Some accounts say all three soldiers were wounded. One says two were wounded and the third had malaria. One account puts the stretcher inside the cabin, another strapped outside. Several accounts name the American pilot. None of the sources we found names the three British soldiers, and one historian writes that nobody ever wrote their names down. How many more rescues followed depends on the source. One says Harman flew fifteen more evacuations. Alison recalled twenty by the Air Commando helicopters. Harman himself, in one account, recalled a handful of later flights and called them routine. And almost every detail of those days comes from recollections, given decades later, by a few men who were there. Several accounts draw on one author's interviews, and that author calls the record of the final phase vague, both Harman's memory and the official one.",
  [C("k27_supply", 172.0)], dict(kind="normal")),
 ("A word about first. The Air Force calls this the first helicopter combat rescue. The Army's medical history calls it the first Army helicopter medical evacuation mission. A rescue in the Naga Hills, in January nineteen forty-five, is sometimes wrongly cited as the first. And a hoist rescue from a grounded barge in Long Island Sound, often called a first, came after the war, in November nineteen forty-five.",
  [C("k27_air", 234.9)], dict(kind="normal", tag=("FORD FILM, SIKORSKY HELICOPTER DEMONSTRATION, ABOUT 1943 · UNITED NEWS, MAY 1944", "ILLUSTRATIVE · NOT THE RESCUE · NOT LONG ISLAND SOUND"))),

 # ---------------- VII. WHAT CHANGED ----------------
 ("Last, what changed.",
  [G("chapter", case="1944 – TODAY", n="VII", t="WHAT CHANGED")], dict(gap=1.0, kind="calm")),
 ("Word spread. The commander of the Eastern Air Command asked for six helicopters, to rescue five of his pilots who had crashed where no one could reach them, and for similar missions. In the spring of nineteen forty-five, helicopters evacuated sick and wounded men of an infantry combat team and a division from remote mountain sites on Luzon, in the Philippines. But the helicopters in Burma did not last. Accounts differ on why: one says the last was damaged beyond repair, another that they were stored for the monsoon, a third that spare parts ran out.",
  [C("k27_jungle", 109.1)], dict(kind="normal", tag=("U.S. ARMY FILM · INFANTRY IN BURMA, JANUARY 1945", "ILLUSTRATIVE · NOT LUZON · NOT THE HELICOPTERS"))),
 ("The Army's medical history says that when the Korean War began, in nineteen fifty, the Army Medical Service still had no helicopter ambulance units, and that Korea brought the first systematic use of helicopters to evacuate wounded men from the battlefield. In Vietnam, they became the Dust Off crews.",
  [C("k27_air", 258.6)], dict(kind="normal", tag=("FORD FILM, SIKORSKY HELICOPTER DEMONSTRATION, ABOUT 1943", "ILLUSTRATIVE · NOT KOREA · NOT VIETNAM · NOT AN AMBULANCE HELICOPTER"))),
 ("As for Harman, he was awarded the Distinguished Flying Cross. He left the service as a captain in nineteen forty-five, and went back to music, as a writer and critic for The New York Times and Time magazine, and as a record producer. He died in Vermont in January two thousand seven, at eighty-eight. The question he asked himself that day, as he later told it, was whether the engine and the helicopter would hold together, for a job harder than anything they had been designed for.",
  [C("k27_air", 277.1)], dict(kind="calm", tag=("FORD FILM, ABOUT 1943 · COAST GUARD HELICOPTER DEMONSTRATION, NEWSREEL, JAN. 1945", "ILLUSTRATIVE · NOT BURMA · NOT HARMAN"))),
 ("Next time on KEPT ALIVE: another story of how medicine keeps people alive under pressure.",
  [C("k27_jungle", 141.1)], dict(kind="calm")),
 ("This has been KEPT ALIVE: more stories from American medical history.",
  [C("k27_supply", 104.8)], dict(kind="calm")),
 ("For education only. This is not medical advice. If you have a health concern, talk to a doctor.",
  [G("end", title="KEPT ALIVE", sub="FOR EDUCATION ONLY · NOT MEDICAL ADVICE")], dict(kind="calm")),
]
LINES = [l for l in LINES if l[0]]

# ---- pauses: relay QA needs narration >= 12 dB over the pauses -> music-only gaps of 1.9 s (as 014-026)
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
    out.append(("two thousand seven", "2007"))
    return out
DISPLAY = _years() + [
 ("a hundred twenty-five pounds", "125 pounds"), ("a hundred fifty pounds", "150 pounds"), ("a hundred twenty-five miles", "125 miles"), ("hundred twenty-five miles", "125 miles"),
 ("more than seven hundred miles", "more than 700 miles"), ("about a hundred miles", "about 100 miles"), ("over a hundred degrees", "over 100 degrees"), ("a hundred light L-five", "100 light L-5"),
 ("five thousand feet", "5,000 feet"), ("a thousand feet", "1,000 feet"), ("twenty-four hours", "24 hours"), ("twenty L-one", "20 L-1"), ("about five hundred", "about 500"), ("L-one", "L-1"), ("L-five", "L-5"),
 ("April twenty-first", "April 21"), ("April twenty-third", "April 23"), ("April twenty-fifth", "April 25"), ("April twenty-sixth", "April 26"), ("twenty-sixth and twenty-seventh", "26th and 27th"),
 ("twenty-fifth and twenty-sixth", "25th and 26th"), ("twenty-fifth", "25th"), ("twenty-first", "21st"), ("March fifth", "March 5"), ("fifteen more evacuations", "15 more evacuations"),
 ("eighty-eight", "88"), ("four trips", "4 trips"), ("Four trips", "4 trips"), ("six helicopters", "6 helicopters"), ("six dismantled", "6 dismantled"), ("five of his pilots", "5 of his pilots"),
 ("Four men", "4 men"), ("four men", "4 men"), ("four cans", "4 cans"), ("four helicopter pilots", "4 helicopter pilots"), ("fifteen", "15"),
]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
# hard terms (respell for TTS in tts_spec only if the voice mispronounces): Harman = "HAR-mun"; Lalaghat not spoken; Chindits = "CHIN-dits"; Sikorsky = "sih-KOR-skee"; Cochran = "KOCK-run"; Alison = "AL-ih-sun"; Taro = "TAH-roh"; Luzon = "loo-ZON"; Naga = "NAH-gah"; Burma; Wright Field; Eastern Air Command

# ---- on-screen labels (per footage key). NONE of the clips shows the rescue itself.
_TAG = {
 "air":    ("U.S. ARMY AIR FORCES, FORD AND NEWSREEL FILMS, ABOUT 1941-45", "ILLUSTRATIVE · NOT THE RESCUE · NOT HARMAN'S HELICOPTER · NO FILM OF THE RESCUE IN OUR SET"),
 "jungle": ("U.S. ARMY AND NEWSREEL FILMS · BURMA, 1944-45", "ILLUSTRATIVE · NOT THE RESCUE · NOT THESE MEN"),
 "supply": ("U.S. ARMY FILMS · STILWELL ROAD AND BURMA ROAD, 1944-45", "ILLUSTRATIVE · NOT THE RESCUE · NOT THE PLACE NAMED"),
}
for _i, (_t, _s, _o) in enumerate(LINES):
    for _sh in _s:
        if _sh[0].startswith("k27_"):
            LINES[_i] = (_t, _s, dict(_o, tag=_o.get('tag') or _TAG[_sh[0][4:]])); break

# ---- moving background under cards (frozen-picture gate): spare tail of each composite, see footage_plan.md (offsets patched by plan_offsets.py apply)
_BGS = [("k27_air", 305.3), ("k27_jungle", 149.4), ("k27_supply", 111.9)]  # per-card spare offsets: base + 7.5 s * (use number of that composite)
_n = 0; _use = {}
def _bg(_c):
    _k = _use.get(_c, 0); _use[_c] = _k + 1
    return (_c, round(dict(_BGS)[_c] + 7.5 * _k, 1))   # a different spare offset for every card of one composite
for _i, (_t, _s, _o) in enumerate(LINES):
    _new = []
    for _sh in _s:
        if _sh[0].startswith("g:"):
            _c = "k27_supply" if _sh[0] == "g:timeline" else _BGS[_n % len(_BGS)][0]
            if _sh[0] != "g:timeline": _n += 1
            _sh = (_sh[0], _sh[1], dict(_sh[2], bg=_bg(_c)))
        _new.append(_sh)
    LINES[_i] = (_t, _new, _o)

META = dict(
    case=CASE, label="KEPT ALIVE · WAR MEDICINE", title="The First Helicopter Rescue",
    hint="Burma, Carter Harman, Harman, Air Commando, Cochran, Alison, Chindits, Sikorsky, Wright Field, Broadway, Aberdeen, Taro, Lalaghat, Naga Hills, Luzon, Eastern Air Command, Long Island Sound, Princeton, New York Times, Time, Vermont, eggbeater, YR-4B, L-5, L-1, Distinguished Flying Cross, Dust Off",
    imgs={},
    mute_nat=sorted({sh[0] for _l in LINES for sh in _l[1] if not sh[0].startswith(("g:", "img:"))}),
    training=[],
    credit=("Archival film (public domain, U.S. National Archives / U.S. Army / U.S. Army Air Forces / Ford Motor Company / United News via the Internet Archive): see description. Footage is illustrative and marked on screen; no film of the 1944 rescue is shown. Sources of facts: Dorland and Nanney, Dust Off (U.S. Army Center of Military History, 1982); U.S. Air Force history office (AFLCMC); Air & Space Magazine; Defense Media Network; HistoryNet."
            r"\NAppearance of U.S. government visual information does not imply endorsement. KEPT ALIVE is an independent channel, not affiliated with any government agency."
            r"\NFor education only. This is not medical advice."),
)
