# Footage plan — EP 28 PANAMA 1905. Written 2026-12-20 (START run: NOTHING built, no TTS). Licences read from the archive.org metadata API on 2026-12-20 (see sources.md C); none of the 9 films is in used_clips.json, clips.json or any 013-027 plan.
HONEST LIMIT: no film of the 1905 epidemic, of a patient, of a ward, or of a dated 1905 sanitation crew exists in our set. Everything is ILLUSTRATIVE and chipped so. The mosquito-control sequence (k28_san) is from a 1927 compilation film, not 1905. The Gorgas portrait is the only real face of the man (LOC title 'Dr. William Gorgas (190?)').
VARIETY RISK: grey 1900s-1920s film; the 1927 film feeds three composites; the TR parade appears in two LOC films. Mitigation: windows are disjoint per composite and no window is used twice.

## Composites (windows in source seconds; plan_offsets.py allocates the offsets; `apply` already ran and patched episode.py: do NOT re-run it after the build)
| composite | windows | lines use | capacity |
|---|---|---|---|
| k28_dig | THRU1912 24-70, 112-232, 240-308; 1927 film 830-846 + 859.5-878 + 886-895.5, 896-918.5 + 924.5-949 + 952-959, 1004.5-1068.5, 1111.5-1153 + 1165.5-1179.5 + 1186-1208 + 1211-1220.5 + 1225.5-1244 + 1255-1266.5 (re-cut by the fact-check to skip the 1927 intertitles; first blocks keep their old 44/54/64 s lengths); PAIR1914 (Panamaby1914) 60-200 (never reached by the lines: the lines and cards use only the first ~235 s) | 184.5 s | 653 s |
| k28_town | 1919 film 636-700, 20-70, 76-170, 178-190, 218-232, 256-270; NWS21 (24-20) 24-48, 84-104, 120-136 | 147.1 s | 308 s |
| k28_people | Gorgas film 14-49; Taft 18-106; TR arrival 18-114; TR speaking 20-100; 1927 film 556-600 | 216.6 s | 343 s |
| k28_san | 1927 film 453.5-458.8 (the film's own shot of 'Colonel Gorgas'), 468.2-471.3, 478-488.2, 498.3-505.3, 513.3-527.2, 534.3-539.3 (re-cut by the fact-check: the old windows contained 1927 intertitles; 2 fps luma scan 2026-12-20) | 41.0 s (word estimate 42.1) | 44.5 s |
Offsets (k28_offsets.json; people re-balanced by hand 2026-12-20 after the fact-check lengthened lines 10, 15, 16): dig 0 / 36.3 / 78.0 / 108.1 / 139.4 / 176.5 (re-balance with real TTS durations at build); people 0 / 38.6 / 75.0 / 107.0 / 147.2 / 188.5; town 0 / 44.8 / 85.4 / 121.7 / 140.6; san 0. Card backgrounds: _BGS dig 185.5, town 148.1, people 217.6 (+7.5 s per use).

## AVOID (checked on contact sheets)
LOC title cards (0-17 s of every LOC film; first shot must start at least 14-17 s in, windows already do); 1927 intertitles; black frames; the dark frame at 540 s; the Aden half of 24-20 (after ~140 s); the Taft film 108-130 s (jungle ruins, would pretend to be something else); anything the contact sheets showed as casualties (none found in the planned windows). Workers' faces appear (not patients).

## Chip texts (defaults in episode.py _TAG; refine at build)
- dig: LIBRARY OF CONGRESS, DUHEM FILMS (PRELINGER ARCHIVES), PANAMA CANAL FILMS 1912-1927 / ILLUSTRATIVE, NOT THE 1905 EPIDEMIC, NOT THESE WORKERS, CANAL DIGGING, LATER YEARS
- people: LOC FILMS, PANAMA 1906 AND 1910, A 1927 CANAL FILM / ILLUSTRATIVE, NOT THE EVENTS DESCRIBED, NOT THE COMMISSION
- town: LOC AND NATIONAL ARCHIVES FILMS, CANAL ZONE 1919-1921 / ILLUSTRATIVE, NOT 1904, NOT HAVANA
- san: FROM A 1927 FILM 'THE STORY OF THE PANAMA CANAL' (LOC) / ILLUSTRATIVE, MOSQUITO-CONTROL WORK AS SHOWN IN 1927, NOT A DATED 1905 CREW
- line 6 (explicit tag): the LOC titles the man 'Dr. William Gorgas'; the other shots illustrative, not Fort Brown or Havana.
- The TR-speaking film: LOC metadata says November 1906, the film's own title card says 1916 (mismatch). Chip says 1906 'per LOC metadata'; if that shot is used before the card, trim past it.
- The man on the steam shovel (1927 film ~595 s) is NOT identified in any source we opened: do not name him in a chip or thumbnail without checking the LOC item page.

## Build notes
LOC files are 1440x1080 (the 1927 film ~1 GB): read by HTTP seeking (ffmpeg -ss on the archive.org URL works from this host), pre-cut each window to clean 30p, square pixels, anullsrc audio; Panamaby1914 and Throught1912 mp4s are 640x480 (upscale, expect softness). Scale all to the house frame as in 027. Gorgas film: first shot at least 14-17 s in. No window crosses an intertitle. Thumbnail candidate frames: /home/claude/w28/fr (gorgas_16.0.png luma 78, s27_522.png 176, s27_595.png 75, trarr_68.png 90); thumb_check.py not yet run.
Optionally available, not planned: UseOfAircraftForInsectControlPt1-MosquitoControl (PD).
