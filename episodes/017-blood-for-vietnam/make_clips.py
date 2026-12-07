#!/usr/bin/env python3
"""Builds the 017 archival composite clips (1920x1080, 30p, silent+anullsrc) from public-domain U.S. DoD films on archive.org (CC0).
Sources in /home/claude/dl: port=gov.dod.dimoc.30229 (Logistics in Vietnam, U.S. Army), staff1=gov.dod.dimoc.26959 (Staff Film Report 66-10B, 1966),
staff2=gov.dod.dimoc.26967 (Staff Film Report 66-18A, 1966), med=gov.dod.dimoc.29810 (Medical Supply System, US Army, Part II, 1967),
air1=gov.dod.dimoc.50241 (USAF Airlift: An Instrument for Peace, 1978), air2=gov.dod.dimoc.38355 (Airlift... Working for Humanity, 1979),
heli=gov.dod.dimoc.29185 (Helicopter Orientation, 1958). None shows the events narrated; every shot is labelled ILLUSTRATIVE on screen."""
import subprocess, sys, os
DL="/home/claude/dl"; OUT="/home/claude/clips"; os.makedirs(OUT,exist_ok=True)
SRC={k:k+".mp4" for k in ("port","staff1","staff2","med","air1","air2","heli")}
def w(src,ts,d=8): return [(src,t,d) for t in ts]
PLAN={
 "k17_open": w("port",[360,390,420,450,480]),
 "k17_ship": w("port",[990,1020,1080,600,510])+w("staff1",[660,720])+w("staff2",[1350]),
 "k17_map":  w("port",[270,300,330]),
 "k17_huey": w("port",[870,900,1050,1170,1380,1440,1530])+w("heli",[30,270,360,390,450,1020])+w("staff2",[570]),
 "k17_c141": w("port",[1200,1230,1260,1290])+w("air1",[420,210,120])+w("air2",[210,150]),
 "k17_c130": w("port",[1320],9)+w("air2",[600,630,660,810,840,690],9)+w("air1",[750,840,810],9),
 "k17_air":  w("air1",[30,630,720])+w("air2",[30,60,120,330,420]),
 "k17_hosp": w("med",[60,90,120,150,180,330,360,450,720,750,780,810,1080,1110]),
 "k17_staff":w("staff1",[570,600,750,810,840,870,1020,1080,1110,1200,1260,1290,240])+w("staff2",[870,930,990,1380,1410,1590]),
 "k17_port": w("port",[540,630,1410,750,780,810,960,1110,1230,1470,1350,1140,570])+w("staff2",[840,900,1020]),
 "k17_bg":   w("port",[540,600,630,1410,750,780,810,1080,1110,1230,1260,1470,1350]),
}
def seg(name,i,src,ss,d):
    f=f"/tmp/k17seg_{name}_{i}.mp4"
    vf="crop=iw:iw*9/16,scale=1920:1080:flags=lanczos,fps=30,format=yuv420p,setsar=1"
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(ss),"-i",f"{DL}/{SRC[src]}","-t",str(d),"-vf",vf,"-an","-c:v","libx264","-preset","veryfast","-crf","18",f],check=True)
    return f
names=sys.argv[1:] or list(PLAN)
for n in names:
    segs=[seg(n,i,*x) for i,x in enumerate(PLAN[n])]
    lst=f"/tmp/k17_{n}.txt"; open(lst,"w").write("".join(f"file '{s}'\n" for s in segs))
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",lst,"-f","lavfi","-i","anullsrc=r=48000:cl=stereo","-shortest","-c:v","libx264","-preset","veryfast","-crf","18","-c:a","aac","-b:a","64k",f"{OUT}/{n}.mp4"],check=True)
    print("made",n,flush=True)
