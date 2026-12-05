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
  [C("TBD_open", 1.0)], dict(kind="punch")),
 ("Nine casualties are already on board. The pilot has told his crew to stay low. He is putting as much of the helicopter as he can between the bunker and his men.",
  [C("TBD_open", 9.0)], dict(kind="tense")),
 ("Then an enemy soldier stands up in the grass, about thirty feet in front of the ship, and opens fire with an AK-forty-seven, aiming directly at the pilot.",
  [C("TBD_open", 17.0)], dict(kind="tense")),
 ("The Army's official history records what the pilot shouted: Aw hell, I'm hit. The aircraft goes out of control and leaps sixty feet into the air. The pilot is in his late forties. His day in the air will total eleven hours. And he puts medicine in his eyes four times a day for glaucoma. His name is Michael Novosel.",
  [G("title", kicker=CASE, title="NOVOSEL", sub="THE " + S.format("DUST OFF") + " PILOT WITH GLAUCOMA", size=230)], dict(kind="drive", gap=2.0)),

 # ---------------- I. TOO SHORT TO FLY ----------------
 ("To understand why he was there, go back to the beginning.",
  [G("chapter", case="1922 – 1945", n="I", t="TOO SHORT TO FLY")], dict(gap=1.0, kind="calm")),
 ("Michael Novosel was born on September third, nineteen twenty-two, in Etna, Pennsylvania, the son of Croatian immigrants. He enlisted in the Army Air Corps in February nineteen forty-one, just months before Pearl Harbor.",
  [C("TBD_ww2", 1.0)], dict(kind="calm")),
 ("He wanted to fly, and he was just under the height limit for aviation cadets. The National Medal of Honor Museum says that, according to multiple accounts, his friends carried him to the height check on a stretcher, hoping to catch every fraction of an inch before gravity shrank his spine for the day. He was accepted.",
  [C("TBD_ww2", 12.0)], dict(kind="normal")),
 ("By the summer of nineteen forty-five he was flying B-twenty-nine bombers in the Pacific, with the Fifty-eighth Bombardment Wing on Tinian. After Japan surrendered, the museum says, he flew in the flyover at the signing aboard the U.S.S. Missouri, and later flew supply drops to Allied prisoners of war.",
  [C("TBD_b29", 1.0)], dict(kind="normal")),
 ("He rose to squadron commander. And he could not drive a car. He wrote that he had flown five different trainers, three pursuits, four transports and four bombers, but could not drive a simple automobile. The museum's historian says that, as a squadron commander with a jeep available, he had to ask a first sergeant to teach him.",
  [C("TBD_b29", 14.0)], dict(kind="calm")),

 # ---------------- II. GIVING UP THE RANK ----------------
 ("Then, in the early nineteen sixties, he made a choice that looked like a step down.",
  [G("chapter", case="1960s", n="II", t="GIVING UP THE RANK")], dict(gap=1.0, kind="calm")),
 ("He was a lieutenant colonel in the Air Force Reserve and a commercial airline pilot. The Army's history says that he abandoned a lucrative pilot's job with Southern Airways, and that rank, to serve as an Army pilot in Vietnam, where he joined the Dust Off team.",
  [G("doc", header="U.S. ARMY CENTER OF MILITARY HISTORY · 1982", title="DUST OFF: ARMY AEROMEDICAL EVACUATION IN VIETNAM", tsize=58, body="In 1964 he had abandoned a lucrative pilot's job with Southern Airways and the rank of lieutenant colonel in the Air Force Reserve to serve as an Army pilot in Vietnam, where he joined the Dust Off team.", source=SRC)], dict(kind="normal")),
 ("The National Medal of Honor Museum says he gave up the rank solely for the chance to fly helicopters.",
  [C("TBD_heli", 1.0)], dict(kind="calm")),
 ("Dust Off was the call sign of the Army's air ambulances. Their crews flew to wounded soldiers, often under heavy fire, and carried them to medical care. This was Novosel's second tour with Dust Off, this time with the Eighty-second Medical Detachment.",
  [C("TBD_heli", 12.0)], dict(kind="normal")),

 # ---------------- III. AN UNLIKELY HERO ----------------
 ("By nineteen sixty-nine, the Army's history says, he seemed an unlikely hero.",
  [G("chapter", case="1969", n="III", t="AN UNLIKELY HERO")], dict(gap=1.0, kind="calm")),
 ("He was in his late forties, a father of four, on his second tour. Four times a day he applied medication to his eyes to treat glaucoma, the condition that had recently kept him from returning to work as a civilian airline pilot.",
  [G("doc", header="U.S. ARMY CENTER OF MILITARY HISTORY · 1982", title="AN UNLIKELY HERO", tsize=62, body="Forty-eight years old and a father of four, he was in his second tour of duty in Vietnam... Four times a day he applied medication to his eyes to treat the glaucoma whose onset had recently prevented him from returning to work as a civilian airline pilot.", source=SRC)], dict(kind="normal")),
 ("He was only back in Vietnam because the Army had granted him a waiver for his condition. The history adds that he stood five feet four inches and weighed less than a hundred and fifty pounds. It says he lacked the physical characteristics of the stereotypical military hero, but possessed qualities that were more important than physical prowess.",
  [C("TBD_crew", 1.0)], dict(kind="calm")),
 ("His unit, the Eighty-second Medical Detachment, was stationed at Binh Thuy, in the Delta.",
  [C("TBD_delta", 17.0)], dict(kind="drive")),

 # ---------------- IV. THE CALL ----------------
 ("That morning, part of a South Vietnamese force was already in trouble.",
  [G("chapter", case="OCT 2, 1969 · MORNING", n="IV", t="THE CALL")], dict(gap=1.0, kind="calm")),
 ("A three-company South Vietnamese force moved into an enemy training ground right on the Cambodian border, in Kien Tuong province. The right flank came under intense fire. For the next six hours, U.S. Air Force aircraft and Army gunships tried several times to help the stranded soldiers escape.",
  [C("TBD_delta", 1.0)], dict(kind="tense")),
 ("Most of the soldiers who were not hurt retreated about two thousand meters south. Others found their way blocked by high water in swamps and rice paddies. Several of the wounded lay scattered near a group of bunkers and two forts the enemy used for training.",
  [C("TBD_delta", 9.0)], dict(kind="normal")),
 ("In the midafternoon, a command helicopter above the battle radioed for a Dust Off ship. The request went to Dust Off eighty-eight. Its aircraft commander was Novosel. His pilot was Warrant Officer Tyrone Chamberlain, the crew chief Specialist Four Joseph Horvath, the medical corpsman Specialist Four Herbert Heinold. They had already flown seven hours of missions that day.",
  [C("TBD_crew2", 1.0)], dict(kind="drive")),
 ("The Army's own public affairs account puts the call at about four in the afternoon.",
  [G("stat", a="7 H", b="ALREADY FLOWN THAT DAY WHEN THE CALL CAME", c="DUST OFF 88 · 82D MEDICAL DETACHMENT · CMH 1982; ARMY.MIL 2023")], dict(kind="calm")),

 # ---------------- V. SIX TIMES OUT ----------------
 ("They headed for the border.",
  [G("chapter", case="OCT 2, 1969 · AFTERNOON", n="V", t="SIX TIMES OUT")], dict(gap=1.0, kind="calm")),
 ("The Army's history says that on his first two approaches no one on the ground showed himself. So Novosel circled at a safer range to signal the wounded to get ready. Finally, one soldier found the nerve to stand up in the elephant grass and wave his shirt over his head.",
  [C("TBD_huey", 1.0)], dict(kind="tense")),
 ("Novosel dropped the ship into the area and skidded along the ground toward him. The crew scooped him up and took off. After that, by ones and twos, the soldiers waved to the helicopter circling overhead, the one that kept drawing enemy fire. Four soldiers stood up, and Dust Off eighty-eight picked them all up on one approach.",
  [C("TBD_huey", 9.0)], dict(kind="drive")),
 ("The history says enemy machine guns killed at least one other soldier as he signaled. At five-thirty, the helicopter set down its first load at the Special Forces camp at Moc Hoa, refueled, and went back.",
  [C("TBD_huey", 17.0)], dict(kind="normal")),
 ("The crew chief and the corpsman hung out of both sides of the aircraft on the skids, grabbing people when they could and pulling them inside. Where the elephant grass was too tall to land, they held onto litter straps to reach far enough down.",
  [C("TBD_huey", 25.0)], dict(kind="tense")),
 ("Enemy fire knocked out the radio and the airspeed indicator early in the mission. Novosel kept flying. At least six times, enemy fire forced him out of the area. Each time he came back in from a different direction, looking for gaps in the fixed field of fire from the fort and the bunkers.",
  [C("TBD_huey", 33.0)], dict(kind="drive")),
 ("Between trips, the history says, he used his helicopter to guide stragglers around the swamps and rice paddies. During the second series of lifts, Air Force F-one-hundreds attacked the enemy with five-hundred-pound bombs and cannon fire while he hovered at a safe range. Then he went back in.",
  [C("TBD_huey", 41.0)], dict(kind="normal")),

 # ---------------- VI. THE BACK OF THE HELICOPTER ----------------
 ("Something else was happening in the back of the helicopter.",
  [G("chapter", case="OCT 2, 1969", n="VI", t="THE BACK OF THE HELICOPTER")], dict(gap=1.0, kind="calm")),
 ("The second group of soldiers was seriously wounded. As soon as the ship left the area for Moc Hoa, the corpsman, Specialist Heinold, began tending the more seriously injured, applying basic lifesaving first aid to make sure the wounded were breathing and that the bleeding was held back for the moment.",
  [C("TBD_huey", 49.0)], dict(kind="tense")),
 ("During the fifteen-minute flight he also managed to start intravenous injections for the men he thought were low on blood or going into shock.",
  [C("TBD_huey", 57.0)], dict(kind="normal")),

 # ---------------- VII. THE LAST TRIP ----------------
 ("The sun was going down.",
  [G("chapter", case="OCT 2, 1969 · DUSK", n="VII", t="THE LAST TRIP")], dict(gap=1.0, kind="calm")),
 ("The Army's history says a pair of AH-one-G Cobra gunships gave the helicopter some covering fire on the last trip. The citation says he flew without gunship cover. At seven o'clock, with nine casualties aboard, Horvath told Novosel a man near a bunker was waving to them.",
  [C("TBD_cobra", 1.0)], dict(kind="tense")),
 ("Suspecting something was wrong, Novosel told the crew to stay low and hovered backward toward the man, to keep as much of the airframe as possible between the bunker and his men. Horvath grabbed the soldier's hand and started pulling him in.",
  [C("TBD_cobra", 9.0)], dict(kind="tense")),
 ("That was when an enemy soldier stood up in the grass, about thirty feet away, and fired, the history says. Bullets passed on either side of Novosel. One deflected off the sole of his shoe, and plexiglass fragments from the windshield hit his hand. Shrapnel and plexiglass lodged in his right calf and thigh.",
  [C("TBD_cobra", 17.0)], dict(kind="punch")),
 ("In pain and disgust, and to warn his copilot, he shouted. The aircraft momentarily went out of control and leaped sixty feet. The soldier Horvath was pulling aboard slipped off the ship, but Horvath held on and pulled him back in. Chamberlain got on the controls with Novosel, and they flew back to Moc Hoa.",
  [C("TBD_cobra", 25.0)], dict(kind="drive")),
 ("They shut down the engine, unloaded the wounded, and looked at the helicopter. There were several hits to the rotor system and the cockpit. It could still fly. The crew flew back to Binh Thuy, ending the day after eleven hours in the air.",
  [C("TBD_land", 1.0)], dict(kind="calm")),

 # ---------------- VIII. THE COUNT ----------------
 ("Then came the count.",
  [G("chapter", case="THE RESULT", n="VIII", t="THE COUNT")], dict(gap=1.0, kind="calm")),
 ("According to the Army's history, they had evacuated twenty-nine wounded South Vietnamese soldiers, only one of whom died. The Medal of Honor citation counts fifteen extremely hazardous extractions, and says that as a direct result, the lives of twenty-nine soldiers were saved.",
  [G("stat", a="29", b="WOUNDED EVACUATED · ONLY ONE DIED (CMH) · 15 EXTRACTIONS (CITATION)", c="OCT 2, 1969 · KIEN TUONG PROVINCE · SOURCES: CMH, CMOHS")], dict(kind="drive")),
 ("The citation says twenty-nine lives were saved. The Army history says twenty-nine were evacuated, and one of them died. An Army article says these soldiers had been pretty much counted as losses by most on the ground.",
  [C("TBD_land", 9.0)], dict(kind="normal")),
 ("Novosel's memoir calls the chapter An Impossible Mission. The Army article says he intended to put his crew in for Silver Stars, but was told to expect Distinguished Flying Crosses. He wrote that he forgot about it. There were more important matters to attend to.",
  [C("TBD_crew", 12.0)], dict(kind="normal")),

 # ---------------- IX. FATHER AND SON ----------------
 ("And then his son arrived.",
  [G("chapter", case="DEC 1969 – 1970", n="IX", t="FATHER AND SON")], dict(gap=1.0, kind="calm")),
 ("In December nineteen sixty-nine, Novosel learned that his son, Michael Junior, twenty years old, had earned his aviator wings and was headed for Vietnam. The young man asked to be assigned to the Eighty-second.",
  [C("TBD_son", 1.0)], dict(kind="calm")),
 ("An assignments officer called the father to make sure he was all right with that. Certainly, send him right down, Novosel told him. He wrote that they would be the only father and son pilots assigned to the same unit and flying together in combat.",
  [C("TBD_son", 9.0)], dict(kind="normal")),
 ("Some in the unit worried about favoritism. Father and son made it work. Sometimes by rescuing each other.",
  [C("TBD_son", 17.0)], dict(kind="drive")),
 ("The Army account says the father flew in to rescue his son and his crew after their aircraft was disabled. He chided his son: You told me that your mother said for you to be careful while you're here. What's the matter, don't you listen to her anymore?",
  [C("TBD_son", 25.0)], dict(kind="normal")),
 ("The Army article says six days later; the museum says exactly one week. The father's helicopter had lost its tail rotor assembly, and the son swooped in to pick up his father and his crew. Earlier, the father had joked to his copilot: I hope they watch themselves. I can't be rescuing them every day. Now, hearing over the radio that his son was on the way, he told his crew: I'll never hear the last of this.",
  [C("TBD_son", 33.0)], dict(kind="drive")),

 # ---------------- X. THE NUMBERS ----------------
 ("In the end, Novosel counted it up.",
  [G("chapter", case="1970 – 2006", n="X", t="BARREN NUMBERS")], dict(gap=1.0, kind="calm")),
 ("Over his two Vietnam tours, the Army says, he flew two thousand thirty-eight hours of combat, on two thousand five hundred forty-three missions, and had evacuated five thousand five hundred eighty-nine wounded.",
  [G("stat", a="5,589", b="WOUNDED EVACUATED · 2,543 MISSIONS · 2,038 COMBAT HOURS", c="SOURCE: ARMY.MIL (2023); NATIONAL MEDAL OF HONOR MUSEUM")], dict(kind="drive")),
 ("He wrote that they would always be barren numbers. They could never show how much misery he had seen, how many cries of pain he had heard, and how many deaths he had witnessed.",
  [C("TBD_end", 1.0)], dict(kind="slow")),
 ("At Fort Bragg, he got a letter from his son, still in Vietnam. His son wrote to tell him that the theater commander had recommended his father for the Medal of Honor. President Richard Nixon presented it at the White House on June fifteenth, nineteen seventy-one.",
  [C("TBD_end", 9.0)], dict(kind="normal")),
 ("The Army says he retired on November thirtieth, nineteen eighty-four, as the last combat pilot of World War Two still actively flying in the military. He died on April second, two thousand six, and is buried at Arlington National Cemetery. In April two thousand twenty-three, the Army redesignated Fort Rucker, the home of Army Aviation, as Fort Novosel.",
  [C("TBD_end", 17.0)], dict(kind="calm")),
 ("Next time on KEPT ALIVE: blood for Vietnam.",
  [G("end", title="KEPT ALIVE", sub="NEXT: BLOOD FOR VIETNAM")], dict(kind="calm", gap=1.0)),
 ("For education only. This is not medical advice. If you have a health concern, talk to a doctor.",
  [G("end", title="KEPT ALIVE", sub="FOR EDUCATION ONLY · NOT MEDICAL ADVICE")], dict(kind="calm")),
]
