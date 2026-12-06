# KEPT ALIVE · THE SAVE 016 — Mike Novosel: the glaucoma pilot, Dust Off, 2 Oct 1969 (a day of flying that totalled 11 hours), and the father and son who rescued each other
# Each entry: (vo_text, shots, opts). shot: C(clip, start) | G(graphic, **opts). opts: gap, tag, kind (calm|punch|tense|slow|drive|question)
# Sources: see sources.md (CMH Dust Off 1982 pp.96-98; CMOHS citation; army.mil article 265606 (Jim Hughes, 2023, quoting Novosel's memoir); National Medal of Honor Museum story). Written 2026-12-05 (START run); NOT yet fact-checked by a separate agent -> do that first in the FINISH run.
# Picture plan for the FINISH run: no film of this mission exists -> CMH page crops (doc graphics, as in the s025 Shorts: highlighted pages), NARA Dust Off films NOT yet used (never reuse Dustoffs1969, LC-52112, dust82, 111-LC-54398), archive.org public-domain B-29 film labelled by year, DVIDS Fort Novosel ceremony (2023), 2026 hoist TRAINING labelled "NOT VIETNAM". Every Vietnam-line shot carries a label: year/unit or 'ILLUSTRATIVE · NOT THIS EVENT'.
C = lambda i, s, **k: (str(i), s, k)
G = lambda name, **k: ("g:" + name, 0, k)
CASE = "THE SAVE · 016"
S = "<span style=\"color:#2BB3A3\">{}</span>"
SRC = "SOURCE: DORLAND & NANNEY, DUST OFF (U.S. ARMY CMH, 1982)"

LINES = [
 # ---------------- COLD OPEN ----------------
 ("It is seven in the evening, October second, nineteen sixty-nine, near the Cambodian border in South Vietnam. A helicopter is backing toward a man who is waving near an enemy bunker.",
  [C("k16_open", 0.5)], dict(kind="punch")),
 ("Nine casualties are already on board. The pilot has told his crew to stay low. He is putting as much of the helicopter as he can between the bunker and his men.",
  [C("k16_open", 12.4)], dict(kind="tense")),
 ("Then an enemy soldier stands up in the grass, about thirty feet in front of the ship, and opens fire with an AK-forty-seven, aiming directly at the pilot.",
  [C("k16_open", 22.9)], dict(kind="tense")),
 ("The Army's official history records what the pilot shouted: Aw hell, I'm hit. The aircraft goes out of control and leaps sixty feet into the air. The pilot is in his late forties. His day in the air will total eleven hours. And he puts medicine in his eyes four times a day for glaucoma. His name is Michael Novosel.",
  [G("title", kicker=CASE, title="NOVOSEL", sub="THE " + S.format("DUST OFF") + " PILOT WITH GLAUCOMA", size=230)], dict(kind="drive", gap=2.0)),

 # ---------------- I. TOO SHORT TO FLY ----------------
 ("To understand why he was there, go back to the beginning.",
  [G("chapter", case="1922 – 1945", n="I", t="TOO SHORT TO FLY")], dict(gap=1.0, kind="calm")),
 ("Michael Novosel was born on September third, nineteen twenty-two, in Etna, Pennsylvania, the son of Croatian immigrants. He enlisted in the Army Air Corps in February nineteen forty-one, just months before Pearl Harbor.",
  [C("k16_ww2", 0.5)], dict(kind="calm")),
 ("He wanted to fly, and he was just under the height limit for aviation cadets. The National Medal of Honor Museum says that, according to multiple accounts, his friends carried him to the height check on a stretcher, hoping to catch every fraction of an inch before gravity shrank his spine for the day. He was accepted.",
  [C("k16_ww2", 14.7)], dict(kind="normal")),
 ("By the summer of nineteen forty-five he was flying B-twenty-nine bombers in the Pacific, with the Fifty-eighth Bombardment Wing on Tinian. After Japan surrendered, the museum says, he flew in the flyover at the signing aboard the U.S.S. Missouri, and later flew supply drops to Allied prisoners of war.",
  [C("k16_b29", 0.5)], dict(kind="normal")),
 ("He rose to squadron commander. And he could not drive a car. He wrote that he had flown five different trainers, three pursuits, four transports and four bombers, but could not drive a simple automobile. The museum's historian says that, as a squadron commander with a jeep available, he had to ask a first sergeant to teach him.",
  [C("k16_b29", 19.8)], dict(kind="calm")),

 # ---------------- II. GIVING UP THE RANK ----------------
 ("Then, in the early nineteen sixties, he made a choice that looked like a step down.",
  [G("chapter", case="1960s", n="II", t="GIVING UP THE RANK")], dict(gap=1.0, kind="calm")),
 ("He was a lieutenant colonel in the Air Force Reserve and a commercial airline pilot. The Army's history says that he abandoned a lucrative pilot's job with Southern Airways, and that rank, to serve as an Army pilot in Vietnam, where he joined the Dust Off team.",
  [G("doc", header="U.S. ARMY CENTER OF MILITARY HISTORY · 1982", title="DUST OFF: ARMY AEROMEDICAL EVACUATION IN VIETNAM", tsize=58, body="In 1964 he had abandoned a lucrative pilot's job with Southern Airways and the rank of lieutenant colonel in the Air Force Reserve to serve as an Army pilot in Vietnam, where he joined the Dust Off team.", source=SRC)], dict(kind="normal")),
 ("The National Medal of Honor Museum says he gave up the rank solely for the chance to fly helicopters.",
  [C("k16_heli", 0.5)], dict(kind="calm")),
 ("Dust Off was the call sign of the Army's air ambulances. Their crews flew to wounded soldiers, often under heavy fire, and carried them to medical care. This was Novosel's second tour with Dust Off, this time with the Eighty-second Medical Detachment.",
  [C("k16_heli", 7.4)], dict(kind="normal")),

 # ---------------- III. AN UNLIKELY HERO ----------------
 ("By nineteen sixty-nine, the Army's history says, he seemed an unlikely hero.",
  [G("chapter", case="1969", n="III", t="AN UNLIKELY HERO")], dict(gap=1.0, kind="calm")),
 ("He was in his late forties, a father of four, on his second tour. Four times a day he applied medication to his eyes to treat glaucoma, the condition that had recently kept him from returning to work as a civilian airline pilot.",
  [G("doc", header="U.S. ARMY CENTER OF MILITARY HISTORY · 1982", title="AN UNLIKELY HERO", tsize=62, body="Forty-eight years old and a father of four, he was in his second tour of duty in Vietnam... Four times a day he applied medication to his eyes to treat the glaucoma whose onset had recently prevented him from returning to work as a civilian airline pilot.", source=SRC)], dict(kind="normal")),
 ("He was only back in Vietnam because the Army had granted him a waiver for his condition. The history adds that he stood five feet four inches and weighed less than a hundred and fifty pounds. It says he lacked the physical characteristics of the stereotypical military hero, but possessed qualities that were more important than physical prowess.",
  [C("k16_crew", 0.5)], dict(kind="calm")),
 ("His unit, the Eighty-second Medical Detachment, was stationed at Binh Thuy, in the Delta.",
  [C("k16_aamD", 28.0)], dict(kind="drive")),

 # ---------------- IV. THE CALL ----------------
 ("That morning, part of a South Vietnamese force was already in trouble.",
  [G("chapter", case="OCT 2, 1969 · MORNING", n="IV", t="THE CALL")], dict(gap=1.0, kind="calm")),
 ("A three-company South Vietnamese force moved into an enemy training ground right on the Cambodian border, in Kien Tuong province. The right flank came under intense fire. For the next six hours, U.S. Air Force aircraft and Army gunships tried several times to help the stranded soldiers escape.",
  [C("k16_delta", 7.5)], dict(kind="tense")),
 ("Most of the soldiers who were not hurt retreated about two thousand meters south. Others found their way blocked by high water in swamps and rice paddies. Several of the wounded lay scattered near a group of bunkers and two forts the enemy used for training.",
  [C("k16_delta", 26.4)], dict(kind="normal")),
 ("In the midafternoon, a command helicopter above the battle radioed for a Dust Off ship. The request went to Dust Off eighty-eight. Its aircraft commander was Novosel. His pilot was Warrant Officer Tyrone Chamberlain, the crew chief Specialist Four Joseph Horvath, the medical corpsman Specialist Four Herbert Heinold. They had already flown seven hours of missions that day.",
  [C("k16_crew2", 0.5)], dict(kind="drive")),
 ("The Army's own public affairs account puts the call at about four in the afternoon.",
  [G("stat", a="7 H", b="ALREADY FLOWN THAT DAY WHEN THE CALL CAME", c="DUST OFF 88 · 82D MEDICAL DETACHMENT · CMH 1982; ARMY.MIL 2023")], dict(kind="calm")),

 # ---------------- V. SIX TIMES OUT ----------------
 ("They headed for the border.",
  [G("chapter", case="OCT 2, 1969 · AFTERNOON", n="V", t="SIX TIMES OUT")], dict(gap=1.0, kind="calm")),
 ("The Army's history says that on his first two approaches no one on the ground showed himself. So Novosel circled at a safer range to signal the wounded to get ready. Finally, one soldier found the nerve to stand up in the elephant grass and wave his shirt over his head.",
  [C("k16_huey", 0.5)], dict(kind="tense")),
 ("Novosel dropped the ship into the area and skidded along the ground toward him. The crew scooped him up and took off. After that, by ones and twos, the soldiers waved to the helicopter circling overhead, the one that kept drawing enemy fire. Four soldiers stood up, and Dust Off eighty-eight picked them all up on one approach.",
  [C("k16_huey", 16.2)], dict(kind="drive")),
 ("The history says enemy machine guns killed at least one other soldier as he signaled. At five-thirty, the helicopter set down its first load at the Special Forces camp at Moc Hoa, refueled, and went back.",
  [C("k16_huey", 35.8)], dict(kind="normal")),
 ("The crew chief and the corpsman hung out of both sides of the aircraft on the skids, grabbing people when they could and pulling them inside. Where the elephant grass was too tall to land, they held onto litter straps to reach far enough down.",
  [C("k16_huey", 49.3)], dict(kind="tense")),
 ("Enemy fire knocked out the radio and the airspeed indicator early in the mission. Novosel kept flying. At least six times, enemy fire forced him out of the area. Each time he came back in from a different direction, looking for gaps in the fixed field of fire from the fort and the bunkers.",
  [C("k16_huey", 63.7)], dict(kind="drive")),
 ("Between trips, the history says, he used his helicopter to guide stragglers around the swamps and rice paddies. During the second series of lifts, Air Force F-one-hundreds attacked the enemy with five-hundred-pound bombs and cannon fire while he hovered at a safe range. Then he went back in.",
  [C("k16_huey", 81.1)], dict(kind="normal")),

 # ---------------- VI. THE BACK OF THE HELICOPTER ----------------
 ("Something else was happening in the back of the helicopter.",
  [G("chapter", case="OCT 2, 1969", n="VI", t="THE BACK OF THE HELICOPTER")], dict(gap=1.0, kind="calm")),
 ("The second group of soldiers was seriously wounded. As soon as the ship left the area for Moc Hoa, the corpsman, Specialist Heinold, began tending the more seriously injured, applying basic lifesaving first aid to make sure the wounded were breathing and that the bleeding was held back for the moment.",
  [C("k16_huey", 98.9)], dict(kind="tense")),
 ("During the fifteen-minute flight he also managed to start intravenous injections for the men he thought were low on blood or going into shock.",
  [C("k16_huey", 116.6)], dict(kind="normal")),

 # ---------------- VII. THE LAST TRIP ----------------
 ("The sun was going down.",
  [G("chapter", case="OCT 2, 1969 · DUSK", n="VII", t="THE LAST TRIP")], dict(gap=1.0, kind="calm")),
 ("The Army's history says a pair of AH-one-G Cobra gunships gave the helicopter some covering fire on the last trip. The citation says he flew without gunship cover. At seven o'clock, with nine casualties aboard, Horvath told Novosel a man near a bunker was waving to them.",
  [C("k16_cobra", 0.5)], dict(kind="tense")),
 ("Suspecting something was wrong, Novosel told the crew to stay low and hovered backward toward the man, to keep as much of the airframe as possible between the bunker and his men. Horvath grabbed the soldier's hand and started pulling him in.",
  [C("k16_cobra", 17.8)], dict(kind="tense")),
 ("That was when an enemy soldier stood up in the grass, about thirty feet away, and fired, the history says. Bullets passed on either side of Novosel. One deflected off the sole of his shoe, and plexiglass fragments from the windshield hit his hand. Shrapnel and plexiglass lodged in his right calf and thigh.",
  [C("k16_cobra", 32.2)], dict(kind="punch")),
 ("In pain and disgust, and to warn his copilot, he shouted. The aircraft momentarily went out of control and leaped sixty feet. The soldier Horvath was pulling aboard slipped off the ship, but Horvath held on and pulled him back in. Chamberlain got on the controls with Novosel, and they flew back to Moc Hoa.",
  [C("k16_cobra", 51.6)], dict(kind="drive")),
 ("They shut down the engine, unloaded the wounded, and looked at the helicopter. There were several hits to the rotor system and the cockpit. It could still fly. The crew flew back to Binh Thuy, ending the day after eleven hours in the air.",
  [C("k16_land", 0.5)], dict(kind="calm")),

 # ---------------- VIII. THE COUNT ----------------
 ("Then came the count.",
  [G("chapter", case="THE RESULT", n="VIII", t="THE COUNT")], dict(gap=1.0, kind="calm")),
 ("According to the Army's history, they had evacuated twenty-nine wounded South Vietnamese soldiers, only one of whom died. The Medal of Honor citation counts fifteen extremely hazardous extractions, and says that as a direct result, the lives of twenty-nine soldiers were saved.",
  [G("stat", a="29", b="WOUNDED EVACUATED · ONLY ONE DIED (CMH) · 15 EXTRACTIONS (CITATION)", c="OCT 2, 1969 · KIEN TUONG PROVINCE · SOURCES: CMH, CMOHS")], dict(kind="drive")),
 ("The citation says twenty-nine lives were saved. The Army history says twenty-nine were evacuated, and one of them died. An Army article says these soldiers had been pretty much counted as losses by most on the ground.",
  [C("k16_land", 15.2)], dict(kind="normal")),
 ("Novosel's memoir calls the chapter An Impossible Mission. The Army article says he intended to put his crew in for Silver Stars, but was told to expect Distinguished Flying Crosses. He wrote that he forgot about it. There were more important matters to attend to.",
  [C("k16_crew", 20.7)], dict(kind="normal")),

 # ---------------- IX. FATHER AND SON ----------------
 ("And then his son arrived.",
  [G("chapter", case="DEC 1969 – 1970", n="IX", t="FATHER AND SON")], dict(gap=1.0, kind="calm")),
 ("In December nineteen sixty-nine, Novosel learned that his son, Michael Junior, twenty years old, had earned his aviator wings and was headed for Vietnam. The young man asked to be assigned to the Eighty-second.",
  [C("k16_son", 0.5)], dict(kind="calm")),
 ("An assignments officer called the father to make sure he was all right with that. Certainly, send him right down, Novosel told him. He wrote that they would be the only father and son pilots assigned to the same unit and flying together in combat.",
  [C("k16_son", 13.3)], dict(kind="normal")),
 ("Some in the unit worried about favoritism. Father and son made it work. Sometimes by rescuing each other.",
  [C("k16_son", 27.5)], dict(kind="drive")),
 ("The Army account says the father flew in to rescue his son and his crew after their aircraft was disabled. He chided his son: You told me that your mother said for you to be careful while you're here. What's the matter, don't you listen to her anymore?",
  [C("k16_son", 36.0)], dict(kind="normal")),
 ("The Army article says six days later; the museum says exactly one week. The father's helicopter had lost its tail rotor assembly, and the son swooped in to pick up his father and his crew. Earlier, the father had joked to his copilot: I hope they watch themselves. I can't be rescuing them every day. Now, hearing over the radio that his son was on the way, he told his crew: I'll never hear the last of this.",
  [C("k16_son", 51.1)], dict(kind="drive")),

 # ---------------- X. THE NUMBERS ----------------
 ("In the end, Novosel counted it up.",
  [G("chapter", case="1970 – 2006", n="X", t="BARREN NUMBERS")], dict(gap=1.0, kind="calm")),
 ("By the end of his Vietnam service, an Army article says, he flew two thousand thirty-eight hours of combat, on two thousand five hundred forty-three missions, and evacuated five thousand five hundred eighty-nine wounded.",
  [G("stat", a="5,589", b="WOUNDED EVACUATED · 2,543 MISSIONS · 2,038 COMBAT HOURS", c="SOURCE: ARMY.MIL (2023); NATIONAL MEDAL OF HONOR MUSEUM")], dict(kind="drive")),
 ("He wrote that they would always be barren numbers. They could never show how much misery he had seen, how many cries of pain he had heard, and how many deaths he had witnessed.",
  [C("k16_end", 0.5)], dict(kind="slow")),
 ("At Fort Bragg, he got a letter from his son, still in Vietnam. His son wrote to tell him that the theater commander had recommended his father for the Medal of Honor. President Richard Nixon presented it at the White House on June fifteenth, nineteen seventy-one.",
  [C("k16_end", 12.0)], dict(kind="normal")),
 ("The Army says he retired on November thirtieth, nineteen eighty-four, as the last combat pilot of World War Two still actively flying in the military. He died on April second, two thousand six, and is buried at Arlington National Cemetery. In April two thousand twenty-three, the Army redesignated Fort Rucker, the home of Army Aviation, as Fort Novosel.",
  [C("k16_end", 26.6)], dict(kind="calm")),
 ("Next time on KEPT ALIVE: blood for Vietnam.",
  [G("end", title="KEPT ALIVE", sub="NEXT: BLOOD FOR VIETNAM")], dict(kind="calm", gap=1.0)),
 ("For education only. This is not medical advice. If you have a health concern, talk to a doctor.",
  [G("end", title="KEPT ALIVE", sub="FOR EDUCATION ONLY · NOT MEDICAL ADVICE")], dict(kind="calm")),
]



# ====== VARIETY PASS (2026-12-06): relay QA (variety_check) rejected single long shots of near-identical sky frames -> several cuts per line + labelled AI illustrations (no people) ======
_I = lambda n, **k: ("img:" + n, 0, k)
_OVR = {
 "It is seven in the evening": [_I("plate_A"), C("k16_open", 7.0)],
 "Nine casualties are already": [C("k16_open", 10.5), C("k16_aamC", 28)],
 "Then an enemy soldier stands": [C("k16_aamD", 7.0), C("k16_aamC", 35)],
 "A three-company South": [C("k16_aamD", 0.5), C("k16_aamB", 7), C("k16_aamA", 7)],
 "Most of the soldiers who": [C("k16_aamE", 0.5), C("k16_aamB", 14), C("k16_aamB", 21)],
 "In the midafternoon": [C("k16_aamG", 0.5), C("k16_aamA", 14), C("k16_aamF", 0.5)],
 "The Army's history says that on his first": [C("k16_aamG", 7.5), C("k16_aamB", 28), C("k16_aamC", 0)],
 "Novosel dropped the ship": [C("k16_aamG", 14.5), C("k16_aamG", 21.5), C("k16_aamC", 7), C("k16_aamA", 21)],
 "The history says enemy machine guns": [C("k16_aamG", 28.5), C("k16_aamA", 28)],
 "The crew chief and the corpsman": [C("k16_aamG", 35.5), C("k16_aamG", 42.5), C("k16_aamC", 14)],
 "Enemy fire knocked out the radio": [C("k16_aamG", 49.5), C("k16_aamB", 35), C("k16_aamH", 0.5)],
 "Between trips, the history says": [C("k16_aamH", 7.5), C("k16_aamA", 35), C("k16_aamE", 7.0)],
 "The second group of soldiers": [C("k16_aamH", 14.5), C("k16_aamH", 21.5), C("k16_aamC", 21)],
 "During the fifteen-minute flight": [C("k16_aamF", 7.0), C("k16_aamD", 14.0)],
 "The Army's history says a pair of AH": [C("k16_aamH", 28.5), C("k16_aamC", 42)],
 "Suspecting something was wrong": [C("k16_aamH", 35.5), C("k16_aamB", 49)],
 "That was when an enemy soldier": [C("k16_aamH", 42.5), C("k16_aamH", 49.5), C("k16_aamA", 42)],
 "In pain and disgust": [_I("plate_C"), C("k16_aamI", 0.5), C("k16_aamC", 49)],
 "They shut down the engine": [C("k16_land", 25.0), C("k16_aamA", 49)],
 "The citation says twenty-nine lives": [C("k16_land", 15.2), C("k16_aamF", 14.0)],
}
for _i, (_t, _s, _o) in enumerate(LINES):
    for _k, _v in _OVR.items():
        if _v and _t.startswith(_k):
            LINES[_i] = (_t, _v, _o)


# card lines: footage first, card second (cards alone were ~15 % of the runtime and count as repeated pictures)
_CARDF = {"He was a lieutenant colonel": C("k16_aamD", 21.0), "He was in his late forties": C("k16_aamE", 21.0),
          "According to the Army's history, they had evacuated": C("k16_aamF", 21.0), "By the end of his Vietnam service": C("k16_aamE", 28.0)}
for _i, (_t, _s, _o) in enumerate(LINES):
    for _k, _v in _CARDF.items():
        if _t.startswith(_k) and _s[0][0].startswith("g:"):
            LINES[_i] = (_t, [_v] + list(_s), _o)


_SONX = {"In December nineteen sixty-nine, Novosel learned": C("k16_aamJ", 0.5), "An assignments officer called": C("k16_aamJ", 7.5),
         "Some in the unit worried": C("k16_aamJ", 14.5), "The Army account says the father flew": C("k16_aamJ", 21.5), "The Army article says six days later": C("k16_aamK", 0.5)}
for _i, (_t, _s, _o) in enumerate(LINES):
    for _k, _v in _SONX.items():
        if _t.startswith(_k) and not any(x[0].startswith("g:") for x in _s): LINES[_i] = (_t, list(_s) + [_v], _o)

# ====== PICTURE PLAN (2026-12-06): archival composites built by make_clips.py; every archival line carries a tag ======
_TAG = {
 "open":  ("ARCHIVAL FILM · U.S. ARMY · 1963 AND 1967", "ILLUSTRATIVE · NOT THIS EVENT"),
 "ww2":   ("B-29 FACTORY · ARMY AIR FORCES FILM, 1945", "ILLUSTRATIVE · NOT NOVOSEL'S AIRCRAFT"),
 "b29":   ("B-29 BOMBERS · ARMY AIR FORCES FILM, 1945", "ILLUSTRATIVE · NOT NOVOSEL'S UNIT"),
 "heli":  ("ARCHIVAL FILM · U.S. ARMY · 1963", "HELICOPTERS IN VIETNAM · ILLUSTRATIVE"),
 "crew":  ("ARCHIVAL FILM · ARMY HELICOPTER PILOT TRAINING", "1960s · ILLUSTRATIVE · NOT NOVOSEL"),
 "crew2": ("ARCHIVAL FILM · ARMY HELICOPTER PILOT TRAINING", "1960s · ILLUSTRATIVE · NOT THIS CREW"),
 "delta": ("ARCHIVAL FILM · 1ST CAVALRY DIVISION · 1967", "VIETNAM · ILLUSTRATIVE · NOT THIS PLACE"),
 "huey":  ("ARCHIVAL FILM · U.S. ARMY · 1963 AND 1967", "ILLUSTRATIVE · NOT THIS MISSION"),
 "cobra": ("ARCHIVAL FILM · U.S. ARMY · 1960s", "ILLUSTRATIVE · NOT THIS MISSION"),
 "land":  ("ARCHIVAL FILM · U.S. ARMY · 1960s", "ILLUSTRATIVE · NOT THIS MISSION"),
 "son":   ("ARCHIVAL FILM · ARMY HELICOPTER PILOT TRAINING", "1960s · ILLUSTRATIVE · NOT THE NOVOSELS"),
 "aamA": ("ARCHIVAL FILM · U.S. ARMY AIR MOBILITY, 1960s", "ILLUSTRATIVE · NOT THIS EVENT"),
 "aamB": ("ARCHIVAL FILM · U.S. ARMY, VIETNAM ERA", "ILLUSTRATIVE · NOT THIS EVENT"),
 "aamD": ("ARCHIVAL FILM · U.S. ARMY, VIETNAM ERA", "ILLUSTRATIVE · NOT THIS EVENT"),
 "aamE": ("ARCHIVAL FILM · U.S. ARMY, VIETNAM ERA", "ILLUSTRATIVE · NOT THIS EVENT"),
 "aamF": ("ARCHIVAL FILM · U.S. ARMY AIR MOBILITY, 1960s", "ILLUSTRATIVE · NOT THIS EVENT"),
 "aamG": ("ARCHIVAL FILM · U.S. ARMY, VIETNAM ERA", "ILLUSTRATIVE · NOT THIS EVENT"),
 "aamH": ("ARCHIVAL FILM · U.S. ARMY, VIETNAM ERA", "ILLUSTRATIVE · NOT THIS EVENT"),
 "aamI": ("ARCHIVAL FILM · U.S. ARMY, VIETNAM ERA", "ILLUSTRATIVE · NOT THIS EVENT"),
 "aamJ": ("ARCHIVAL FILM · U.S. ARMY, VIETNAM ERA", "ILLUSTRATIVE · NOT THIS EVENT"),
 "aamK": ("ARCHIVAL FILM · U.S. ARMY, VIETNAM ERA", "ILLUSTRATIVE · NOT THIS EVENT"),
 "aamC": ("ARCHIVAL FILM · U.S. ARMY AIR MOBILITY, 1960s", "ILLUSTRATIVE · NOT THIS EVENT"),
 "end":   ("FORT NOVOSEL REDESIGNATION CEREMONY · APRIL 10, 2023", "U.S. ARMY · VIA DVIDS · NOT 1969"),
}
for _i, (_t, _s, _o) in enumerate(LINES):
    for _sh in _s:
        if _sh[0].startswith("k16_") and not _sh[0].startswith("g:"):
            _tg = _TAG[_sh[0][4:]]
            if any(x[0].startswith("img:") for x in _s): _tg = ("AI ILLUSTRATION + ARCHIVAL FILM · U.S. ARMY", "ILLUSTRATIVE · NOT THIS EVENT")
            LINES[_i] = (_t, _s, dict(_o, tag=_tg)); break

META = dict(
    case=CASE, label="KEPT ALIVE · THE SAVE", title="Novosel",
    hint="Novosel, Michael Novosel, Dust Off, Kien Tuong, Moc Hoa, Binh Thuy, Chamberlain, Horvath, Heinold, Etna, Croatian, Tinian, Fort Rucker, Southern Airways, glaucoma",
    imgs={"p1":"plates/p1.png","p2":"plates/p2.png","p3":"plates/p3.png","p4":"plates/p4.png","p5":"plates/p5.png","p6":"plates/p6.png","plate_A":"plates/plate_A.png","plate_C":"plates/plate_C.png"},
    mute_nat=sorted({sh[0] for _l in LINES for sh in _l[1] if not sh[0].startswith(("g:", "img:"))}),
    training=[],
    credit=("Archival film (public domain, U.S. government): U.S. Army Special Bulletin No. 6 'U.S. Army Helicopter Operations in South Vietnam' (1963); 'Aviation Story' 1st Cavalry Division (1967); Army Pictorial Center 'Chopper Pilot'; 'The Big Picture: Shotgun Rider'; 'The Army Air Mobility Team' (U.S. Army, mid-1960s); 'Birth of the B-29' (Army Pictorial Service / Army Air Forces, 1945), all via the National Archives and the Internet Archive. None of this film shows the events of October 2, 1969."
            r"\\NFort Novosel redesignation ceremony, April 10, 2023 (U.S. Army, DVIDS video 879402). Graphics: KEPT ALIVE."
            r"\\NSources: Dorland and Nanney, Dust Off (U.S. Army Center of Military History, 1982); Medal of Honor citation (CMOHS); U.S. Army article, 2023; National Medal of Honor Museum."
            r"\\NAppearance of U.S. government visual information does not imply endorsement. KEPT ALIVE is an independent channel, not affiliated with any government agency."
            r"\\NFor education only. This is not medical advice."),
)

# ---- pauses: relay QA needs narration >= 12 dB over the pauses -> music-only gaps of 1.9 s (as 014/015)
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
 ("two thousand five hundred forty-three", "2,543"), ("five thousand five hundred eighty-nine", "5,589"), ("two thousand thirty-eight", "2,038"),
 ("twenty-nine", "29"), ("eleven hours", "11 hours"), ("seven hours", "7 hours"), ("thirty feet", "30 feet"), ("sixty feet", "60 feet"),
 ("two thousand meters", "2,000 meters"), ("five feet four inches", "5 feet 4 inches"), ("one hundred and fifty pounds", "150 pounds"),
 ("five-hundred-pound bombs", "500-pound bombs"), ("fifteen-minute", "15-minute"), ("fifteen extremely hazardous extractions", "15 extremely hazardous extractions"),
 ("AK-forty-seven", "AK-47"), ("B-twenty-nine", "B-29"), ("AH-one-G", "AH-1G"), ("F-one-hundreds", "F-100s"), ("Eighty-second", "82nd"), ("Fifty-eighth", "58th"),
 ("eighty-eight", "88"), ("Four times a day", "Four times a day"),
]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))

# ---- moving background under cards (frozen-picture gate): dark blurred moving footage, lighten-blended
_BGS = [("k16_bg", x) for x in (1.0, 40.0, 8.0, 62.0, 15.0, 78.0, 4.0, 45.0, 22.0, 66.0, 11.0, 80.0)]
_n = 0
for _i, (_t, _s, _o) in enumerate(LINES):
    _new = []
    for _sh in _s:
        if _sh[0].startswith("g:"):
            _c, _a = _BGS[_n % len(_BGS)]; _n += 1
            _sh = (_sh[0], _sh[1], dict(_sh[2], bg=(_c, _a)))
        _new.append(_sh)
    LINES[_i] = (_t, _new, _o)
