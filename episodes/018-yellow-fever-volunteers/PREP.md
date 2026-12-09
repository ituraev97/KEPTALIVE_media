# 018 Yellow fever volunteers — status after run 2026-12-08 (Tashkent)
- episode.py: fact-check fixes applied (factcheck.md items 1-9 + most of 10-19; titles.md B replaced). 53 lines, ~1,750 words (~10-11 min). _TAG + META added (labels per labels.md).
- VOICE: full new order `ka018b` (tts_spec.json = fixed text) was still PENDING on the relay after 7000 s (server queue). An older order `ka018` (pre-fix text, 53 lines) is READY but NOT usable as is (15+ lines changed). NEXT RUN: `python3 pipeline/tts_ep.py fetch ka018b episodes/018-yellow-fever-volunteers`; if still missing, do NOT edit LINES; re-order only if the relay lost it.
- FOOTAGE: `python3 episodes/018-yellow-fever-volunteers/make_clips.py` rebuilds all 11 k18_* composites into /home/claude/clips (downloads from archive.org into /home/claude/dl018, ~1 h; lab_windows.py, prep_stills_018.py are helpers; copy repo clips.json to /home/claude/clips/ first and add k18_* entries as the agent did: `cuts` only). Windows/labels in footage_plan.md + labels.md. Lab id = NIH 1966 film (weak stand-in), no Centron film.
- GRAPHICS: gfx/ rendered (15 graphics) but not committed; re-run make_gspec.py + graphics.mjs (~5 min).
- Open [VERIFY] items from factcheck.md: primary pages could not be opened (web_client returned nothing); re-run `tools/cinema/web_client.py` for the DTIC ADA399177 / NLM Note / PBS / Lind pages if available and re-read items 8, 9, 10, 18.
- Then: build_ep, motion_check, finish, qa/finalize, thumbs (Kelly 1906 plates + chips), upload via upload_client.py (meta.json), upload.json.

## Update 2026-12-09 (Tashkent)
- ka018b on the relay was a 0-byte done_ marker (lost, 16+ h). Re-ordered the identical fixed text as `ka018c` (53 lines, 1,751 words). NEXT RUN: `python3 pipeline/tts_ep.py fetch ka018c episodes/018-yellow-fever-volunteers` (was still pending at 05:30 UTC). Then follow the steps above (make_clips ~1 h in background, gfx, build_ep, finish, finalize, thumbs, upload).
