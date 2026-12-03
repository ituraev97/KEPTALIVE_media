# KEPT ALIVE · THE SAVE 015 — Robots That Find the Wounded: how triage began, and what the DARPA Triage Challenge just tested
# Each entry: (vo_text, shots, opts). shot: C(clip, start) | G(graphic, **opts). opts: gap, tag, kind (calm|punch|tense|slow|drive|question)
# Sources: DARPA Triage Challenge pages and news (Nov 2026), KBTX (Nov 13 2026), PMC5649292, PMC11246613, EMJ 2006 "Evolution of triage systems", NPS Jonathan Letterman, health.mil (Sept 2026), ExecutiveGov. See sources.md.
# Picture plan: DVIDS 1029498/1029499 (human-machine teaming day/night), 1029279 (Gate 4), 1029278 (team garages); history = public-domain stills and documents, labelled. The casualties were simulated.
C = lambda i, s, **k: (str(i), s, k)
G = lambda name, **k: ("g:" + name, 0, k)
CASE = "THE SAVE · 015"
S = "<span style=\"color:#2BB3A3\">{}</span>"
SRC = "SOURCE: DARPA TRIAGE CHALLENGE PAGES · NOV 2026"

LINES = [
 # ---------------- COLD OPEN ----------------
 ("A tornado has hit an open air market. Smoke fills the air, and the darkness is heavy. It is a simulation. And the ones sent in to search for the casualties are robots and drones.",
  [C("TBD_robot_night", 1.0)], dict(kind="tense")),
 ("On November thirteenth, twenty twenty-six, DARPA ended its Triage Challenge in Texas. One team left with one point five million dollars. And DARPA's director said, quote, we've decisively proven that human-machine teams outperform every approach to the problem. But that's not enough, right?",
  [C("TBD_robot_day", 1.0)], dict(kind="punch")),
 ("In this episode, we follow one idea back to its start. How sorting the wounded took shape in two wars. What the robots were asked to do. And what DARPA says is still unfinished.",
  [G("title", kicker=CASE, title="ROBOTS THAT FIND THE WOUNDED", sub="HOW " + S.format("TRIAGE") + " BEGAN", size=200)], dict(kind="drive", gap=2.0)),

 # ---------------- I. LARREY ----------------
 ("It starts with a French surgeon, long before any robot.",
  [G("chapter", case="FRANCE · 1792", n="I", t="THE FLYING AMBULANCE")], dict(gap=1.0, kind="calm")),
 ("His name was Dominique Jean Larrey. He lived from seventeen sixty-six to eighteen forty-two. He served Napoleon through twenty-five campaigns, and one medical history review calls him the founder of the modern triage system.",
  [C("TBD_larrey_still", 1.0)], dict(kind="calm")),
 ("In seventeen ninety-two, he joined the Army of the Rhine. He saw a problem. The usual practice, that review says, was to leave the wounded where they fell, and gather them up when the battle was over. Larrey saw that care often came twenty-four to thirty-six hours late.",
  [C("TBD_battlefield_print", 1.0)], dict(kind="tense")),
 ("So he proposed what he called flying ambulances. Wagons pulled by horses, built to move fast and carry what a surgeon needed. They took the wounded, friend and enemy alike, from active battlefields. They gathered casualties at a field hospital about three miles behind the lines. In the Egyptian campaigns, the review says, he used camels instead.",
  [C("TBD_flying_ambulance", 1.0)], dict(kind="calm")),
 ("At its peak, the review says, his system cut the delay in care from twenty-four to thirty-six hours down to about one hour.",
  [G("stat", a="1 HOUR", b="DELAY IN CARE AT THE PEAK OF LARREY'S AMBULANCES, DOWN FROM 24 TO 36 HOURS", c="SOURCE: PMC11246613, DOMINIQUE-JEAN LARREY, THE FOUNDER OF THE MODERN TRIAGE SYSTEM")], dict(kind="drive")),
 ("Napoleon himself said, quote, if the army were to raise a column to the memory of anyone, it should be to that of Larrey. All the wounded are of his family. He was known as father to the wounded. And in the retreat from Russia, the review says, beaten French soldiers risked their lives to carry him out, calling, save him who saved us.",
  [G("doc", header="NAPOLEON · AS QUOTED IN A 2024 REVIEW", title="ALL THE WOUNDED ARE OF HIS FAMILY", tsize=64, body="If the army were to raise a column to the memory of anyone, it should be to that of Larrey.", source="SOURCE: PMC11246613")], dict(kind="slow")),

 # ---------------- II. LETTERMAN ----------------
 ("Seventy years later, America faced the same problem.",
  [G("chapter", case="UNITED STATES · 1862", n="II", t="THE LETTERMAN SYSTEM")], dict(gap=1.0, kind="calm")),
 ("The same review says the British Army did not use ambulances for another sixty years. And, in the review's telling, the United States did not begin evacuating the wounded from active battlefields until the Civil War.",
  [C("TBD_civilwar_print", 1.0)], dict(kind="normal")),
 ("Jonathan Letterman, born in Pennsylvania in eighteen twenty-four, became medical director of the Army of the Potomac in June eighteen sixty-two. After the Second Battle of Manassas, the National Park Service says, it was clear that major improvements were needed. Letterman started the Ambulance Corps, and developed a system of triage for prioritizing patient treatment. After Antietam he wrote that the wounded had every care bestowed upon them.",
  [C("TBD_letterman_still", 1.0)], dict(kind="calm")),
 ("His evacuation system had three clear stations. Field dressing stations, field hospitals, and permanent hospitals.",
  [G("cards3", kicker="THE LETTERMAN SYSTEM · AS DESCRIBED BY THE NATIONAL PARK SERVICE", title="THREE STATIONS", cards=[dict(h="FIELD DRESSING", t="STATIONS", size=60), dict(h="FIELD", t="HOSPITALS", size=60), dict(h="PERMANENT", t="HOSPITALS", size=60)], footer="SOURCE: NATIONAL PARK SERVICE, JONATHAN LETTERMAN")], dict(kind="drive")),
 ("The Military Health System adds that wounded soldiers were brought to a triage center, for evaluation and treatment based on the severity of their injuries. Then to a field hospital, at a safe distance from artillery.",
  [C("TBD_ambulance_corps", 1.0)], dict(kind="normal")),
 ("The first big test came at Antietam, on September seventeenth, eighteen sixty-two. Health dot mil calls it the bloodiest single day in American wars. More than twenty-two thousand were killed, wounded or missing in twelve hours.",
  [G("stat", a="22,000+", b="KILLED, WOUNDED OR MISSING AT ANTIETAM IN 12 HOURS", c="SOURCE: HEALTH.MIL, SEPT 2026")], dict(kind="punch")),
 ("At Gettysburg, the same source says, eight hundred men moved through the tiers of care each day. After news of Fredericksburg reached General Ulysses S. Grant, he set up an ambulance corps in the Army of Tennessee. The whole Union Army adopted the plan in eighteen sixty-four. Today, the Park Service calls Letterman the Father of Modern Battlefield Medicine.",
  [C("TBD_letterman_doc", 1.0)], dict(kind="slow")),

 # ---------------- III. THE IDEA ----------------
 ("Now the idea itself. What does it mean to sort the wounded?",
  [G("chapter", case="THE IDEA", n="III", t="WHO GOES FIRST")], dict(gap=1.0, kind="question")),
 ("The word triage comes from the French verb trier. It means to sort. An emergency medicine journal, in two thousand six, says it was applied to sorting probably around seventeen ninety-two by Larrey. Another review puts the first triage somewhere between seventeen ninety-two and eighteen oh one, and questions how much credit Larrey deserves. Larrey wrote, quote, we would always start with the most dangerously wounded without regard to rank or distinction.",
  [G("doc", header="DOMINIQUE JEAN LARREY · AS QUOTED IN A 2024 REVIEW", title="WITHOUT REGARD TO RANK OR DISTINCTION", tsize=60, body="We would always start with the most dangerously wounded without regard to rank or distinction.", source="SOURCE: PMC11246613")], dict(kind="punch")),
 ("Those less severely wounded, he said, must wait until the gravely hurt have been addressed. The review calls that a highly unusual idea for its time. It is sorting by urgency, not by rank.",
  [C("TBD_larrey_text", 1.0)], dict(kind="calm")),
 ("Historians are careful here. A different review says the early history of triage is not fully clear, and much of its origin is still unknown. It suggests that in the Napoleonic wars, priority may have gone to those who could fight again, and says Larrey's idea differed from that.",
  [C("TBD_old_book", 1.0)], dict(kind="tense")),
 ("That review also says the word was recorded during the American Civil War, and points to an older root in sorting wool. The tools changed over two centuries. The question did not. Who needs help first.",
  [C("TBD_old_book", 9.0)], dict(kind="slow")),

 # ---------------- IV. THE PROBLEM ----------------
 ("Now fast forward to a problem that has not gone away.",
  [G("chapter", case="THE PROBLEM", n="IV", t="TOO MANY, TOO FEW")], dict(gap=1.0, kind="calm")),
 ("DARPA puts it simply. When earthquakes, major accidents or attacks happen, there are often far more victims than medical responders.",
  [C("TBD_garages", 1.0)], dict(kind="tense")),
 ("Triage, DARPA says, is the process of quickly assessing patients to determine who needs care first. Current methods, DARPA says, cannot always predict who needs life saving care first. Typically a handful of medics make those decisions in chaotic, dangerous conditions. And every casualty's life hinges on the speed and accuracy of those decisions.",
  [C("TBD_medic_role", 1.0)], dict(kind="calm")),
 ("Colonel Jeremy Pamplin, a retired Army doctor and the program manager, says, quote, in a mass casualty event, every minute makes a difference. But today's triage methods are time consuming and fragile.",
  [G("doc", header="COL. JEREMY C. PAMPLIN, M.D., U.S. ARMY (RET.) · PROGRAM MANAGER", title="EVERY MINUTE MAKES A DIFFERENCE", tsize=64, body="Today's triage methods are time consuming and fragile.", source=SRC)], dict(kind="punch")),
 ("So DARPA launched a challenge in twenty twenty-two. A prize competition, in three events over three years, with teams in three categories. Systems, Data and Virtual. The first event took place in September twenty twenty-four, in Perry, Georgia. In September twenty twenty-five, the second event presented teams with degraded sensing, dynamic obstacles, darkness and rugged terrain, and teams had to work with human medics.",
  [G("stat", a="3", b="EVENTS OVER THREE YEARS, STARTING IN 2022", c="SYSTEMS · DATA · VIRTUAL · " + SRC)], dict(kind="drive")),
 ("The goal, DARPA says, is autonomous systems, such as drones and robots, that can locate casualties, identify signs of injury, and pass critical data to response teams. They are built to work alongside human medics, who provide the hands-on care. Colonel Stacy Shackelford of the Joint Trauma System says, quote, by deploying remote technologies, we can better ensure that we get the right patients to the right level of care in the right time. A second contest asked algorithms to predict, from limited clinical data, what life saving help a casualty would need hours later.",
  [C("TBD_robot_day", 9.0)], dict(kind="normal")),

 # ---------------- V. FINALS ----------------
 ("In November twenty twenty-six, the test became the hardest yet.",
  [G("chapter", case="NOVEMBER 2026", n="V", t="DISASTER CITY")], dict(gap=1.0, kind="calm")),
 ("The Finals were held at Disaster City, near College Station, Texas. DARPA calls it a purpose built testbed, designed to be realistic and rigorous. The systems competition ran from November fifth to the thirteenth.",
  [C("TBD_garages", 8.0)], dict(kind="calm")),
 ("Ray Ivie, the director of research at Texas A and M Engineering Extension Services, which trains responders at the site, told KBTX that FEMA teams, fire, police and even the military train there. Triage with robots and sensors, he said, is directly in line with what they do.",
  [C("TBD_disaster_city", 1.0)], dict(kind="normal")),
 ("DARPA says teams faced darkness, smoke, fire, varied terrain, buildings and rubble. KBTX reported scenarios that ranged from nighttime war zones to a neighborhood devastated by a tornado. The events were simulated, and so were the casualties. DARPA's list of test conditions includes smoke, partial and full obstructions, multi-story and indoor spaces, and extreme lighting.",
  [C("TBD_robot_night", 8.0)], dict(kind="tense")),
 ("What did the machines have to do? DARPA says drones and ground robots, fully or partly autonomous, had to locate casualties, identify life threatening injuries, conduct trauma assessments, and capture vital signs from a standoff distance. Then share what they found with human medic teams.",
  [C("TBD_gate4", 1.0)], dict(kind="drive")),
 ("The first lane tested four gates. Locate casualties. A swift initial assessment. A detailed trauma evaluation. And vital signs. The second lane tested human and machine teaming.",
  [G("cards3", kicker="SYSTEMS FINALS · LANE 1 · FOUR GATES", title="THE GATES (LANE 1)", cards=[dict(h="LOCATE", t="CASUALTIES", size=70), dict(h="ASSESS", t="SWIFT, THEN DETAILED TRAUMA", size=70), dict(h="CAPTURE", t="VITAL SIGNS", size=70)], footer="SOURCE: DVIDS · DARPA TRIAGE CHALLENGE FINALS")], dict(kind="calm")),
 ("Teams earned points for passing gates. Scores reflected speed and accuracy, with bonus points for reporting casualties within what DARPA calls the golden window. That is the period after injury when medical treatment is most likely to prevent death.",
  [C("TBD_human_machine_day", 1.0)], dict(kind="tense")),

 # ---------------- VI. RESULT ----------------
 ("Then came the awards, on November thirteenth.",
  [G("chapter", case="NOVEMBER 13, 2026", n="VI", t="THE RESULT")], dict(gap=1.0, kind="calm")),
 ("RoboScout won the Systems competition and one point five million dollars. DART took second place and five hundred thousand dollars. DARPA lists the grand prize and the runner-up award as going to the teams that saved the most lives in simulated scenarios on the human and machine teaming lane. In the Data competition, a team called Disruptors won one million dollars.",
  [G("cards3", kicker="SYSTEMS + DATA · GRAND PRIZES", title="THE PODIUM", cards=[dict(h="$1.5M", t="ROBOSCOUT · SYSTEMS", size=100), dict(h="$500K", t="DART · RUNNER-UP", size=100), dict(h="$1M", t="DISRUPTORS · DATA", size=100)], footer=SRC)], dict(kind="punch")),
 ("DART also won three of the gate prizes. Find and locate, rapid triage, and trauma assessment. RoboScout won the gate for accurate vitals. Two self-funded teams took the technical capabilities awards. UAS DTU won three hundred thousand dollars, and Guardian Angel one hundred fifty thousand. KBTX reported that the top teams shared more than three point eight million dollars in prizes.",
  [C("TBD_gate4", 9.0)], dict(kind="calm")),
 ("DARPA Director Stephen Winchell said, quote, we've decisively proven that human-machine teams outperform every approach to the problem in some of the most rigorous, large scale, complex environments that you've ever seen. But that's not enough, right?",
  [G("doc", header="STEPHEN WINCHELL · DARPA DIRECTOR · NOV 2026 · DARPA NEWS RELEASE OF NOV 16", title="BUT THAT'S NOT ENOUGH, RIGHT?", tsize=64, body="We've decisively proven that human-machine teams outperform every approach to the problem.", source="SOURCE: DARPA NEWS, NOV 16 2026")], dict(kind="punch")),

 # ---------------- VII. UNPROVEN ----------------
 ("So what is proven, and what is not?",
  [G("chapter", case="WHAT'S NEXT", n="VII", t="WHAT'S STILL OPEN")], dict(gap=1.0, kind="question")),
 ("Winchell said some teams did very well at identifying victims. Others did well at triage, lifesaving or evacuation. So there is a lot the community can learn from each other. The pages we read list prizes and rankings, but no count of lives saved. And everything happened in an exercise.",
  [C("TBD_robot_day", 24.0)], dict(kind="tense")),
 ("Colonel Pamplin told KBTX he hopes the community can take these tools to real world use cases, harden them, and take the next steps. Kimberly Elenberg of team Chiron, who served on active duty for twenty-eight years and was a medic instructor, said she did not always have the tools her team needed. A student from the Delhi Technological University team, UAS DTU, called the challenge a very good test bed.",
  [C("TBD_human_machine_night", 1.0)], dict(kind="calm")),
 ("Winchell closed with a message to the teams. Quote, keep pushing hard, because this is the most important thing that you're going to be working on.",
  [C("TBD_robot_night", 16.0)], dict(kind="slow")),
 ("From a surgeon who sorted the wounded by hand, to a drone searching in the dark. The question is the same. Who needs help first.",
  [C("TBD_larrey_still", 15.0)], dict(kind="slow")),

 # ---------------- END ----------------
 ("Next time, on KEPT ALIVE: another place where the clock decided who lived. Stay with us.",
  [G("end", title="NEXT: THE SAVE", sub="SUBSCRIBE · KEPT ALIVE")], dict(kind="calm")),
 ("For education only. This is not medical advice. If you have a health concern, talk to a doctor.",
  [G("end", title="FOR EDUCATION ONLY", sub="NOT MEDICAL ADVICE")], dict(kind="calm", gap=2.0)),
]
