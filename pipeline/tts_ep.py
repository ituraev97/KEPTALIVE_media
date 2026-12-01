#!/usr/bin/env python3
"""Long-video narration = Chatterbox Turbo via the TTS relay, channel voice `keptalive` (owner 2026-11-29: Kokoro retired).
  python3 pipeline/tts_ep.py request <RUN> <episode_dir> [--hint "Names"]   # order the voice as soon as LINES are final
  python3 pipeline/tts_ep.py fetch   <RUN> <episode_dir> [--timeout 7200]   # wait + unzip -> <ep>/vo/raw_NN.wav
  python3 pipeline/tts_ep.py check   <episode_dir>                          # all raw_NN.wav present? prints speech seconds
A long (~120 lines) takes ~1–2 h on the relay: request it early, it may be fetched by the NEXT run (two-run long).
Never edit LINES after `request` (lines and wavs would no longer match). Drive creds: /tmp/drive_creds.json.
build_ep.py turns vo/raw_NN.wav into vo/l_NN.wav (EQ/compressor/loudnorm) — unchanged."""
import sys, os, json, subprocess, importlib.util, argparse
P = os.path.dirname(os.path.abspath(__file__)); TC = os.path.join(P, "..", "tools", "cinema", "tts_client.py")
CREDS = os.environ.get("DRIVE_CREDS", "/tmp/drive_creds.json")
TONE = {"calm": "calm", "slow": "calm", "punch": "normal", "tense": "normal", "drive": "normal", "question": "normal"}

def lines(ep):
    spec = importlib.util.spec_from_file_location("episode", os.path.join(ep, "episode.py"))
    E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E); return E

ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["request", "fetch", "check"]); ap.add_argument("a"); ap.add_argument("b", nargs="?")
ap.add_argument("--hint", default=""); ap.add_argument("--timeout", default="7200"); a = ap.parse_args()
if a.cmd == "check":
    ep = os.path.abspath(a.a); E = lines(ep); import soundfile as sf; tot = 0; miss = []
    for i in range(1, len(E.LINES) + 1):
        f = f"{ep}/vo/raw_{i:02d}.wav"
        if os.path.exists(f): info = sf.info(f); tot += info.frames / info.samplerate
        else: miss.append(i)
    print("speech seconds:", round(tot, 1), "| missing lines:", miss or "none"); sys.exit(1 if miss else 0)
run, ep = a.a, os.path.abspath(a.b); E = lines(ep)
if a.cmd == "request":
    L = E.LINES
    spec = {"vo": {"lines": [t for t, _, _ in L], "names": [f"raw_{i:02d}.wav" for i in range(1, len(L) + 1)],
                   "tones": [TONE.get(o.get("kind", "calm"), "normal") for _, _, o in L], "tempo": 1.0, "speed": 1.0}}
    sp = os.path.join(ep, "tts_spec.json"); json.dump(spec, open(sp, "w"), indent=1)
    hint = a.hint or getattr(E, "META", {}).get("hint", "")
    sys.exit(subprocess.call([sys.executable, TC, "request-spec", run, sp, "--creds", CREDS, "--voice", "keptalive"] + (["--hint", hint] if hint else [])))
r = subprocess.call([sys.executable, TC, "wait", run, ep, "--creds", CREDS, "--timeout", a.timeout])
if r: sys.exit(r)
sys.exit(subprocess.call([sys.executable, __file__, "check", ep]))
