# Independent fact-check — EP 29 (Doss, Okinawa). 2026-12-24
Checked against the page copies in /home/claude/src_029 and /home/claude/src_029b (army.mil, CMOHS, DocsTeach descriptions, LOC, NWW, DVB). All MUST-FIX items below were APPLIED in episode.py and tts_spec.json (identical text), titles.md, PREP.md. episode.py parses; tts_spec.json loads. Spoken words now 1,758 (was 1,717). Voice not ordered. Nothing committed.

## MUST-FIX (applied)
1. L1 "said the true figure might have been fifty" -> "estimated the number at fifty". DVB: "Doss estimated the number at fifty"; "true figure" claimed more than the source.
2. L5 "Doss registers with a statement that his convictions forbid..." -> "The Library of Congress says he registered for the draft on those terms: convictions that forbid taking part in war as a combatant, but permit military service in a noncombat status." LOC applies the quoted wording to Doss; the script now attributes it. (LOC never says "1-A-O" of Doss himself; the script does not either. NWW adds he "shunned the title" CO; script already says he preferred "conscientious cooperator".)
3. L6 "discharged as mentally unfit" -> "discharged for mental illness" (NWW wording).
4. L8 Bronze Star: added "and the museum says he earned one on Guam as well". NWW: Bronze Star on Guam plus a second at Leyte; DVB/LOC: Leyte only. L27's "Bronze Star with an Oak Leaf Cluster" (two awards) contradicted a Leyte-only L8.
5. L11 "the last large battle of the Pacific war" -> "one of the last large battles of the Pacific war" (army.mil: "one of the last and biggest"; DVB's "last large engagement" is of WWII, not the Pacific).
6. L15 date disagreement was incomplete: added "The Virginia biography places it on the first day of the fighting." (DVB: "On the first day he was credited with rescuing seventy-five men"). Now all three: NWW about May 5, Army about a week in plus Sabbath, DVB first day; citation gives no date. "May fifth was a Saturday" kept (true).
7. L25 Gornto "a platoon leader" is not in the source. DocsTeach: "a medic with Gornto's platoon". Now "whose platoon Doss served with as a medic".
8. L25 Baker "swears an affidavit" -> "gives an affidavit" (DocsTeach says affidavit; "swears" is inference).
9. L26 Hodge "sends it up to Tenth Army" -> "approves it, and it goes on to the commander of Tenth Army" (DocsTeach: recommendation "went to the commander of the 10th Army for consideration"; Hodge approved recommending, not the award).
10. L28 "always called being a medic the most rewarding work" -> "was always proud of his service, and called being a medic the most rewarding work there is" (army.mil: "always proud of his service, saying...").
11. L29 "would not swear to it" (invented characterization) -> "put it lower".
12. Stat card L16 "DOSS, AS QUOTED IN 2015: ABOUT 50" -> "DOSS, PER VIRGINIA BIOGRAPHY: ABOUT 50" (Doss died 2006; 2015 is the biography's date, not a quote date).
13. Stat card L29 source line SRC_NWW -> SRC_CIT (card text is a synthesis, not an NWW claim).
14. titles.md Title B "The Army Credits Him With 75 Men" (Army's own citation says 75 CASUALTIES; contradicts the episode's thesis) -> "He Wouldn't Carry a Rifle. Was It 75 Men, or 50?" (48 chars).
15. titles.md Thumbnail C third element "'75'" -> "'75?'" (never a bare 75 beside his face).
16. PREP.md trailer line 3 stated the 50/100/75 story as fact -> attributed to "the Virginia state biography" and added "We cannot check the count." (now 88 words; L0/L1/L15/L16 wording, no new claims).

## Verified OK (no change)
Citation text and the on-screen quote card match CMOHS/NWW verbatim; 400 ft; approximately 75 casualties; 2 May/200 yd; two days later/8 yd/four trips; 5 May plasma (no dose); 25 ft/100 yd; 21 May Shuri/legs/5 hours/tank/arm/300 yd. DVB 12 May stated and "we follow the citation". Born 7 Feb 1919 Lynchburg; one year high school; ship joiner 1941; deferment offered; quote (DVB). Shoes/transfer (AMY); court-martial attempt, Sabbath, no meat (NWW/DVB). 307th/77th; Guam July 1944; Glover quote (AMY). 35 ft overhang, cargo nets, tunnels, nickname, markings removed/unarmed (NWW, attributed). "Dear God..." reportedly; knot; "no way of getting back" (DVB). Reported dead/Lynchburg/letter to mother (AMY). Randle 24 Jun, quote word-for-word from DocsTeach description; Hodge 5 Jul, 24th Corps. Brister 29 Apr-8 May. Truman quote, 12 Oct, corporal, fifteen men (DVB 14 others), first and (NWW) only in WWII; Purple Heart 2 OLC, Bronze Star OLC (LOC). Six years hospitals; died 2006 aged 87; Matthew 7:12 (NWW). Religion wording respectful and exact (Seventh-day Adventist; Sabbath; "conscientious cooperator"; no evangelism). No dialogue or thoughts invented. No medical advice. No wounds/blood planned on screen. Title A 63 chars, C 57 chars, all true (A: "credited with" per DVB; "He Thought It Was 50" per DVB).

## NOTES (not changed)
- Randle quote and all five statements: only DocsTeach descriptions were readable; script says "The National Archives description quotes it", which is honest. The statements are NOT quoted.
- L11 "Its objective is the Maeda Escarpment": NWW says 307th moved into the line on 29 Apr and B Co climbed on 2 May; "objective" is a mild simplification. Citation: 1st Battalion assaulted the escarpment.
- L12 marker removal rests on NWW alone; attributed in script. Keep.
- Footage tag for L28 (hospitals, death 2006) is k29_pac, chipped "GUAM AND LEYTE, 1944"; picture/narration mismatch is labelled illustrative but consider k29_tr or a card there.
- EARLIER SHORT s018 (episodes/s018-doss-coastguard-koningsdam): title "He Saved About 75 Men", line "The Army credits him with rescuing about seventy-five men", hook "~75 MEN" state the number more firmly than EP 29. Not edited (separate episode). If already published, consider a pinned comment or description line pointing to EP 29's "the number is debated". s018 says "only known CO ... WWII"; EP 29 "the museum says the only one in WWII": compatible.
- s040 trailer (sources.md line 15) must use EP 29's opening differently from s018 ("Desmond Doss refused to carry a rifle...").
- Description draft in titles.md must carry the footage/credit disclosure and the source list at FINISH.
- The fetch for NWW/DVB/LOC was not repeated; src_029b copies were read directly (they match the quotes used).
