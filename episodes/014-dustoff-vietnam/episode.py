# KEPT ALIVE · THE SAVE 014 — Dust Off: How Army Helicopter Ambulances Changed Who Survived in Vietnam
# Each entry: (vo_text, shots, opts). shot: C(clip, start) | G(graphic, **opts). opts: gap, tag, kind (calm|punch|tense|slow|drive|question)
# Source: Dorland & Nanney, "Dust Off: Army Aeromedical Evacuation in Vietnam" (CMH Pub 90-28, 1982, public domain; archive.org dustoffarmyaerom00dorl_0); Vietnam Center & Archive (Texas Tech) Dustoff exhibit. See sources.md.
# Picture plan (to be finished by the NEXT run): no 1962-68 film exists for most lines -> maps, document crops of the CMH book, NARA films (labelled by year/unit) and 2026 DVIDS hoist/medevac TRAINING footage labelled "NOT VIETNAM".
C = lambda i, s, **k: (str(i), s, k)
G = lambda name, **k: ("g:" + name, 0, k)
CASE = "THE SAVE · 014"
S = "<span style=\"color:#2BB3A3\">{}</span>"
SRC = "SOURCE: DORLAND & NANNEY, DUST OFF (U.S. ARMY CMH, 1982)"

LINES = [
 # ---------------- COLD OPEN ----------------
 ("July first, nineteen sixty-four. A helicopter hovers over a battlefield in the Mekong Delta, and an adviser on the ground is telling the pilot to leave.",
  [C("TBD_open", 1.0)], dict(kind="punch")),
 ("Enemy fire is hitting his aircraft. An American sergeant, an adviser, wounded in the leg by mortar shrapnel, is down there, with several wounded Vietnamese soldiers. An adviser radios him to get out of the area. His answer, as the Army's official history records it: When I have your wounded. Other accounts word it slightly differently.",
  [C("TBD_open", 8.0)], dict(kind="tense")),
 ("He did not make it back. The pilot was Major Charles Kelly. The Army's history says the spirit he set, flying for the wounded first, stayed with Dust Off until the end of the war.",
  [G("title", kicker=CASE, title="DUST OFF", sub="THE HELICOPTER " + S.format("AMBULANCES") + " OF VIETNAM", size=230)], dict(kind="drive", gap=2.0)),

 # ---------------- I. FIVE HUEYS ----------------
 ("Start in April nineteen sixty-two, when almost nothing about this was ready.",
  [G("chapter", case="APRIL 1962", n="I", t="FIVE HUEYS")], dict(gap=1.0, kind="calm")),
 ("The Army's fifty-seventh Medical Detachment, Helicopter Ambulance, arrived in Vietnam with five Hueys. They set up in the seaside town of Nha Trang. The unit had not been authorized a cook, so its commander got six months of C-rations.",
  [C("TBD_map", 1.0)], dict(kind="calm")),
 ("Its men made up their own survival kits from whatever they could find. A machete, canned water, a compass, extra ammunition, a signaling mirror. They had to improvise.",
  [C("TBD_kit", 1.0)], dict(kind="normal")),
 ("The first mission came on May twelfth: a request from Tuy Hoa, sixty-five kilometers up the coast. An American captain advising Vietnamese forces had a very high fever, and was carried to the Eighth Field Hospital. Soon after, the unit began evacuating Vietnamese soldiers too. But most of that summer, the helicopters waited.",
  [C("TBD_heli1", 1.0)], dict(kind="calm")),
 ("By the end of June, the detachment had evacuated only twelve Americans and fourteen Vietnamese soldiers. Most of the fighting was far to the south, out of range.",
  [G("stat", a="26", b="PATIENTS EVACUATED BY THE 57TH BY THE END OF JUNE 1962", c="12 AMERICANS · 14 VIETNAMESE · " + SRC)], dict(kind="drive")),
 ("There was also a rule in the way. According to the history, the U.S. Military Assistance Advisory Group prohibited the unit from evacuating Vietnamese soldiers and civilians. The commander, Captain John Temperelli, found that unrealistic. He had to work closely with local officials, and to use Vietnamese radio channels, so the unit ended up honoring their requests.",
  [C("TBD_radio", 1.0)], dict(kind="normal")),
 ("In the years ahead, the history says, the air ambulances carried the wounded of all nationalities, even those of the enemy.",
  [G("doc", header="U.S. ARMY CENTER OF MILITARY HISTORY · 1982", title="DUST OFF: ARMY AEROMEDICAL EVACUATION IN VIETNAM", tsize=58, body="In the years ahead the air ambulances carried the wounded of all nationalities, even those of the enemy.", source=SRC)], dict(kind="calm")),

 # ---------------- II. THE NAME ----------------
 ("For a year, the unit did not even have a name on the radio.",
  [G("chapter", case="1963", n="II", t="A NAME ON THE RADIO")], dict(gap=1.0, kind="calm")),
 ("The pilots used the word Army and the tail number of the aircraft. A helicopter whose serial number ended in one-two-three-four-five was simply Army one-two-three-four-five. And they talked among themselves on any vacant frequency they could find.",
  [C("TBD_radio", 8.0)], dict(kind="normal")),
 ("Major Lloyd Spencer took command in late February nineteen sixty-three, and later that year decided that had to change. He went to the Navy office that controlled every call word in South Vietnam and read through a list of unused ones.",
  [C("TBD_book", 1.0)], dict(kind="calm")),
 ("Most were better for assault helicopters. One was not. Dust Off. The countryside was dry, and a helicopter landing in a field blew dust, dirt, blankets and shelter halves all over the men on the ground. The name stuck for the rest of the war.",
  [C("TBD_dust", 1.0)], dict(kind="drive")),
 ("Spencer also protected the mission. Commanders wanted to use his helicopters for routine errands. With the support of General Joseph Stilwell, he kept the unit on its medical work. If it carried healthy passengers at all, the passengers had to be ready to be dropped off in the middle of nowhere, if a call came in.",
  [C("TBD_heli2", 1.0)], dict(kind="normal")),

 # ---------------- III. KELLY ----------------
 ("Then, in nineteen sixty-four, the unit got its leader.",
  [G("chapter", case="1964", n="III", t="THE KELLY RULE")], dict(gap=1.0, kind="calm")),
 ("Major Charles Kelly, from Georgia, took command of the fifty-seventh. The history calls him gruff and stubborn. His motto, as recalled by the Vietnam Archive at Texas Tech: No compromises. No rationalization. Fly the mission. Now.",
  [C("TBD_kelly", 1.0)], dict(kind="punch")),
 ("When higher commands pressed the unit to put removable red crosses on helicopters and accept general-purpose missions, Kelly did something different. He told his men the fifty-seventh must prove its worth beyond any shadow of doubt. So the unit stopped waiting for requests, and began to look for missions.",
  [C("TBD_night", 1.0)], dict(kind="tense")),
 ("Kelly himself flew almost every night. At dusk, he and his crew left Soc Trang and headed southwest over marshes, toward Ca Mau, an old haunt of the Viet Minh that the French had never been able to dislodge.",
  [C("TBD_night", 9.0)], dict(kind="tense")),
 ("When the Army Medical Service's aviation office tried to send new pilots to nonmedical units for combat training, Kelly wrote back in late June. Quote. Our job is evacuation of casualties from the battlefield. This we are doing day and night, without escort aircraft, and with only one ship for each mission.",
  [G("doc", header="MAJ. CHARLES L. KELLY · JUNE 1964 · AS QUOTED IN THE ARMY HISTORY", title="OUR JOB IS EVACUATION OF CASUALTIES FROM THE BATTLEFIELD", tsize=54, body="This we are doing day and night, without escort aircraft, and with only one ship for each mission.", source=SRC)], dict(kind="calm")),
 ("Days after he wrote it, on July first, he got the call from near Vinh Long, the one we began with. A bullet passed through the open side door. He murmured, my God, and died. The helicopter rolled over and crashed. His crew survived, and was later picked up by other Dust Off aircraft, along with the wounded.",
  [C("TBD_open", 15.0)], dict(kind="slow")),
 ("He received the Distinguished Service Cross, after his death. The history says the men of the fifty-seventh heard that General Stilwell, Kelly's commander for the last six months, wept at the news. At Soc Trang, Captain Patrick Brady took over Detachment A. The commander of the Thirteenth Aviation Battalion called him in and asked what would change now that Kelly was gone. Brady told him the unit would keep flying missions exactly as Kelly had taught them, accepting any call for help.",
  [C("TBD_brady", 1.0)], dict(kind="calm")),

 # ---------------- IV. THE HOIST ----------------
 ("Two years later, the mission got a new tool, and a new kind of danger.",
  [G("chapter", case="MAY 1966", n="IV", t="THE HOIST")], dict(gap=1.0, kind="calm")),
 ("The Army Surgeon General's Office said as early as November nineteen sixty-two that air ambulances needed a hoisting device. Mounted just inside the cabin door of the Huey, the winch could lower a litter or a harness to soldiers on the ground below, where a helicopter could not land. The standard hoist eventually fitted to later Hueys could lift up to six hundred pounds on one load, and lower about two hundred fifty feet.",
  [C("TBD_hoist1", 1.0)], dict(kind="normal")),
 ("The first hoist mission in Vietnam was flown on May seventeenth, nineteen sixty-six, at Nha Trang. Within a week, the hoist proved unreliable, prone to jam and break during a lift. It was grounded two months for repairs and redesign.",
  [C("TBD_hoist2", 1.0)], dict(kind="tense")),
 ("It stayed a maintenance problem for the rest of the war. And the history says it functioned well enough to save several thousand lives. But the history says the crews knew a helicopter at a high hover was the most vulnerable target in the war.",
  [C("TBD_hoist3", 1.0)], dict(kind="calm")),
 ("The numbers back them up. In the peak years, nineteen sixty-five to sixty-nine, only about one mission in sixty used the hoist. Yet one out of every ten enemy hits on air ambulances happened on a hoist mission. The history says a standard mission took an enemy hit about once every three hundred eleven trips. A hoist mission, once every forty-four. The history calls them seven times as dangerous.",
  [G("stat", a="7×", b="HOIST MISSIONS WERE ABOUT SEVEN TIMES AS DANGEROUS AS STANDARD ONES", c="ENEMY HIT ONCE PER 44 HOIST TRIPS VS. ONCE PER 311 STANDARD TRIPS · " + SRC)], dict(kind="drive")),
 ("About eight thousand hoist missions were flown in the war.",
  [C("TBD_hoist4", 1.0)], dict(kind="slow")),

 # ---------------- V. BRADY ----------------
 ("And then there was the fog.",
  [G("chapter", case="JANUARY 6, 1968", n="V", t="THE DAY IN THE FOG")], dict(gap=1.0, kind="calm")),
 ("On the night of January fifth, nineteen sixty-eight, a South Vietnamese patrol came back to a camp in the mountains west of Chu Lai with wounded men. A Special Forces medic called for a Dust Off. The first helicopter could not land. Fog and darkness hid the ground.",
  [C("TBD_fog1", 1.0)], dict(kind="calm")),
 ("At seven in the morning, another crew tried and failed. Then Major Patrick Brady, the same Brady who had been in Soc Trang, and his crew volunteered. The fog was so thick that none of them could see their own rotor tips.",
  [C("TBD_fog2", 1.0)], dict(kind="tense")),
 ("So Brady lowered his side window, and tilted the helicopter sideways. The rotor blades blew enough fog away for him to make out the trail below. Hovering slowly along it, drawing enemy fire, he found the camp. He landed in a clearing less than twenty meters square, between the camp's defensive wires, loaded two critical patients and four others, and climbed out through the fog.",
  [C("TBD_fog3", 1.0)], dict(kind="tense")),
 ("That was his first mission of the day. Another call came in. A company of the hundred ninety-eighth Light Infantry Brigade had been hit the evening before, and for nine hours the enemy pounded it with mortars and rockets. By dawn it had sixty wounded. Another pilot had tried to reach it and had to turn back, because of vertigo in the zero visibility.",
  [C("TBD_fog4", 1.0)], dict(kind="normal")),
 ("Brady found a hole in the clouds, dropped to treetop level, and flew twenty minutes low over the valley. His surprise approach, the history says, threw off the enemy's aim. He landed. His medical team loaded the most seriously wounded. And he came back, again and again. Three other helicopters tried to follow his route. None of them could make it all the way.",
  [C("TBD_fog5", 1.0)], dict(kind="drive")),
 ("On four trips into that valley, he and his crew evacuated eighteen litter patients and twenty-one walking wounded. The history says nine of those soldiers certainly would not have survived the hours before the fog lifted.",
  [G("stat", a="39", b="WOUNDED CARRIED OUT IN FOUR TRIPS: 18 ON LITTERS, 21 WALKING", c="NINE OF THEM, THE HISTORY SAYS, WOULD NOT HAVE LIVED UNTIL THE FOG LIFTED · " + SRC)], dict(kind="drive")),
 ("And that was only part of his day. By night he had flown three aircraft and evacuated fifty-one wounded soldiers, including from a minefield, where a mine went off five meters from his crew. For that one day, Patrick Brady received the Medal of Honor.",
  [C("TBD_brady", 9.0)], dict(kind="slow")),

 # ---------------- VI. THE NUMBERS ----------------
 ("So did it work? The Army's own history tried to count.",
  [G("chapter", case="1962–1973", n="VI", t="THE NUMBERS")], dict(gap=1.0, kind="calm")),
 ("From May nineteen sixty-two through March nineteen seventy-three, the air ambulances moved between eight hundred fifty thousand and nine hundred thousand allied military personnel and Vietnamese civilians. About half were Vietnamese. About forty-five percent were U.S. military personnel.",
  [G("stat", a="850,000+", b="PEOPLE CARRIED BY ARMY AIR AMBULANCES, MAY 1962 TO MARCH 1973", c="BETWEEN 850,000 AND 900,000 · ABOUT HALF VIETNAMESE · ABOUT 45% U.S. MILITARY · " + SRC)], dict(kind="drive")),
 ("Now the comparison the authors drew. Of Army soldiers admitted to a medical facility, the share who died was four point five percent in World War Two. Two point five percent in Korea. And two point six percent in Vietnam, in a country with bad roads and thick jungle, and despite many hopeless patients the helicopters brought in just before they died.",
  [G("cards3", kicker="DEATHS AMONG ARMY SOLDIERS ADMITTED TO A MEDICAL FACILITY", title="THREE WARS", cards=[dict(h='4.5%', t='WORLD WAR II', size=100), dict(h='2.5%', t='KOREA', size=100), dict(h='2.6%', t='VIETNAM', size=100)], footer=SRC)], dict(kind="tense")),
 ("Another measure, deaths as a share of hits, fell from twenty-nine point three percent in World War Two, to twenty-six point three in Korea, to nineteen percent in Vietnam. But without that link between the battlefield and the hospitals, it seems likely, they wrote, that the death rate would have been higher, perhaps even higher than in World War Two. The history adds that helicopter evacuation was only one part of the care.",
  [C("TBD_num1", 1.0)], dict(kind="calm")),
 ("The cost fell hardest on the aviators. About fourteen hundred Army officers and warrant officers served as air ambulance pilots. About forty were killed by hostile fire or crashes induced by it. Another hundred eighty were wounded or injured by hostile fire. Forty-eight more died in non-hostile crashes, many at night and in bad weather. Slightly more than a third of the aviators became casualties. And air ambulances were lost to hostile fire at three point three times the rate of other helicopter missions.",
  [G("cards3", kicker="ARMY AIR AMBULANCE PILOTS IN VIETNAM · ABOUT 1,400 SERVED", title="THE PRICE", cards=[dict(h='≈ 40', t='KILLED BY HOSTILE FIRE*', size=100), dict(h='≈ 180', t='WOUNDED OR INJURED BY HOSTILE FIRE', size=100), dict(h='48', t='KILLED IN NON-HOSTILE CRASHES', size=100)], footer="*INCLUDES CRASHES INDUCED BY HOSTILE FIRE · " + SRC)], dict(kind="tense")),
 ("The next time you hear a helicopter ambulance overhead, you are hearing the descendant of an idea that Kelly's unit fought to protect: that a medical aircraft's job is the wounded.",
  [C("TBD_today1", 1.0)], dict(kind="slow")),
 ("Next time, on KEPT ALIVE: another place where the clock decided who lived. Stay with us.",
  [G("end", title="NEXT: THE SAVE", sub="SUBSCRIBE · KEPT ALIVE")], dict(kind="calm")),
 ("For education only. This is not medical advice. If you have a health concern, talk to a doctor.",
  [G("end", title="FOR EDUCATION ONLY", sub="NOT MEDICAL ADVICE")], dict(kind="calm", gap=2.0)),
]


# ---- picture plan (built 2026-12-03): real shots only, every footage line carries a lower-third label ----
IMGDIR = "/home/claude/work/stills014"
_PLAN = {'1': [['d69_lz', 1.0, None]], '2': [['d69_air', 22.0, None], ['d69_n1', 1.0, None], ['d69_air', 26.0, None]], '5': [['d69_pad24b', 1.0, None], ['d69_n1', 7.0, None]], '6': [['d69_crew', 1.0, None]], '7': [['lc_pad', 1.0, None], ['d69_pad24b', 9.3, None], ['lc_pad', 8.3, None]], '9': [['d69_map', 1.0, None], ['d69_n1', 13.0, None], ['d69_crew', 12.9, None]], '12': [['d69_rotor', 9.0, None], ['lc_pad', 15.7, None]], '13': [['img', 'p42', 'pan'], ['lc_pad', 23.8, None]], '14': [['d69_n1', 19.0, None], ['d69_land', 1.0, None]], '15': [['d69_pad24b', 16.7, None], ['lc_pad', 31.4, None]], '17': [['d69_emblem', 1.0, None], ['d69_n1', 26.0, None]], '18': [['d69_land', 9.6, None], ['d69_walk', 16.5, None], ['d69_redcross', 1.0, None]], '19': [['d69_n2', 1.0, None], ['lc_pad', 40.8, None]], '21': [['d69_air', 23.9, None], ['d69_lz', 27.3, None], ['d69_n2', 8.0, None]], '22': [['d69_walk', 18.2, None], ['d69_redcross', 7.5, None], ['d69_rotor', 1.0, None]], '24': [['img', 'p83', 'pan'], ['mc13', 54.0, None], ['mc13', 60.0, None]], '25': [['mc13', 66.0, None], ['mc13', 84.0, None]], '26': [['mc13', 24.0, None], ['mc13', 90.0, None]], '28': [['mc13', 96.0, None]], '30': [['d69_n3', 1.0, None], ['d69_air', 31.3, None]], '31': [['d69_land', 23.5, None], ['d69_n3', 8.0, None]], '32': [['d69_air', 30.0, None], ['d69_redcross', 17.1, None], ['d69_lz', 51.5, None]], '33': [['d69_n4', 9.0, None], ['d69_crew', 20.8, None], ['d69_lz', 59.7, None]], '34': [['d69_redcross', 1.0, None], ['d69_n4', 16.0, None], ['d69_land', 39.1, None]], '36': [['img', 'p78', 'pan'], ['d69_emblem', 1.0, None]], '40': [['lc_pad', 48.0, None], ['d69_land', 47.4, None], ['d69_n2', 4.0, None]], '42': [['mc13', 102.0, None]]}
_BG = {'3': ['d69_air', 17.6], '8': ['d69_lz', 9.8], '10': ['d69_land', 56.2], '20': ['d69_air', 34.0], '27': ['d69_air', 24.0], '35': ['d69_air', 30.2], '37': ['d69_lz', 21.6], '38': ['d69_redcross', 9.3], '39': ['d69_air', 21.0], '41': ['d69_n1', 24.0], '43': ['d69_n1', 32.0], '44': ['d69_lz', 28.0], '4': ['d69_n1', 1.0], '23': ['d69_n1', 8.0], '11': ['d69_air', 25.0], '16': ['d69_air', 28.0], '29': ['d69_air', 35.0]}
_LAB = {
 "d69": ("1969 ARMY FILM · DUST OFF CREWS", "ILLUSTRATIVE · NOT THE EVENT DESCRIBED"),
 "lc": ("1967 ARMY FILM · AIR AMBULANCES", "ILLUSTRATIVE · NOT THE EVENT DESCRIBED"),
 "mc13": ("2026 · MARINE HOIST TRAINING", "NOT VIETNAM · TRAINING"),
 "img": ("U.S. ARMY CENTER OF MILITARY HISTORY · 1982", "BOOK PAGE · DUST OFF"),
 "mix": ("1967 + 1969 ARMY FILM · U.S. ARMY", "ILLUSTRATIVE · NOT THE EVENT DESCRIBED"),
}
def _apply():
    for k, shots in _PLAN.items():
        i = int(k) - 1; txt, _old, o = LINES[i]; new = []; kinds = set()
        for a, b, c in shots:
            if a == "img": new.append(("img:" + b, 0, dict(kb=c))); kinds.add("img")
            else:
                _n = globals().get("_N", 0); globals()["_N"] = _n + 1; _Z = [(1.0,.5,.5),(1.35,.2,.3),(1.2,.8,.7),(1.5,.5,.2),(1.25,.15,.8),(1.4,.85,.4),(1.0,.5,.5),(1.6,.35,.65)][_n % 8]
                new.append((a, b, dict(mode="fill" if not a.startswith("mc13") else "fit", fy=0.5, z=_Z[0], fx=_Z[1], fy2=_Z[2]))); kinds.add("d69" if a.startswith("d69") else "lc" if a.startswith("lc") else "mc13")
        kind = list(kinds)[0] if len(kinds) == 1 else ("mix" if kinds - {"img"} != {"mc13"} or True else "mc13")
        if kinds == {"img", "mc13"}: kind = "mc13"
        o2 = dict(o, tag=_LAB[kind]) if kind != "mc13" or True else o
        if len(new) > 1 and new[0][0].startswith("img:"): new = new[1:] + new[:1]
        LINES[i] = (txt, new, o2)
    for k, (c, at) in _BG.items():
        i = int(k) - 1; txt, shots, o = LINES[i]
        LINES[i] = (txt, [(n_, ss_, dict(o_, bg=(c, at))) for n_, ss_, o_ in shots], o)
_apply()

DISPLAY = [
 ("July first, nineteen sixty-four", "July 1, 1964"), ("nineteen sixty-four", "1964"), ("nineteen sixty-two", "1962"), ("nineteen sixty-three", "1963"), ("nineteen sixty-six", "1966"), ("nineteen sixty-eight", "1968"),
 ("nineteen sixty-five to sixty-nine", "1965 to 1969"), ("nineteen seventy-three", "1973"), ("sixty-five kilometers", "65 kilometers"), ("fifty-seventh", "57th"), ("Fifty-seventh", "57th"),
 ("six hundred pounds", "600 pounds"), ("two hundred fifty feet", "250 feet"), ("three hundred eleven", "311"), ("forty-four", "44"), ("seven times", "7 times"),
 ("eight thousand", "8,000"), ("eight hundred fifty thousand and nine hundred thousand", "850,000 and 900,000"), ("forty-five percent", "45 percent"),
 ("four point five percent", "4.5 percent"), ("two point five percent", "2.5 percent"), ("two point six percent", "2.6 percent"),
 ("twenty-nine point three percent", "29.3 percent"), ("twenty-six point three", "26.3"), ("nineteen percent", "19 percent"),
 ("fourteen hundred", "1,400"), ("forty-eight", "48"), ("hundred ninety-eighth", "198th"), ("Thirteenth", "13th"), ("fifty-one", "51"),
 ("eighteen litter patients and twenty-one walking wounded", "18 litter patients and 21 walking wounded"), ("sixty wounded", "60 wounded"),
]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))

META = dict(
    case=CASE, label="KEPT ALIVE · THE SAVE", title="Dust Off",
    hint="Kelly, Temperelli, Spencer, Stilwell, Retzlaff, Soc Trang, Nha Trang, Chu Lai, Tuy Hoa, Ca Mau, Vinh Long, Viet Minh, Huey",
    imgs={"p42": IMGDIR + "/pad_42.jpg", "p14": IMGDIR + "/pad_14.jpg", "p83": IMGDIR + "/pad_83.jpg", "p129": IMGDIR + "/pad_129.jpg", "p78": IMGDIR + "/pad_78.jpg"},
    mute_nat=sorted({sh[0] for _l in LINES for sh in _l[1] if not sh[0].startswith(("g:", "img:"))}),
    training=["mc13"],
    credit=("Footage (public domain, U.S. government): U.S. Army Signal Corps films 1967 and 1969 from the National Archives (via Internet Archive), shown as illustrations and labeled; U.S. Marine Corps hoist training 2026 via DVIDS, labeled NOT VIETNAM."
            r"\\NSource: Dorland and Nanney, Dust Off: Army Aeromedical Evacuation in Vietnam (U.S. Army Center of Military History, 1982). Maps and graphics: KEPT ALIVE."
            r"\\NAppearance of U.S. government visual information does not imply endorsement. KEPT ALIVE is an independent channel, not affiliated with any government agency."
            r"\\NFor education only. This is not medical advice."),
)


# ---- pauses (2026-12-03): relay QA needs the narration >= 12 dB over the pauses (mixcheck); gaps between lines were 0.45 s -> 1.9 s of music-only air.
for _i, (_t, _s, _o) in enumerate(LINES):
    if _i < len(LINES) - 1 and _o.get("gap", 0.45) < 1.9:
        _o["gap_old"] = _o.get("gap", 0.45); _o["gap"] = 1.9
