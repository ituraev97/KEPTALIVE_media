#!/usr/bin/env python3
"""Renders 20 s push-in clips ph_<key>.mp4 (1920x1080, 30 fps) from the 015 stills (WORK/img) into /home/claude/clips and registers them in clips.json (card=0, cuts=[])."""
import json, subprocess, sys, os
IMG = "/home/claude/work/s015/img"; CL = "/home/claude/clips"
keys = sys.argv[1:]
meta = json.load(open(f"{CL}/clips.json"))
for k in keys:
    out = f"{CL}/ph_{k}.mp4"
    if not os.path.exists(out):
        vf = "scale=7680:4320:force_original_aspect_ratio=increase,crop=7680:4320,zoompan=z='min(zoom+0.0003,1.18)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=600:s=1920x1080:fps=30,eq=saturation=0.7,format=yuv420p"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-loop", "1", "-i", f"{IMG}/{k}.jpg", "-vf", vf, "-frames:v", "600", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-t", "20", out], check=True)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", out, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-c:v", "copy", "-c:a", "aac", "-shortest", out + ".a.mp4"], check=True); os.replace(out + ".a.mp4", out)
    meta[f"ph_{k}"] = {"cuts": []}
json.dump(meta, open(f"{CL}/clips.json", "w"), indent=1)
