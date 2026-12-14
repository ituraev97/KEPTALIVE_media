# s033 independent fact-check (2026-12-14)
Opened: PBS timeline and Lind Library (relay copies in /tmp/w33/web; direct WebFetch blocked), PMC5050466 (WebFetch direct), archive.org djvu text of Dust Off (direct), AFMS Ott article + af.mil 109558 + Nanney p.11 (relay copies), archive.org metadata for all 8 films.

## MUST-FIX (all applied)
1. s2 line 1 + hook + title + meta: "60 km from where the FIRST outbreak happened" is wrong. Breman says ~60 km from Yambuku, and the 1976 Sudan (Nzara) outbreak is a separate event (paper: "first 2 outbreaks"). Now "from Yambuku, site of the 1976 outbreak"; hook "[60 KM FROM YAMBUKU]"; title "...60 km From Yambuku #shorts".
2. s2 line 2: dropped bare "In 1976" duplicate; now "In late August" (paper: late August 1976, Yambuku Mission Hospital, then Zaire).
3. s2 line 3: "its members later wrote" -> "he and other commission members later wrote" (Johnson is the 12th co-author; attribution now accurate, no pretence of independent source).
4. s2 line 5: "Yambuku stayed out of it" kept (paper's stated reason); London/Kinshasa split into separate sentences ("Commission members accepted the name in Kinshasa"). Line 4 shortened to "outside the epidemic area" (paper: "not in the area of the epidemic"). Now 94 words (was 98, then 103 mid-edit).
5. s3 line 4 (+meta desc): Dust Off p.13 says the approval chain was laborious "especially early in the war" and was later shortened. Added "Early in the war," and "finally"; desc "early in the war".
6. s4 line 4/meta/credit/label: "The Air Force Museum counts 1,176,048 / 46" over-attributes. The af.mil page only carries "(Courtesy Air Force Museum)" at the foot; the sentence is the article's. Now "An Air Force article counts..."; description "An Air Force article (courtesy Air Force Museum)"; CRED4/LAB4 changed to "af.mil article". "died en route" wording kept.
7. s4 line 3: 15,000/one death is Nanney 1998 (not AFMS); added "Nanney's history says" (Nanney: "lifted 15,000 patients from Tunisia, with only one death in flight" by 29 May 1943, Twelfth Air Force). Dropped "Hospital" to hold 95 words.
8. s1 line 4: "twelve" now "twelve deaths" (display "12 deaths"), so the 462/yr vs 12 (Jan-Feb only) comparison is not read as a year of cases.

## Verified OK (no change)
- s1: PBS 14 Aug 1881 paper (title "Hypothetically Considered"), "met with silence", "next two decades", July 1900 board visit at home in old Havana, Aug began testing, no cases Sept 1901-July 1902 ("Following Army efforts"). Lind: 462 avg 1890-1900, 12 deaths Jan-Feb 1901 (462 uncited there; "one paper reports" is adequate). Source conflict noted: Lind gives the last death as 28 Sept 1901 while PBS says no cases from Sept 1901; Short attributes to PBS and does not claim a cause. "U.S. Army board" = PBS "United States Army Yellow Fever Board". Hook text is Finlay's 1881 claim as a bare assertion; acceptable (true today, framed by year) but a stricter reading would add "FINLAY SAID".
- s2: 250 km, 60 km, Kinshasa, London 1977 after some debate, stigma reason all verbatim in PMC5050466. No treatment claims.
- s3: p.11 eleven aircraft/three operational detachments/about 17,700 (detachments' number; other helicopters also evacuated, not claimed); p.13 no radios ("helicopters themselves"), smoke signals and hand gestures, chain, "often delayed a mission for hours", "already died". Hook says "helicopters" for "aircraft" (fine, H-13s).
- s4: Ott never before flown, 16 Jan 1943 orders, five patients (2 litter, 3 ambulatory), Karachi to Walter Reed, no special instructions or medical supplies, "less than a week... 11,000 miles". No patient named; patients' conditions not mentioned. No safety claim made from the 46.
- Footage metadata: NPC-1474 Feb 1944 (Kwajalein/Funafuti mosquito control), 111-ADC-3999 Apr 1945 Manila insecticide, 111-LC-44268 Congo July 1960 Ndolo, 111-ADC-8761 Mar 1951 Wonju, 8744 Taegu 13 Mar 1951, NPC-90 Dec 1942 Guadalcanal, NPC-8943 Mar 1945 Iwo Jima. All labelled illustrative / NOT the event; none pretends to be another event. s2 Congo 1960 Army film is soldiers, not the 1976 outbreak: label OK. s3 8761 title also covers Fort Mason embarkation: keep windows within Wonju helicopter footage.
- Medical-safety (RUNBOOK 0): no treatment/dosage/vaccine claims, no patient names/faces, disclaimer + independence line present in all 4 metas.

## Could not verify
- LoC film 98501054: archive.org metadata empty (date/licence). The "Edison/LoC 1898, PD" claim rests on the writer's note; check at build or drop that credit.
- PBS and Lind pages read from relay copies only (WebFetch blocked); content is internally consistent with the quoted text.
- Whether "(Courtesy Air Force Museum)" covers the whole af.mil article or only the photo; wording now neutral.
- 022 long publish date for the s4 trailer (long_run link) - not checked.

## Verdict
No Short needs dropping. All four are 94-96 spoken words, titles <= 60 chars before " #shorts" (s3 title is 63 with the tag, 55 without). Not pushed, not voiced.

## Build notes (2026-12-14, after check)
LoC 98501054 dropped (credit/label/desc, footage not used). s2 line 5 visual changed from the quote card to footage (variety gate 16% > 15%); spoken text untouched. s4 composite regraded (contrast/unsharp) after qa_gate picture FAIL on soft film. autocuts.py run on all k33_* composites. motion_check: s2 0, s4 0, s1 2 (REPEAT 3.6/3.3 = duplicate frames in 111-adc-3999 60p source), s3 2 (JUMP 4.5, 6.5 = film hitches); not reduced to 0.
