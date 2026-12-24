# KEPT ALIVE · WAR MEDICINE · EP 29 — THE SAVE: Okinawa, 1945 — Pfc. Desmond T. Doss, company aidman, the 400-foot escarpment, and the number 75 (named: Desmond T. Doss; Cecil L. Gornto, Ralph E. Baker, Carl B. Bentley, Kenneth L. Phillips, Onless C. Brister (statement authors); Edwin H. Randle, John R. Hodge; Harry S. Truman)
# Each entry: (vo_text, shots, opts). shot: C(clip, start) | G(graphic, **opts) | I(img). opts: gap, tag, kind (calm|punch|tense|slow|drive|question)
# SOURCES (all opened 2026-12-24 via the web relay, see sources.md claim -> page):
#   [CIT] Medal of Honor citation, Pfc. Desmond T. Doss (Congressional Medal of Honor Society page, wayback copy; full text also in [NWW]; National Archives record via DocsTeach);
#   [AMY] Katie Lange, "Pfc. Desmond Doss: The unlikely hero behind 'Hacksaw Ridge'", army.mil, 28 Feb 2017 (wayback copy);
#   [NWW] Kali Martin, "Private First Class Desmond Thomas Doss Medal of Honor", The National WWII Museum, 12 Oct 2020 (wayback copy);
#   [DVB] Marc Leepson, "Desmond Thomas Doss", Dictionary of Virginia Biography, Library of Virginia (2015);
#   [LOC] Owen Rogers, Library of Congress Veterans History Project blog, Aug 2016;
#   [DT] National Archives records on DocsTeach: Gornto, Baker, Bentley, Phillips, Brister statements; Randle endorsement (24 Jun 1945); Hodge approval (5 Jul 1945); photo 111-SC-438144.
# FOOTAGE: placeholders k29_* (composites to be built at FINISH from National Archives / Navy / Army films on archive.org; windows in footage_plan.md). NO film of Doss, of the escarpment fight or of a dated event is in our set: EVERY clip is ILLUSTRATIVE and chipped. Stills: NARA photo 111-SC-438144 (Doss, 15 May 1945).
C = lambda i, s, **k: (str(i), s, k)
G = lambda name, **k: ("g:" + name, 0, k)
I = lambda key, **k: ("img:" + key, 0, k)
CASE = "WAR MEDICINE · EP 29"
S = "<span style=\"color:#D63A2F\">{}</span>"
SRC_CIT = "SOURCE: MEDAL OF HONOR CITATION, PFC. DESMOND T. DOSS (1945)"
SRC_DVB = "SOURCE: DICTIONARY OF VIRGINIA BIOGRAPHY (LIBRARY OF VIRGINIA)"
SRC_NWW = "SOURCE: THE NATIONAL WWII MUSEUM, 2020"
SRC_AMY = "SOURCE: ARMY.MIL, FEB 28 2017"
SRC_DT = "SOURCE: NATIONAL ARCHIVES (DOCSTEACH)"

LINES = [
 # ---------------- COLD OPEN ----------------
 ("Okinawa, nineteen forty-five. A cliff four hundred feet high. American soldiers reach the top, and then artillery, mortar and machine-gun fire crashes in. The Medal of Honor citation says it inflicts approximately seventy-five casualties and drives the others back. One man stays. He is a medic who will not carry a weapon, and, by the Army's account, he spends several hours up there with the wounded, lowering them down the face of the cliff, one at a time.",
  [C("k29_ok", 0.0)], dict(kind="punch")),
 ("His name is Desmond Doss. You may know him from a movie. This is the story from the records: his Medal of Honor citation, the statements that backed it, files at the National Archives, and the Army's own article. It is also a story about a number, seventy-five, and about how the man who was there estimated the number at fifty. Where the sources disagree, we will tell you.",
  [I("doss", zoom="in")], dict(kind="tense")),
 ("Okinawa, nineteen forty-five.",
  [G("title", kicker=CASE, title="OKINAWA 1945", sub="THE ESCARPMENT · " + S.format("ONE MEDIC"), size=150)], dict(kind="drive", gap=2.0)),

 # ---------------- I. THE OBJECTOR ----------------
 ("First, the objector.",
  [G("chapter", case="1919 – 1942", n="I", t="THE OBJECTOR")], dict(gap=1.0, kind="calm")),
 ("Desmond Thomas Doss is born on February seventh, nineteen nineteen, in Lynchburg, Virginia, and raised in the Seventh-day Adventist church. By the Virginia state biography, he leaves school after one year of high school, and in nineteen forty-one he starts work as a ship joiner at the Newport News shipyard. When the war comes, his faith and his shipyard job could keep him out of uniform. He is offered a deferment, and joins the Army anyway. He says later that he felt it was an honor to serve his country according to the dictates of his conscience.",
  [C("k29_tr", 0.0)], dict(kind="normal")),
 ("He will not kill, and he will not bear arms, and he wants to serve. The Library of Congress explains the difference. A man classified as a conscientious objector, one-O, does not serve in the military at all. A man in the noncombatant category, one-A-O, does. The Library of Congress says he registered for the draft on those terms: convictions that forbid taking part in war as a combatant, but permit military service in a noncombat status. He asks for medical duty. And he prefers a different phrase for himself: a conscientious cooperator.",
  [C("k29_tr", 24.0)], dict(kind="normal")),
 ("Boot camp is hard. The Army's own article says recruits throw shoes at him while he prays, and try to get him transferred out. The National WWII Museum adds that officers try to have him discharged for mental illness, and that one tries to have him court-martialed for refusing to hold a rifle. Doss refuses the discharge, saying he cannot accept it because of his religion. In the end they give up. He also keeps Saturday as his Sabbath, and, the Virginia biography says, he does not eat meat.",
  [C("k29_tr", 50.0)], dict(kind="normal")),

 # ---------------- II. THE AIDMAN ----------------
 ("Next, the aidman.",
  [G("chapter", case="1944 – 1945", n="II", t="THE AIDMAN")], dict(gap=1.0, kind="calm")),
 ("Doss becomes a company aidman in the medical detachment of the three hundred seventh Infantry Regiment, seventy-seventh Infantry Division. In July nineteen forty-four, the division fights on Guam. Then comes Leyte, in the Philippines, where, by the Virginia biography and the Library of Congress, he earns a Bronze Star, and the museum says he earned one on Guam as well. By then, the sources say, the men who mocked him have changed their minds. One of them, Captain Jack Glover, who had wanted Doss out of the unit, says in a documentary quoted by the Army that Doss was one of the bravest persons alive, and that having him end up saving his life was the irony of the whole thing.",
  [C("k29_pac", 0.0)], dict(kind="normal")),

 # ---------------- III. THE ESCARPMENT ----------------
 ("The escarpment.",
  [G("chapter", case="APRIL 29, 1945", n="III", t="THE ESCARPMENT")], dict(gap=1.0, kind="calm")),
 ("On April twenty-ninth, nineteen forty-five, the three hundred seventh Infantry moves into the line on Okinawa, in one of the last large battles of the Pacific war. Its objective is the Maeda Escarpment, a cliff about four hundred feet high. The museum's history says the top thirty-five feet overhang, so men climb cargo nets to reach the summit. Soldiers nickname it Hacksaw Ridge. The Japanese defenders have spent years digging in, in a maze of tunnels and caves.",
  [C("k29_ok", 30.0)], dict(kind="normal")),
 ("In the museum's account, Doss has taken off anything that marks him as a medic, because the Japanese know that taking out one medic can mean losing the men he would have treated. He goes forward unarmed. Over several days he treats the wounded under fire.",
  [C("k29_ok", 60.0)], dict(kind="tense")),

 # ---------------- IV. THE ROPE ----------------
 ("The rope.",
  [G("chapter", case="MAY 1945", n="IV", t="THE ROPE")], dict(gap=1.0, kind="calm")),
 ("Then comes the day the citation describes. As the troops gain the summit, a heavy concentration of artillery, mortar and machine-gun fire crashes into them. Private First Class Doss, it says, refuses to seek cover. He remains in the fire-swept area with the many stricken, carrying them one by one to the edge of the escarpment, and lowering them on a rope-supported litter down the face of the cliff to friendly hands.",
  [G("doc", header="MEDAL OF HONOR CITATION · PFC. DESMOND T. DOSS", title="ONE BY ONE", tsize=72, body="\"Pfc. Doss refused to seek cover and remained in the fire-swept area with the many stricken, carrying them one by one to the edge of the escarpment and there lowering them on a rope-supported litter down the face of a cliff to friendly hands.\"", source=SRC_CIT)], dict(kind="drive")),
 ("The Army's article says it goes on for several hours, and that after each man was lowered, Doss reportedly said, Dear God, let me get just one more man. The museum says he used a special knot he knew. Years later he explained it simply: they had no way of getting back, and he could not leave them up there. He was the only medical corpsman with them. Accounts disagree on the day. The citation gives no date for it. The museum puts it around May fifth, when the order came to fall back. The Army's article says about a week into the fight, and that it was his Sabbath. The Virginia biography places it on the first day of the fighting. May fifth, nineteen forty-five, was a Saturday.",
  [C("k29_ok", 90.0)], dict(kind="normal")),
 ("Now, the number. Many accounts say Doss saved seventy-five men. The citation uses seventy-five for something else: the approximate casualties the barrage inflicted. The Virginia biography reports what Doss said later. His commanding officer wanted to credit him with saving a hundred lives. Doss estimated fifty. They compromised on seventy-five. We cannot check any of these against a count. But the figure in the legend may be a compromise, and the man at the center thought it was smaller.",
  [G("stat", a="75 OR 50?", b="CITATION: ABOUT 75 CASUALTIES · LATER ACCOUNTS: 75 RESCUED · DOSS, PER VIRGINIA BIOGRAPHY: ABOUT 50 · HIS COMMANDER WANTED 100 · THEY SETTLED ON 75", c=SRC_DVB)], dict(kind="slow")),

 # ---------------- V. THE NEXT DAYS ----------------
 ("The days after.",
  [G("chapter", case="MAY 2 – 5, 1945", n="V", t="THE DAYS AFTER")], dict(gap=1.0, kind="calm")),
 ("He keeps going. The citation lists more. On May second, he rescues a wounded man two hundred yards in front of the lines, under heavy rifle and mortar fire. Two days later, four men are cut down assaulting a defended cave. Doss advances to within eight yards of the cave mouth, dresses their wounds, and makes four separate trips under fire to get them out.",
  [C("k29_ok", 120.0)], dict(kind="normal")),
 ("On May fifth, the citation says, he braves shelling to reach an artillery officer. He bandages him, moves him to a spot with some protection from small-arms fire, and, while shells fall close by, administers plasma. Later that day, an American is severely wounded by fire from a cave, twenty-five feet from the enemy position. Doss crawls to him, gives aid, and carries him a hundred yards to safety.",
  [C("k29_ok", 150.0)], dict(kind="drive")),

 # ---------------- VI. THE NIGHT OF MAY 21 ----------------
 ("The night of May twenty-first.",
  [G("chapter", case="MAY 21, 1945", n="VI", t="THE NIGHT ATTACK")], dict(gap=1.0, kind="calm")),
 ("On the night of May twenty-first, near Shuri, Doss stays in the open while the rest of his company takes cover, giving aid to the injured, until a grenade explosion seriously wounds him in the legs. The citation says that rather than call another aidman out of cover, he cares for his own injuries, and waits five hours before litter bearers reach him. The Virginia biography dates the same night attack to May twelfth. We follow the citation.",
  [C("k29_ok", 180.0)], dict(kind="tense")),
 ("They start carrying him toward cover. An enemy tank attack catches the three of them. Doss sees a more critically wounded man nearby, crawls off the litter, and tells the bearers to take that man first. While he waits for them to come back, he is hit again, in the arm. The citation says he binds a rifle stock to the arm as a splint, and crawls three hundred yards over rough ground to the aid station.",
  [C("k29_ok", 210.0)], dict(kind="drive")),
 ("There is confusion about where he is, and the Army's article says he is reported dead. The news reaches Lynchburg, and makes the front page. Doss clears it up by writing to his mother.",
  [I("doss", zoom="out")], dict(kind="normal")),

 # ---------------- VII. THE MEDAL ----------------
 ("The paper trail.",
  [G("chapter", case="JUNE – OCTOBER 1945", n="VII", t="THE MEDAL")], dict(gap=1.0, kind="calm")),
 ("A Medal of Honor needs witnesses, and the National Archives holds some of their statements. First Lieutenant Cecil Gornto, whose platoon Doss served with as a medic, writes his on June eighteenth. Technician Fifth Grade Ralph Baker gives an affidavit the same day, about what Doss did after he was himself wounded. Private First Class Carl Bentley gives another. Lieutenants Kenneth Phillips and Onless Brister describe the aid he gave, in Brister's case from April twenty-ninth to May eighth.",
  [G("doc", header="NATIONAL ARCHIVES · RG 338 · STATEMENTS SUPPORTING THE MEDAL", title="FIVE WITNESSES", tsize=68, body="Lt. Cecil L. Gornto · Tech 5 Ralph E. Baker · Pfc. Carl B. Bentley · Lt. Kenneth L. Phillips · Lt. Onless C. Brister", source=SRC_DT)], dict(kind="normal")),
 ("On June twenty-fourth, the division commander, Brigadier General Edwin Randle, endorses the recommendation. The National Archives description quotes it: no matter how heavy the fire he remained and cared for the wounded regardless of consequences or danger. On July fifth, Lieutenant General John Hodge, commanding the twenty-fourth Corps, approves it, and it goes on to the commander of Tenth Army.",
  [C("k29_tr", 80.0)], dict(kind="normal")),
 ("On October twelfth, nineteen forty-five, Doss is brought to the White House, and President Harry Truman places the medal around his neck. By the museum's account, Truman tells him: I'm proud of you. You really deserve this. I consider this a greater honor than being president. Doss, promoted to corporal, is one of fifteen men decorated that day. He is the first conscientious objector to receive the Medal of Honor, and, the museum says, the only one in World War II. By war's end, the Library of Congress says, he also holds the Purple Heart with two Oak Leaf Clusters and a Bronze Star with an Oak Leaf Cluster, all without taking the life of another human being.",
  [I("doss", zoom="in")], dict(kind="drive")),
 ("The wounds do not end with the war. The Virginia biography says he spends about six years in military and Veterans hospitals, and was never able to work full-time again. The Army says he dies in two thousand six, at eighty-seven. The Army says he was always proud of his service, and called being a medic the most rewarding work there is. He once said he received the medal because he kept the Golden Rule, from the Gospel of Matthew: All things whatsoever ye would that men should do to you, do ye even so to them.",
  [C("k29_pac", 40.0)], dict(kind="slow")),
 ("Some of this story is documents, and some is legend. The documents say a medic stayed with the wounded under fire, got them down a cliff, and kept working after he was hurt himself. The legend adds a count. Even the man at the center put it lower. What does not need a number is the part the records agree on.",
  [G("stat", a="75?", b="THE NUMBER IS DEBATED · THE RECORDS AGREE HE STAYED WITH THE WOUNDED UNDER FIRE", c=SRC_CIT)], dict(kind="slow")),
 ("Next time on KEPT ALIVE: another true story of people carrying the wounded out of danger.",
  [C("k29_ok", 240.0)], dict(kind="calm")),
 ("This has been KEPT ALIVE: more stories from American medical history.",
  [C("k29_pac", 80.0)], dict(kind="calm")),
 ("For education only. This is not medical advice. If you have a health concern, talk to a doctor.",
  [G("end", title="KEPT ALIVE", sub="FOR EDUCATION ONLY · NOT MEDICAL ADVICE")], dict(kind="calm")),
]
LINES = [l for l in LINES if l[0]]

# ---- pauses: relay QA needs narration >= 12 dB over the pauses -> music-only gaps of 1.9 s (as 014-028)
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
    out += [("nineteen nineteen", "1919"), ("two thousand six", "2006")]
    return out
DISPLAY = _years() + [
 ("four hundred feet", "400 feet"), ("thirty-five feet", "35 feet"), ("seventy-five", "75"), ("a hundred lives", "100 lives"), ("fifty", "50"),
 ("two hundred yards", "200 yards"), ("eight yards", "8 yards"), ("twenty-five feet", "25 feet"), ("a hundred yards", "100 yards"), ("three hundred yards", "300 yards"),
 ("five hours", "5 hours"), ("three hundred seventh", "307th"), ("seventy-seventh", "77th"), ("twenty-fourth Corps", "24th Corps"), ("eighty-seven", "87"),
 ("six years", "6 years"), ("fifteen men", "15 men"), ("May twenty-first", "May 21"), ("May twelfth", "May 12"), ("May second", "May 2"), ("May fifth", "May 5"), ("May eighth", "May 8"),
 ("April twenty-ninth", "April 29"), ("June eighteenth", "June 18"), ("June twenty-fourth", "June 24"), ("July fifth", "July 5"), ("October twelfth", "October 12"), ("February seventh", "February 7"),
]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
# hard terms: Doss; Okinawa = "oh-kee-NAH-wah"; Maeda = "MY-eh-dah"; Shuri = "SHOO-ree"; Urasoe; Gornto = "GOR-no"; Brister; Randle; Hodge; Lynchburg; Seventh-day Adventist; Leyte = "LAY-tay"; Guam = "gwahm"; Newport News.

# ---- on-screen labels (per footage key). NONE of the clips shows Doss, the escarpment fight or a dated event.
_TAG = {
 "ok":  ("U.S. NAVY AND ARMY FILMS · OKINAWA, 1945 (NATIONAL ARCHIVES)", "ILLUSTRATIVE · NOT THE MAEDA ESCARPMENT · NOT DOSS · NOT THESE MEN"),
 "pac": ("U.S. NAVY AND ARMY FILMS · GUAM AND LEYTE, 1944 (NATIONAL ARCHIVES)", "ILLUSTRATIVE · NOT THE 307TH INFANTRY · NOT DOSS"),
 "tr":  ("U.S. ARMY FILMS · 1942-1945 (NATIONAL ARCHIVES)", "ILLUSTRATIVE · NOT DOSS · NOT HIS UNIT"),
}
for _i, (_t, _s, _o) in enumerate(LINES):
    for _sh in _s:
        if _sh[0].startswith("k29_"):
            LINES[_i] = (_t, _s, dict(_o, tag=_o.get('tag') or _TAG[_sh[0][4:]])); break

# ---- moving background under cards (frozen-picture gate): spare tail of each composite, see footage_plan.md
_BGS = [("k29_ok", 300.0), ("k29_pac", 120.0), ("k29_tr", 110.0)]  # per-card spare offsets: base + 7.5 s * (use number of that composite)
_n = 0; _use = {}
def _bg(_c):
    _k = _use.get(_c, 0); _use[_c] = _k + 1
    return (_c, round(dict(_BGS)[_c] + 7.5 * _k, 1))
for _i, (_t, _s, _o) in enumerate(LINES):
    _new = []
    for _sh in _s:
        if _sh[0].startswith("g:"):
            _c = _BGS[_n % len(_BGS)][0]
            if _sh[0] != "g:timeline": _n += 1
            _sh = (_sh[0], _sh[1], dict(_sh[2], bg=_bg(_c)))
        _new.append(_sh)
    LINES[_i] = (_t, _new, _o)

META = dict(
    case=CASE, label="KEPT ALIVE · WAR MEDICINE", title="Okinawa, 1945",
    hint="Doss, Desmond Doss, Desmond Thomas Doss, Okinawa, Maeda Escarpment, Hacksaw Ridge, Urasoe-Mura, Shuri, Lynchburg, Virginia, Seventh-day Adventist, Newport News, Guam, Leyte, Bronze Star, Medal of Honor, Gornto, Baker, Bentley, Phillips, Brister, Randle, Hodge, Truman, National Archives, Library of Congress, aidman, litter",
    imgs={"doss": "/home/claude/imgs/doss_111-SC-438144.c.jpg"},
    mute_nat=sorted({sh[0] for _l in LINES for sh in _l[1] if not sh[0].startswith(("g:", "img:"))}),
    training=[],
    credit=("Archival film (public domain, U.S. National Archives via the Internet Archive): see description. Footage is illustrative and marked on screen; no film of Desmond Doss or of the escarpment fight is shown. Photo: U.S. Army Signal Corps, 111-SC-438144 (National Archives). Sources of facts: Medal of Honor citation; army.mil (2017); The National WWII Museum (2020); Dictionary of Virginia Biography (Library of Virginia); Library of Congress Veterans History Project; National Archives records (RG 338)."
            r"\NAppearance of U.S. government visual information does not imply endorsement. KEPT ALIVE is an independent channel, not affiliated with any government agency."
            r"\NFor education only. This is not medical advice."),
)
