# Fact-check EP 22 - STATUS: SELF-AUDIT DONE 2026-12-13; INDEPENDENT CHECK NOT YET DONE (VOICE NOT ORDERED)
Why: this START run had no tool to launch a separate subagent (no Agent tool in the session), and RUNBOOK section 0 requires an independent check BEFORE the voice is ordered. So the author re-read every spoken line, on-screen card, tag, title and thumbnail idea against the opened pages (sources.md table, rows 1-45) and fixed what failed. That is NOT independent. The orchestrator must run a separate checker (inputs: episode.py, sources.md, titles.md, /home/claude/src22/*.txt, /tmp/w22/AAFMedicalServicesInWWII.txt, /tmp/w22/DTIC_ADA440397.txt) and then order the voice with exactly:
  python3 tools/cinema/tts_client.py request-spec ka022 episodes/022-flight-nurses-albania/tts_spec.json --creds /tmp/drive_creds.json --voice keptalive --hint "Ott, Karachi, Khartoum, Maduguri, Accra, Bolling, Dishroon, Bowman, Constantine, Catania, Bari, Grottaglie, Albania, Hasan Gina, Berat, Agnes Jensen, Lloyd Smith, OSS, Hayes, Lineberry, Aleda Lutz, Prestwick, Mitchel, Eisenhower, C-47, C-54, P-38"
  (tts_spec.json is the file `pipeline/tts_ep.py request` would write: same code path; regenerate it if episode.py changes: python3 pipeline/tts_ep.py request ka022 <ep> would also send the order, so rebuild the json by the snippet in the report instead.)
## Fixes made in the self-audit (6)
1. "ten months before Albania" -> "almost ten months" (17 Jan to 8 Nov 1943 = 9 months 22 days).
2. Surgeon General line narrowed to the source's words: "skeptical that airplanes could play a big part in bringing patients home" (AFMS-Ott: "significant role in evacuating patients to the U.S.").
3. "The history says only that faster arrival ... reduced deaths" -> "The history's own conclusion is that ..." (Nanney also says air evacuation was at least as safe as ground/sea and cut costs: "only" over-claimed).
4. "Of the three who could sit up" -> "three ambulatory patients" (source: "three ambulatory cases").
5. "local vendors" -> "locals" (source: "locals charged her patients for their meals").
6. Total people on the Albania plane NOT stated anywhere (sources say 25, 26, 29, 30, 31 and the Air Force history 13 nurses + 17 technicians): script says only "thirteen flight nurses, their medical technicians, and the flight crew".
## For the independent checker (traps found while writing)
- Dates inside [AFMS-Odyssey] are wrong ("January 9, 1945"; "November 15" for Berat): script uses Jensen's Dec 28 / Jan 6 and AFMS's "March" only. Confirm "reached safety in March" is acceptable on that page alone.
- Distance 650 mi (AFMS) vs 800+ mi (Jensen): both attributed. Time to Smith: 3 weeks (AFMS) vs 1 month (Jensen): script says "within a month".
- 1,176,048 / 46 are an Air Force Museum count (af.mil page); Craven & Cate's patients table counts legs (one patient up to three times) and Nanney gives 1.34 million air evacuations: script never says these are "the same count" - check wording line "An Air Force history counts ...".
- Eisenhower: quoted words are Nanney's quote of what he "told the press"; "rated alongside sulfa, penicillin, plasma, whole blood" is Nanney's paraphrase ("thought that air evacuation was as important as ...").
- Digits read from djvu OCR only: 1,176,048; 46; 15,000; 61,000; 4,755; 8,767; 117,151; 212,819 (sum-checked); 1,651; 196; 3,500: confirm on page images (Nanney leaves n20-n27 region; Craven & Cate p.208 and p.210).
- Footage tags: every k22_* line carries an ILLUSTRATIVE / NOT <event> chip (see _TAG); pages are labelled DOCUMENT.
- Thumbnail ideas and titles in titles.md (title B "11,000 miles" = AFMS-Ott "about eleven thousand miles"; "5 patients"; "never flown").
