# KEPT ALIVE · OUTBREAK 013 — Yambuku, 1976: How the First Ebola Outbreak Was Found, Named and Stopped
# Each entry: (vo_text, shots, opts). shot: C(clip, start, mode="fit"|"fill", fy=..) | G(graphic, **opts)
# opts: gap (sec after line), tag (lower third: headline, kicker), kind (calm|punch|tense|slow|drive|question)
# Facts: WHO Bulletin 1978 (International Commission report), Breman et al. J Infect Dis 2016 (PMC5050466), CDC outbreak table, WHO Ebola fact sheet.  See sources.md.
# No patient is named. No patients, bodies or illness on screen. Footage honesty is set in FOOTAGE.md (shots are placeholders until clips.json is final).
C = lambda i, s, **k: (str(i), s, k)
G = lambda name, **k: ("g:" + name, 0, k)
CASE = "OUTBREAK · 013"
S = "<span style=\"color:#2BB3A3\">{}</span>"
SRC_WHO = "SOURCE: WHO BULLETIN 1978 · INTERNATIONAL COMMISSION REPORT"
SRC_JID = "SOURCE: BREMAN ET AL., J INFECT DIS 2016"

LINES = [
 # ---------------- COLD OPEN ----------------
 ("In September nineteen seventy-six, a hospital in the rainforest of central Africa had five syringes. Five. That was all it used for every injection it gave.",
  [C("TBD_open", 1.0)], dict(kind="punch")),
 ("They were used again and again, and only now and then rinsed. Within four weeks, eleven of the hospital's seventeen staff were dead, and nobody knew what was killing them.",
  [C("TBD_open", 8.0)], dict(kind="tense")),
 ("This is the story of how a disease with no name was found, named, and stopped, in less than eleven weeks. The first Ebola outbreak.",
  [G("title", kicker=CASE, title="YAMBUKU", sub="THE FIRST " + S.format("EBOLA") + " OUTBREAK", size=230)], dict(kind="drive", gap=2.0)),

 # ---------------- I. THE MISSION HOSPITAL ----------------
 ("Start with the hospital.",
  [G("chapter", case="AUGUST 1976", n="I", t="THE HOSPITAL")], dict(gap=1.0, kind="calm")),
 ("The Yambuku Mission Hospital had one hundred twenty beds, in northern Zaire. Zaire is the country we now call the Democratic Republic of the Congo.",
  [C("TBD_map", 1.0)], dict(kind="calm")),
 ("On August twenty-sixth, a school headmaster came to its outpatient clinic with chills and a fever. He had just come back from a two-week trip through northern Zaire. Along the road, he had bought antelope meat and smoked monkey meat.",
  [C("TBD_road", 1.0)], dict(kind="calm")),
 ("It looked like malaria. So he got the standard treatment, an injection of chloroquine. His fever eased, and for a few days he seemed better.",
  [C("TBD_clinic", 1.0)], dict(kind="normal")),
 ("That same week, on August twenty-eighth, another man was admitted with a nosebleed, dysentery and fever. He stayed two days, and then he left. The village he named as his home had never heard of him.",
  [C("TBD_road", 9.0)], dict(kind="tense")),
 ("Injections were routine there. Patients wanted them. Staff gave them for many things, including vitamins for pregnant women. Five glass syringes and metal needles served the outpatient clinic, the wards, the prenatal clinic and the village visits.",
  [G("steps", kicker="YAMBUKU MISSION HOSPITAL · 1976", title="FIVE SYRINGES", items=[["OUTPATIENT CLINIC", "Same syringes"], ["MEDICAL WARDS", "Same syringes"], ["PRENATAL CLINIC", "Same syringes"], ["VILLAGE VISITS", "Same syringes"]],
     footer=SRC_JID)], dict(kind="drive")),
 ("A week later, the headmaster's fever came back, with a terrible headache and bleeding from his intestines. He died on September sixth. By then, other patients who had been given injections at the hospital were falling sick in the same way.",
  [C("TBD_clinic", 9.0)], dict(kind="tense")),
 ("The World Health Organization's report on the outbreak says it plainly. Almost every case was a person who had received an injection at the hospital, or had close contact with a sick person.",
  [G("doc", header="WORLD HEALTH ORGANIZATION · BULLETIN · 1978", title="EBOLA HAEMORRHAGIC FEVER IN ZAIRE, 1976", tsize=64, body="Almost all cases had received injections at the hospital or had close contact with another case.",
     source=SRC_WHO)], dict(kind="calm")),
 ("Women between fifteen and twenty-nine were hit hardest. The reason was the prenatal clinic, where they received injections.",
  [C("TBD_women", 1.0)], dict(kind="calm")),

 # ---------------- II. THE MYSTERY ----------------
 ("Then the hospital started to empty.",
  [G("chapter", case="SEPTEMBER 1976", n="II", t="THE MYSTERY")], dict(gap=1.0, kind="calm")),
 ("Patients were fleeing. Staff were falling ill. The first alert came from Doctor Ngoy Mushola, the chief medical officer of the Boomba Zone, who reached Yambuku on September fifteenth.",
  [C("TBD_mystery1", 1.0)], dict(kind="tense")),
 ("His report to the capital, Kinshasa, was the first to describe the mystery disease. Fever, headache, stomach pain, and bleeding. From September fifth to the twenty-second, he counted thirty cases and twenty-two deaths.",
  [G("stat", a="22", b="DEATHS COUNTED, SEPT. 5–22, 1976, BY THE BUMBA ZONE'S CHIEF MEDICAL OFFICER", c="LATER STUDIES FOUND MORE THAN 120 CASES · " + SRC_JID)], dict(kind="drive")),
 ("He was undercounting. Later studies found more than one hundred twenty cases in those weeks, and more than half were tied to injections.",
  [C("TBD_mystery2", 1.0)], dict(kind="tense")),
 ("On September twenty-third, a national team traveled from Kinshasa, led by a microbiologist, Jean-Jacques Moo-yem-bay Tahm-foon. Their first guess was typhoid or yellow fever.",
  [C("TBD_team", 1.0)], dict(kind="normal")),
 ("They took liver samples from three nurses who had died. And they took a sick Belgian nun, a midwife who had been delivering babies, back to the capital. Two commercial flights, with another sister and a priest.",
  [C("TBD_flight", 1.0)], dict(kind="calm")),
 ("In Kinshasa, the tests for yellow fever were inconclusive. On September twenty-eighth, just before the nun died, a Belgian doctor took one more sample of her blood.",
  [C("TBD_lab1", 1.0)], dict(kind="slow")),
 ("In early October, a helicopter team of Belgian and French doctors flew to Yambuku. Their advice was drastic. Close the hospital. And put the whole Bumba Zone, two hundred seventy-five thousand people, under strict quarantine.",
  [C("TBD_heli", 1.0)], dict(kind="drive")),
 ("The advice was accepted. Airplanes stopped landing. People stopped moving between villages. Riverboats were forbidden to dock along the Zaire River.",
  [C("TBD_river", 1.0)], dict(kind="tense")),
 ("By the end, thirteen of the hospital's seventeen staff had fallen ill. Eleven of them were dead.",
  [G("phases", kicker="YAMBUKU MISSION HOSPITAL STAFF · 1976", title="THE STAFF", left=dict(label="STAFF", num="17", desc="PEOPLE"),
     right=dict(label="DIED", num="11", desc="STAFF MEMBERS"), active=1, footer=SRC_JID)], dict(kind="slow", gap=0.8)),

 # ---------------- III. THE BROKEN VIAL ----------------
 ("Meanwhile, the nun's blood was crossing the world.",
  [G("chapter", case="SEPT. 29 – OCT. 14, 1976", n="III", t="THE BROKEN VIAL")], dict(gap=1.0, kind="calm")),
 ("It reached the Institute of Tropical Medicine in Antwerp, Belgium, on September twenty-ninth. The vial had broken on the way. A piece of her liver arrived the next day.",
  [C("TBD_antwerp", 1.0)], dict(kind="tense")),
 ("A young microbiologist named Peter Pee-oh and two colleagues put the samples into cell cultures. The cells began to die. Then an electron microscopist, Vim Yah-kob, looked at what was inside them.",
  [C("TBD_lab2", 1.0)], dict(kind="drive")),
 ("It looked like Marburg virus, a known and feared killer. So the World Health Organization gave an order. Send everything, immediately, to a laboratory built to hold the deadliest viruses.",
  [G("doc", header="WORLD HEALTH ORGANIZATION · OCTOBER 1976", title="SEND ALL SPECIMENS NOW", tsize=80, body="Antwerp is told to ship to Porton Down, in Britain. Some samples go on to the CDC in Atlanta.",
     source=SRC_JID)], dict(kind="drive")),
 ("There was one more problem. In Antwerp, and in Paris, scientists had worked on an open bench. Lab coats, gloves, and bleach. A thermos arrived in Paris from Kinshasa, and a test tube inside it broke.",
  [C("TBD_lab3", 1.0)], dict(kind="tense")),
 ("In Atlanta, Patricia Webb, James Lange and Karl Johnson had almost nothing to work with. A few drops of serum from a recovered patient, squeezed from a black cotton plug in a broken test tube.",
  [C("TBD_cdc1", 1.0)], dict(kind="calm")),
 ("They tested it against a known Marburg virus. The survivor's blood did not react. It reacted only to the new virus. On October thirteenth, photographs were taken of a virus nobody had ever seen.",
  [C("TBD_em", 1.0)], dict(kind="drive")),
 ("It looked like Marburg. It was not Marburg. It was something new.",
  [C("TBD_em", 9.0)], dict(kind="punch", gap=1.0)),

 # ---------------- IV. TWO OUTBREAKS ----------------
 ("And it was not alone.",
  [G("chapter", case="JUNE – NOVEMBER 1976", n="IV", t="TWO OUTBREAKS")], dict(gap=1.0, kind="calm")),
 ("In late September, the World Health Organization learned of a similar disease killing people in southern Sudan. It had started even earlier, on June twenty-seventh, in the town of En-zah-ra.",
  [C("TBD_sudan", 1.0)], dict(kind="tense")),
 ("Many of the first victims worked in a cotton factory, where bats hung from the rafters. The disease then spread to the town of Ma-ree-dee, mostly through hospitals and close contact. Many health workers were infected.",
  [C("TBD_cotton", 1.0)], dict(kind="calm")),
 ("In the factory's cloth room, thirty-seven percent of the workers were infected. The Sudan outbreak would sicken two hundred eighty-four people.",
  [C("TBD_cotton", 9.0)], dict(kind="calm")),
 ("Were the two outbreaks connected? Investigators looked hard for a link, and found none. A traveler could cover the distance in four days. But the two viruses turned out to be different.",
  [C("TBD_map2", 1.0)], dict(kind="question")),
 ("The numbers showed it. In Zaire, two hundred eighty of three hundred eighteen patients died. In Sudan, one hundred fifty-one of two hundred eighty-four.",
  [G("phases", kicker="1976 · TWO DIFFERENT VIRUSES", title="DEATHS AMONG CASES", left=dict(label="ZAIRE · 318 CASES", num="88%", desc="DIED"),
     right=dict(label="SUDAN · 284 CASES", num="53%", desc="DIED"), active=0, footer="SOURCES: WHO BULLETIN 1978 · BREMAN ET AL., J INFECT DIS 2016")], dict(kind="drive")),

 # ---------------- V. THE NAME ----------------
 ("The virus needed a name.",
  [G("chapter", case="OCTOBER 1976 – 1977", n="V", t="A NAME")], dict(gap=1.0, kind="calm")),
 ("Karl Johnson, the scientific director of the International Commission, wanted to make sure the people of Yambuku would not be stigmatized. A village should not be remembered as the home of a plague.",
  [C("TBD_name1", 1.0)], dict(kind="calm")),
 ("So he looked at the map and picked a river. The Ebola River, about sixty kilometers from Yambuku, and not even in the outbreak area. The Commission accepted the name in Kinshasa. A meeting in London in nineteen seventy-seven accepted it too.",
  [C("TBD_map", 6.0)], dict(kind="drive")),
 ("That is why a disease from Yambuku carries the name of a river it never touched.",
  [C("TBD_river", 8.0)], dict(kind="slow", gap=0.8)),

 # ---------------- VI. ELEVEN WEEKS ----------------
 ("Now the outbreak had to be stopped.",
  [G("chapter", case="OCTOBER – NOVEMBER 1976", n="VI", t="ELEVEN WEEKS")], dict(gap=1.0, kind="calm")),
 ("On October eighteenth, an International Commission gathered in Kinshasa. Scientists from Zaire, Belgium, France, Britain, South Africa and the United States. Several of them knew smallpox eradication.",
  [C("TBD_team2", 1.0)], dict(kind="drive")),
 ("Teams searched about five hundred fifty villages, house by house. They found cases in fifty-five of them.",
  [G("stat", a="55", b="OF ABOUT 550 VILLAGES SEARCHED HOUSE BY HOUSE HAD CASES", c=SRC_WHO)], dict(kind="drive")),
 ("The measures sound simple. Isolate every sick person. Bury the dead quickly. Trace everyone who had contact. And the communities accepted them.",
  [C("TBD_village", 1.0)], dict(kind="tense")),
 ("The virus turned out to be less contagious than anyone feared. Family members of a sick person caught it about five percent of the time. The highest risk, about twenty percent, was among spouses, parents, children, brothers and sisters.",
  [G("cards3", kicker="HOW OFTEN FAMILY MEMBERS CAUGHT IT", title="SECONDARY ATTACK RATE", cards=[dict(h="5%", t="All household contacts"), dict(h="20%", t="Closest relatives: spouse, parent, child, sibling"), dict(h="38", t="Confirmed survivors")],
     footer=SRC_WHO)], dict(kind="calm")),
 ("Blood tests later found only thirty-eight survivors, and several of them had barely been sick at all. That hinted the virus had been in the area before.",
  [C("TBD_village", 9.0)], dict(kind="calm")),
 ("In Kinshasa, an infected health worker moved around the city freely for at least forty-eight hours. Everyone expected a second outbreak. It never came. Staff at the hospital were kept from moving about for three weeks.",
  [C("TBD_kin", 1.0)], dict(kind="tense")),
 ("Doctors also tried the one idea they had. They collected blood plasma from survivors, hoping it carried protection. In November, a worker at the Porton Down laboratory was stuck by a needle with infected material.",
  [C("TBD_porton", 1.0)], dict(kind="calm")),
 ("The worker got an experimental drug, interferon, and two units of survivor plasma shipped urgently from Zaire. The worker recovered. Whether the plasma helped, nobody knows.",
  [C("TBD_porton", 9.0)], dict(kind="calm")),
 ("When it was over, there had been three hundred eighteen cases, and two hundred eighty deaths. Eighty-eight percent. And the outbreak was stopped in less than eleven weeks.",
  [G("stat", a="280", b="DEATHS AMONG 318 CASES · STOPPED IN LESS THAN 11 WEEKS", c="YAMBUKU, ZAIRE · 1976 · " + SRC_JID)], dict(kind="drive", gap=0.8)),

 # ---------------- VII. WHAT IT LEFT ----------------
 ("What did they leave behind?",
  [G("chapter", case="1976 – TODAY", n="VII", t="WHAT IT LEFT")], dict(gap=1.0, kind="calm")),
 ("Two rules from that autumn are still used. A maximum incubation period of twenty-one days. And a forty-two-day quarantine for a population that was exposed.",
  [G("phases", kicker="RULES FROM 1976 STILL IN USE", title="21 AND 42", left=dict(label="MAXIMUM INCUBATION", num="21", desc="DAYS"),
     right=dict(label="QUARANTINE OF EXPOSED POPULATION", num="42", desc="DAYS"), active=1, footer=SRC_JID)], dict(kind="drive")),
 ("They also left a question nobody could answer. Where did the virus come from? The teams collected insects, rodents, pigs, antelopes and bats. None of them grew the virus.",
  [C("TBD_bats", 1.0)], dict(kind="question")),
 ("In nineteen seventy-nine, a new team sampled more than sixteen hundred animals, including four hundred sixty-three bats. Every test was negative. The World Health Organization says today that fruit bats are thought to be the natural hosts.",
  [C("TBD_forest", 1.0)], dict(kind="calm")),
 ("And in nineteen seventy-seven, one more case turned up in the village of Tan-dah-la, in the same country, with no known link to Yambuku. The virus, investigators concluded, was already living in the region.",
  [C("TBD_forest", 9.0)], dict(kind="tense")),
 ("Then came twenty thirteen to twenty sixteen, in West Africa. More than eleven thousand deaths, among more than twenty-eight thousand cases. In nineteen seventy-six, it took about five weeks to raise an international alert. In Guinea, it took more than twelve.",
  [C("TBD_wa1", 1.0)], dict(kind="tense")),
 ("The scientists who were there in nineteen seventy-six wrote a review of the lessons. One warning has not gone away. Contaminated injections, they write, remain a constant danger.",
  [G("quote", q="Contaminated injections, as occurred in 1976, remain a constant danger.", w="BREMAN ET AL. · JOURNAL OF INFECTIOUS DISEASES · 2016")], dict(kind="slow")),
 ("Today there are two licensed vaccines against Ebola virus disease, and two antibody treatments that the World Health Organization recommends.",
  [C("TBD_vax", 1.0)], dict(kind="calm")),
 ("In September twenty twenty-five, the Democratic Republic of the Congo declared its sixteenth outbreak since that first one. It was declared over on December first, with forty-five deaths.",
  [C("TBD_wa2", 1.0)], dict(kind="calm")),
 ("Five syringes. A broken vial. A few drops of serum on a cotton plug. That is how the world first met a virus it had never seen, and how a few scientists, at open benches, named it.",
  [C("TBD_em", 15.0)], dict(kind="slow", gap=1.0)),
 ("Next on KEPT ALIVE: more stories about how medicine keeps people alive. Subscribe so you don't miss them.",
  [G("stat", a="SUBSCRIBE", b="REAL MEDICINE · REAL FOOTAGE", c="KEPT ALIVE")], dict(kind="calm", gap=0.8)),
 ("For education only. This is not medical advice. If you have a health concern, talk to a doctor.",
  [G("end", label="KEPT ALIVE · OUTBREAK 013", stamp="EBOLA 1976")], dict(kind="calm", gap=6.0)),
]


# ---------------- footage plan (auto-allocated windows; see FOOTAGE.md) ----------------
# No public-domain film of the 1976 outbreak exists, so 1976 lines run over maps, documents and CLEARLY LABELED footage of the same kind of work from later outbreaks.
import random
def _tag(h, k): return (h, k)
CL = {  # clip -> (label, kicker); label must describe what is literally in the picture
 "cdc_tpBZkSPxX58": ("FOREST VILLAGE FROM THE AIR · FROM A CDC VIDEO", "EASTERN DR CONGO · 2019 · NOT 1976"),
 "cdc2_tpBZkSPxX58": ("EBOLA TREATMENT CENTER AND VILLAGE LIFE · CDC VIDEO", "DR CONGO · 2019 · NOT 1976"),
 "cdc_Vaksx_Tko_g": ("FREETOWN AND RIVER SCENES · CDC VIDEO", "SIERRA LEONE · 2015 · NOT 1976"),
 "cdc_XDnyqgapbZM": ("CONAKRY AND CLINIC STAFF · CDC VIDEO", "GUINEA · 2014–2016 · NOT 1976"),
 "cdc2_XDnyqgapbZM": ("CDC EMERGENCY OPERATIONS CENTER · CDC VIDEO", "ATLANTA · 2014–2019 · NOT 1976"),
 "cdc_XqAtVDP_ELE": ("CDC FIELD AND LAB WORK · CDC VIDEO", "WEST AFRICA · 2014–2016 · NOT 1976"),
 "cdc_fHnw9W_GdaM": ("EBOLA CHECKPOINT AND COMMUNITY MEETING · CDC VIDEO", "SIERRA LEONE · 2014–2016 · NOT 1976"),
 "cdc2_fHnw9W_GdaM": ("VILLAGE AND COMMUNITY MEETING · CDC VIDEO", "WEST AFRICA · 2014–2016 · NOT 1976"),
 "cdc_DNBL_Exso9Q": ("CDC EBOLA RESPONSE · CDC VIDEO", "WEST AFRICA · 2014 · NOT 1976"),
 "cdc2_DNBL_Exso9Q": ("CDC EBOLA RESPONSE · CDC VIDEO", "2014 · NOT 1976"),
 "cdc_NkwJTYYCIbs": ("CDC TRAINING IN THE FIELD · CDC VIDEO", "GUINEA-BISSAU · 2018 · NOT 1976"),
 "cdc_rwdkVenedZQ": ("CONTACT TRACING AND LAB WORK · CDC VIDEO", "WEST AFRICA · 2014–2015 · NOT 1976"),
 "cdc2_rwdkVenedZQ": ("CONTACT TRACING, STREETS AND HOMES · CDC VIDEO", "WEST AFRICA · 2014–2015 · NOT 1976"),
 "dvids_375113": ("ARMY ENGINEERS BUILD AN EBOLA TREATMENT UNIT · DVIDS", "LIBERIA · NOV. 2014 · NOT 1976"),
 "dvids_384510": ("ARMY AVIATION SUPPORTS THE EBOLA RESPONSE · DVIDS", "LIBERIA · DEC. 2014 · NOT 1976"),
 "dvids_391346": ("ARMY MOBILE LAB TEAM · DVIDS", "LIBERIA · FEB. 2015 · NOT 1976"),
 "dvids_767761": ("EBOLA VACCINE AND LAB WORK · DVIDS", "U.S. MILITARY RESEARCH · NOT 1976"),
 "dvids_408352": ("AIR TRANSPORT FOR THE EBOLA RESPONSE · DVIDS", "OPERATION UNITED ASSISTANCE · 2014–15 · NOT 1976"),
 "dvids_408353": ("OPERATION UNITED ASSISTANCE IN LIBERIA · DVIDS", "2014–15 · NOT 1976"),
 "dvids_408349": ("OPERATION UNITED ASSISTANCE · DVIDS", "2014–15 · NOT 1976"),
 "dvids_481513": ("ISOLATION SYSTEM TRAINING ON A C-17 · DVIDS", "SCOTT AFB, ILLINOIS · AUG. 2016 · TRAINING"),
 "dvids_693718": ("PROTECTIVE EQUIPMENT TRAINING · DVIDS", "BURUNDI · 2019 · TRAINING"),
 "dvids_420240": ("PORTABLE ISOLATION CHAMBER FOR AIR TRANSPORT · DVIDS", "DOBBINS AIR RESERVE BASE · TRAINING"),
 "dvids_397998": ("MEDICAL EMERGENCY EXERCISE · DVIDS", "TRAINING EXERCISE · NOT 1976"),
 "dvids_403250": ("LIBERIA EBOLA RESPONSE · DVIDS", "2014 · NOT 1976"),
 "dvids_744922": ("AIR TRANSPORT AND MAPS · DVIDS", "EBOLA RESPONSE · NOT 1976"),
 "dvids_1005522": ("TRANSPORT ISOLATION SYSTEM · DVIDS 3D MODEL", "U.S. MILITARY · NOT 1976"),
}
WIN = {  # pool -> [(clip, lo, hi)]
 "field": [("cdc_tpBZkSPxX58", 22, 33), ("cdc2_tpBZkSPxX58", 9, 18), ("cdc_Vaksx_Tko_g", 0, 11), ("dvids_408353", 19, 32), ("cdc2_fHnw9W_GdaM", 12, 25), ("cdc_Vaksx_Tko_g", 24, 33), ("cdc2_rwdkVenedZQ", 15, 30), ("cdc_NkwJTYYCIbs", 8, 17), ("cdc_XqAtVDP_ELE", 20, 30), ("dvids_408349", 32, 38), ("cdc2_DNBL_Exso9Q", 45, 63), ("cdc_DNBL_Exso9Q", 78, 90), ("cdc2_tpBZkSPxX58", 0, 9), ("cdc_tpBZkSPxX58", 73, 84), ("dvids_408353", 6, 12), ("dvids_403250", 22, 44), ("cdc_XDnyqgapbZM", 45, 56)],
 "lab": [("cdc_rwdkVenedZQ", 11, 22), ("cdc_XqAtVDP_ELE", 51, 59), ("dvids_767761", 17, 41), ("dvids_391346", 8, 22)],
 "ops": [("cdc_DNBL_Exso9Q", 62, 73), ("cdc2_XDnyqgapbZM", 18, 36), ("cdc_XDnyqgapbZM", 56, 67), ("cdc_fHnw9W_GdaM", 44, 55)],
 "heli": [("dvids_384510", 14, 55), ("dvids_408352", 6, 19), ("dvids_408352", 38, 45), ("dvids_744922", 30, 36)],
 "ppe": [("dvids_481513", 8, 17), ("dvids_481513", 19.5, 26), ("dvids_693718", 30, 36), ("dvids_693718", 15, 30), ("dvids_420240", 3, 15), ("dvids_397998", 10, 30), ("dvids_1005522", 10, 30)],
 "trace": [("dvids_408352", 13, 19), ("cdc2_rwdkVenedZQ", 0, 8), ("cdc_fHnw9W_GdaM", 34, 45), ("cdc2_fHnw9W_GdaM", 12, 25)],
 "wa": [("cdc_DNBL_Exso9Q", 38, 56), ("cdc2_DNBL_Exso9Q", 9, 18), ("dvids_744922", 15, 25), ("dvids_375113", 8, 55), ("cdc_fHnw9W_GdaM", 34, 45), ("dvids_408353", 6, 38), ("dvids_408349", 13, 19)],
 "drc": [("cdc2_tpBZkSPxX58", 9, 18), ("cdc_tpBZkSPxX58", 73, 84), ("cdc2_tpBZkSPxX58", 0, 9)],
}
WIN["bg"] = [("dvids_375113", 8, 55), ("dvids_384510", 14, 55), ("dvids_744922", 0, 14), ("dvids_767761", 0, 17), ("dvids_693718", 0, 15), ("dvids_481513", 8, 40), ("cdc_DNBL_Exso9Q", 0, 34), ("dvids_403250", 22, 44),
 ("dvids_408349", 0, 13), ("dvids_408352", 19, 38), ("dvids_408353", 38, 50), ("cdc2_XDnyqgapbZM", 18, 36), ("dvids_397998", 5, 85), ("dvids_408353", 12, 38), ("cdc2_DNBL_Exso9Q", 45, 63), ("cdc_Vaksx_Tko_g", 24, 33)]
FALLBACK = ["field", "ops", "trace", "wa", "lab", "heli", "ppe", "drc"]
POOL_OF = {"TBD_open": "field", "TBD_road": "field", "TBD_clinic": "field", "TBD_women": "field", "TBD_mystery1": "field", "TBD_mystery2": "field", "TBD_team": "ops", "TBD_flight": "heli",
 "TBD_lab1": "lab", "TBD_heli": "heli", "TBD_river": "field", "TBD_lab2": "lab", "TBD_lab3": "lab", "TBD_cdc1": "lab", "TBD_em": "lab", "TBD_cotton": "field", "TBD_name1": "field",
 "TBD_team2": "ops", "TBD_village": "trace", "TBD_porton": "lab", "TBD_bats": "field", "TBD_forest": "field", "TBD_wa1": "wa", "TBD_vax": "lab", "TBD_wa2": "drc"}
MAPS = {  # placeholder -> map graphic (our own, labeled)
 "TBD_map": dict(kicker="YAMBUKU · NORTHERN ZAIRE · 1976", title="ZAIRE, NOW THE DR CONGO", footer="SOURCE: WHO BULLETIN 1978 · MAP: KEPT ALIVE",
   map=dict(bounds=[[10, -8], [36, 12]], highlight={180: "#0E3A35"}, rings=[dict(ll=[23.3, 1.1], r=44, n=3, d=0.4, color="#F2B33D")],
            cities=[dict(ll=[23.3, 1.1], name="YAMBUKU", sub="MISSION HOSPITAL · 120 BEDS", d=0.3, color="#F2B33D"), dict(ll=[15.3, -4.3], name="KINSHASA", sub="CAPITAL", d=0.5, anchor="start")])),
 "TBD_map2": dict(kicker="TWO OUTBREAKS · 1976", title="ZAIRE AND SUDAN", footer="SOURCE: WHO BULLETIN 1978 · BREMAN ET AL., 2016",
   map=dict(bounds=[[10, -6], [38, 12]], highlight={180: "#0E3A35", 728: "#3A1C1C"}, arcs=[dict(from_=[23.3, 1.1], to=[29.5, 4.7])],
            cities=[dict(ll=[23.3, 1.1], name="YAMBUKU", sub="ZAIRE · 318 CASES", d=0.3, color="#F2B33D", anchor="end"), dict(ll=[29.5, 4.7], name="NZARA · MARIDI", sub="SUDAN · 284 CASES", d=0.6, color="#FF5A4A")])),
 "TBD_antwerp": dict(kicker="THE NUN'S BLOOD · SEPT. 28 – OCT. 13, 1976", title="KINSHASA TO ANTWERP, ATLANTA", footer="SOURCE: BREMAN ET AL., J INFECT DIS 2016",
   map=dict(bounds=[[-100, -8], [32, 58]], highlight={180: "#0E3A35", 56: "#143A44", 826: "#143A44", 840: "#143A44"},
            arcs=[dict(from_=[15.3, -4.3], to=[4.4, 51.2], d=0.3, bend=-0.15), dict(from_=[4.4, 51.2], to=[-1.7, 51.1], d=1.0, bend=0.2), dict(from_=[-1.7, 51.1], to=[-84.4, 33.8], d=1.6, bend=0.18)],
            cities=[dict(ll=[15.3, -4.3], name="KINSHASA", d=0.2, anchor="start"), dict(ll=[4.4, 51.2], name="ANTWERP", sub="OCT. 5 SENT ON", d=0.5, anchor="end", dy=-60), dict(ll=[-1.7, 51.1], name="PORTON DOWN", sub="ARRIVED OCT. 5", d=1.1, anchor="end", dy=20), dict(ll=[-84.4, 33.8], name="ATLANTA · CDC", sub="OCT. 11–13", d=1.7, color="#F2B33D")])),
 "TBD_sudan": dict(kicker="SOUTHERN SUDAN · 1976", title="NZARA AND MARIDI", footer="SOURCE: BREMAN ET AL., J INFECT DIS 2016 · CDC",
   map=dict(bounds=[[22, 0], [36, 9]], highlight={728: "#3A1C1C", 180: "#0E3A35"}, rings=[dict(ll=[29.5, 4.7], r=44, n=3, d=0.4, color="#FF5A4A")],
            cities=[dict(ll=[29.5, 4.64], name="NZARA", sub="FIRST DEATHS · JUNE 27", d=0.3, color="#FF5A4A", anchor="end"), dict(ll=[29.47, 4.92], name="MARIDI", sub="AUGUST 6", d=0.8, anchor="start", dy=-80)])),
 "TBD_kin": dict(kicker="KINSHASA · 1976", title="THE CAPITAL DID NOT BURN", footer="SOURCE: BREMAN ET AL., J INFECT DIS 2016",
   map=dict(bounds=[[10, -8], [28, 6]], highlight={180: "#0E3A35"}, arcs=[dict(from_=[23.3, 1.1], to=[15.3, -4.3], d=0.3, bend=-0.2)],
            cities=[dict(ll=[23.3, 1.1], name="YAMBUKU", d=0.2, color="#F2B33D", anchor="end"), dict(ll=[15.3, -4.3], name="KINSHASA", sub="NO URBAN OUTBREAK", d=0.9, color="#6CF29A")])),
}
_rng = random.Random(13)
_cur, _used = {}, {}
def _take(pool, dur):
    c = WIN[pool]
    for k in range(len(c)):
        idx = (_cur.get(pool, 0) + k) % len(c); clip, lo, hi = c[idx]; key = (clip, lo, hi)
        at = _used.get(key, lo)
        if at + dur <= hi + 0.01:
            _used[key] = at + dur + 0.5; _cur[pool] = idx + 1; return (clip, round(at, 1))
    return None
def _pick(pool, n, dur):
    out = []
    for _ in range(n):
        got = _take(pool, dur)
        if not got:
            for fb in FALLBACK:
                got = _take(fb, dur)
                if got: break
        if not got: raise SystemExit(f"footage pool exhausted at pool {pool}")
        out.append(got)
    return out
def _expand():
    for i, (txt, shots, o) in enumerate(LINES):
        sh0 = shots[0][0] if shots and not shots[0][0].startswith("g:") else None
        if sh0 and sh0.startswith("TBD_"):
            name = sh0; words = len(txt.split()); secs = words / 2.6
            if name in MAPS:
                m = dict(MAPS[name]); mp = dict(m["map"]); mp["arcs"] = [dict(a, **{"from": a["from_"]}) for a in mp.get("arcs", [])]
                for a in mp["arcs"]: a.pop("from_", None)
                m["map"] = mp
                LINES[i] = (txt, [G("map", **m)], o); continue
            pool = POOL_OF[name]; n = 1 if secs < 8 else 2 if secs < 15 else 3; dur = max(3.0, round(secs / n + 0.8, 1))
            picks = _pick(pool, n, dur)
            labs = {CL[c][0] for c, _ in picks}
            lab, kick = CL[picks[0][0]] if len(labs) == 1 else ("FOOTAGE FROM LATER EBOLA RESPONSES · CDC · DVIDS", "NOT 1976")
            LINES[i] = (txt, [C(cl, st, mode="fit") for cl, st in picks], dict(o, tag=(lab, kick)))
_expand()
def _bg():
    for i, (txt, shots, o) in enumerate(LINES):
        if all(sh[0].startswith("g:") for sh in shots):
            est = min(16.0, len(txt.split()) / 2.6 + o.get("gap", 0.45) + 1.0)
            clip, at = _take("bg", est) or _take("bg", 6.0) or ("dvids_375113", 10.0)
            LINES[i] = (txt, [(n_, ss_, dict(o_, bg=(clip, at))) for n_, ss_, o_ in shots], o)
_bg()

DISPLAY = [
 ("Moo-yem-bay Tahm-foon", "Muyembé-Tamfun"), ("Peter Pee-oh", "Peter Piot"), ("Vim Yah-kob", "Wim Jacob"), ("En-zah-ra", "Nzara"), ("Tan-dah-la", "Tandala"), ("Ma-ree-dee", "Maridi"), ("Boomba Zone", "Bumba Zone"),
 ("nineteen seventy-six", "1976"), ("nineteen seventy-seven", "1977"), ("nineteen seventy-nine", "1979"), ("twenty thirteen to twenty sixteen", "2013 to 2016"), ("twenty twenty-five", "2025"),
 ("one hundred twenty beds", "120 beds"), ("one hundred twenty cases", "120 cases"), ("two hundred seventy-five thousand", "275,000"), ("two hundred eighty of three hundred eighteen", "280 of 318"),
 ("one hundred fifty-one of two hundred eighty-four", "151 of 284"), ("three hundred eighteen cases, and two hundred eighty deaths", "318 cases, and 280 deaths"), ("five hundred fifty villages", "550 villages"),
 ("fifty-five of them", "55 of them"), ("sixteen hundred animals", "1,600 animals"), ("four hundred sixty-three bats", "463 bats"), ("eleven thousand deaths", "11,000 deaths"), ("twenty-eight thousand cases", "28,000 cases"),
 ("eleven of the hospital's seventeen", "11 of the hospital's 17"), ("thirteen of the hospital's seventeen", "13 of the hospital's 17"), ("forty-eight hours", "48 hours"), ("forty-two-day", "42-day"), ("twenty-one days", "21 days"),
 ("Eighty-eight percent", "88 percent"), ("eleven weeks", "11 weeks"), ("sixty kilometers", "60 kilometers"), ("forty-five deaths", "45 deaths"), ("sixteenth", "16th"),
]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))  # longest first

META = dict(
    case=CASE, label="KEPT ALIVE · OUTBREAK",
    title="Yambuku 1976",
    hint="Yambuku, Ebola, Ngoy Mushola, Muyembe-Tamfun, Piot, Wim Jacob, Karl Johnson, Nzara, Maridi, Bumba, Porton Down, chloroquine",
    imgs={}, mute_nat=sorted({sh[0] for _l in LINES for sh in _l[1] if not sh[0].startswith("g:")}),
    training=["dvids_481513", "dvids_693718", "dvids_420240", "dvids_397998"],
    credit=("Footage (public domain, U.S. government): CDC videos on YouTube/Internet Archive and U.S. DoD via DVIDS, from later Ebola outbreaks (2014-2019), labeled NOT 1976. No film of the 1976 outbreak is used."
            r"\NSources: WHO Bulletin 1978 (International Commission); Breman et al., J Infect Dis 2016; CDC; WHO. Maps and graphics: KEPT ALIVE."
            r"\NAppearance of U.S. government visual information does not imply endorsement. KEPT ALIVE is an independent channel, not affiliated with the CDC, WHO or DoD."
            r"\NFor education only. This is not medical advice."),
)
