# Fact-check 018 Yellow fever volunteers (independent pass, 2026-12-08)

LIMITS: the primary pages (DTIC ADA399177, NLM Note, UVA, PBS, Lind, PMC5208459, AMA J Ethics) could NOT be opened in this pass (web_client returned nothing after ~10 min; WebFetch permission not granted). The check is therefore against sources.md plus domain knowledge. Items marked [VERIFY] must be re-read at the primary page, or softened/cut as proposed. Indices = position in LINES (0-based).

## Must fix (claims not supported or internally inconsistent)

1. LINES[49] "...essentially wiped out in less than a hundred and fifty days." Problem: control began Feb 1901 (Feb 16 per PMC) and the last death was Sept 28 1901 (more than 200 days); a viewer can compute this. Source basis is only a Military Medicine sentence of unknown start point. Proposed: "...essentially wiped out within months." (or drop the number and the DISPLAY entry).
2. LINES[44] "Reed welcomed Finlay at Camp Lazear to see the tests." sources.md itself says this is not re-verified (PBS, earlier run). Cut or hedge. Proposed: "And Finlay's old theory finally had evidence behind it. Finlay lived to see his idea proved. He died in Havana in nineteen fifteen."
3. LINES[37] "...Spanish volunteers panicked. Agramonte recalled that Reed said they had lost all interest in the progress of science and left the camp. That source of volunteers ended there." The "Reed said" attribution is a summarizer reading [VERIFY]; "ended there" overclaims (Spanish volunteers are generally reported as participating into early 1901). Proposed: "After a case on December fifteenth, Agramonte recalled, many of the Spanish volunteers panicked and lost interest in the progress of science."
4. LINES[35] "...One ethics article gives larger sums for this phase, but the contract itself says one hundred." Implies the AMA is wrong; the AMA figures may belong to a different contract/phase. Proposed: "Other accounts give different sums for later volunteers, but the surviving contract says one hundred."
5. LINES[33] "...recently arrived at the port of Havana." "Port of Havana" is not in any source (Tiscornia was cut). Proposed: "recently arrived in Cuba."
6. LINES[8] / graphic "NOT IMMUNE" and "Newcomers like these had no immunity." Stronger than source (line 7 already says "mostly"). Proposed spoken: "Newcomers like these usually had little immunity." Graphic: "MOSTLY NOT IMMUNE" or "ARRIVED FROM SPAIN, AUG-DEC 1899".
7. LINES[40] "seven people were infected, and other sources say eight. Three died ... those deaths led to an order to suspend experiments on American soldiers." Mixes "infected" (MilMed 7) with "inoculated" (PMC 8). Clara Maass was a nurse, not a soldier; sources.md marks the suspension scope WEAK. Proposed: "By the Military Medicine count, seven cases; another source says eight were inoculated. Three died, including an American nurse, Clara Maass. According to the Military Medicine history, the deaths led to an order to suspend such experiments."
8. LINES[15] Reed to Carter, indirect speech "...than everything else put together." Exact wording of the 26 Feb 1901 letter not confirmed here [VERIFY PMC2866391]. Proposed (safe): "...said Carter's work did more than anything else to impress him with the importance of an intermediate host."
9. LINES[13] "Finlay himself gave the Board its first mosquitoes." Historians usually say Finlay supplied mosquito EGGS from which the Board bred its colony. [VERIFY MilMed]. Proposed: "And Finlay himself gave the Board the mosquito eggs it began with." (use only if page says eggs; else "mosquitoes" stays).

## Should fix (wording / attribution)

10. LINES[29-30] Kissinger "without seeking pay": sources.md rates it WEAK (implied "also"); some modern accounts say he accepted the contract money. Line 30 already attributes to Agramonte, which is fine; change "Kissinger volunteered without seeking pay" to "Agramonte wrote that Kissinger volunteered 'in the interest of humanity and the cause of science.'" and drop "Moran ... made the same condition" (already stated at LINES[1]). Verify the quoted words on the graphic [VERIFY MilMed epilogue].
11. LINES[38] "On one side, ... volunteers who knew the name of the disease" - unsourced (purpose clause was cut). Proposed: "volunteers who had been told the risks"? Not sourced either. Best: delete that clause. Also "a historian in the ... Journal of Ethics" - author's credential not confirmed [VERIFY]; proposed "an article in the AMA's Journal of Ethics argues". "mattered as much as bravery" is stronger than "haphazard"-level source; proposed "also played a part."
12. LINES[17] graphic title "THE FIRST POSITIVE CASE": the Note numbers cases; "first positive" is not their wording. Proposed title: "CARROLL · AUGUST 1900".
13. LINES[12] "a young Johns Hopkins scientist" - Lazear was 34; proposed "a Johns Hopkins-trained scientist".
14. LINES[6] 462 deaths/yr is uncited in Lind (sources.md). Currently "One article puts..." - acceptable only if the article is named. Proposed: "One estimate puts the average at roughly four hundred sixty deaths a year" or cut and keep the 310 figure (LINES[9]).
15. LINES[47] graphic "12 -> 6" compares 2 months with 10 months; spoken line is accurate, graphic subtitle should say "JAN-FEB vs. MAR-DEC 1901" (not "rest of 1901" is fine, but add "10 MONTHS").
16. LINES[23] "...the parasite of yellow fever." Quote is correct historically (Board thought a parasite) but LINES[5] says it is a virus; add "(the Board's word)" after the quote or say "what they called a parasite".
17. LINES[48] "The last death of the occupation" - source says last death Sept 28 1901 (Lind). Occupation ended May 1902; proposed: "The last yellow fever death in Havana that year was on..." wait: sources say no cases to July 1902; keep "The last death in Havana was on September twenty-eighth, nineteen oh one."
18. LINES[22] Death place "Columbia Barracks" not re-verified (sources.md residual) [VERIFY NLM Note].
19. LINES[45] "he wrote" (Gorgas convinced) - source of the writing not named; proposed "and, by his own account, was convinced".

## Footage-claim pairing
- LINES[0-2]: voice describes a wire-screened wood building and Moran; footage k18_open = Tampa 1898 tents. Every shot must carry "ILLUSTRATIVE · NOT THIS EVENT · U.S. ARMY CAMP, TAMPA 1898"; line 1 over k18_mosq must say "MOSQUITO FILM, 1940s" and NOT "Aedes aegypti" (footage_plan: species unconfirmed). The header comment in episode.py still says 'TODAY' labels - ignore, use footage_plan labels.
- LINES[16-18, 20-22] hospital/lab clips under Carroll, Dean, Lazear: must not show patient faces; label as era stock, not the persons.
- LINES[51] k18_end "Walter Reed hospital today" - label "TODAY"; the 1909 hospital is not the current one.
- No gore, no treatment advice, no patient naming problem found. Named: Moran, Kissinger, Dean, Benigno, Maass - all in official histories; acceptable. Benigno is named in a published contract; keep.
- DISPLAY: "nineteen fifteen" (LINES[44]) has no entry (stays in words; harmless); "a hundred and fifty days" entry goes away if fix 1 is applied; "fourteen feet by twenty" unused.

## Checked and OK (consistent with sources.md and known history)
Dec 21 1900 / Dec 25 illness; Carroll dates; Lazear Aug 16/Sept 13/18/25; Camp Lazear Nov 20; Kissinger Dec 5/8; Benigno contract terms; Pan-American Congress Feb 6 and JAMA Feb 16 1901; 12 deaths Jan-Feb then 6; Reed died Nov 23 1902 age 51; Gorgas Panama 1904; Finlay Aug 14 1881 and death 1915; 310 deaths in 1900; culex/Stegomyia/Aedes naming; "None died" at Camp Lazear (widely stated).

## titles.md
- Title A "The Men Who Let Mosquitoes Bite Them to Solve Yellow Fever": OK; "Solve" is mild - safer "...to Prove How Yellow Fever Spreads" (check <=60 chars).
- Title B "Camp Lazear: The 1900 Experiment That Beat Yellow Fever": FAIL - "beat" false (disease not beaten; Havana control did the work) and it starts with a place name (owner rule). Use "The 1900 Experiment That Explained Yellow Fever".
- Title C "He Volunteered to Be Bitten: Yellow Fever, Cuba 1900": OK (Moran), true.
- Thumbnails: "$100 IN GOLD" must be tied to the Spanish contract (add chip "SPANISH VOLUNTEER'S CONTRACT") because Moran/Kissinger are said to have refused pay; "REAL CONTRACT" ok. "LET IT BITE" ok. "DIED 1900" with Lazear portrait ok. Mosquito photo/footage needs chip "TODAY"/"ILLUSTRATIVE". Verify licence of the Camp Lazear photo before use.

## Verdict: PASS-WITH-FIXES (apply items 1-9 and title B before TTS; 10-19 recommended; primary pages re-read for [VERIFY] items strongly advised)
