#!/usr/bin/env python3
"""Builds the 016 archival composite clips (1920x1080, 30p, silent+anullsrc) from public-domain films on archive.org.
Sources (all downloaded to /home/claude/dl): heliops=gov.archives.arc.654153 (U.S. Army Special Bulletin No. 6, 1963), cav=gov.archives.arc.31251 (Aviation Story, 1st Cav Div, 1967),
chopper=gov.dod.dimoc.30196 (Chopper Pilot, Army Pictorial Center), shotgun=gov.archives.arc.2569887 (Big Picture: Shotgun Rider), b29=Birthoft1945 (Army Pictorial Service / AAF, 1945),
nov=DVIDS 938063 (2023)."""
import subprocess, sys, os
DL="/home/claude/dl"; OUT="/home/claude/clips"
SRC={"heliops":"heliops.mp4","cav":"cav.mp4","chopper":"chopper.mp4","shotgun":"shotgun.mp4","b29":"b29birth.mp4","aam":"aam.mp4"}
W=8
PLAN={
 "k16_aamA":[("aam",t,7) for t in (66,12,54,60,168,186,324,360)],
 "k16_aamB":[("aam",t,7) for t in (18,24,96,150,396,564,576,684)],
 "k16_aamD":[("aam",t,7) for t in (6,102,198,264,300,426,600,672)],
 "k16_aamE":[("aam",t,7) for t in (30,156,228,282,318,402,618,744)],
 "k16_aamF":[("aam",t,7) for t in (48,114,174,240,348,444,636,762)],
 "k16_aamG":[("aam",t,7) for t in (78,90,108,120,162,180,204,216)],
 "k16_aamH":[("aam",t,7) for t in (222,252,270,288,330,372,390,414)],
 "k16_aamI":[("aam",t,7) for t in (438,456,474,492,504,528,540,552)],
 "k16_aamJ":[("aam",t,7) for t in (582,594,612,630,654,696,702,720)],
 "k16_aamK":[("aam",t,7) for t in (738,756,774,792,798,816,822,834)],
 "k16_aamC":[("aam",t,7) for t in (486,510,522,546,666,732,780,810)],
 "k16_open":[("cav",612,W),("cav",672,W),("cav",600,W),("cav",645,W),("cav",255,W)],
 "k16_ww2":[("b29",300,W),("b29",340,W),("b29",380,W),("b29",420,W),("b29",740,W)],
 "k16_b29":[("b29",860,W),("b29",975,W),("b29",1020,W),("b29",1040,W),("b29",1180,W),("b29",760,W)],
 "k16_heli":[("heliops",855,7),("heliops",660,7),("heliops",900,7),("heliops",1320,7)],
 "k16_crew":[("chopper",75,6),("chopper",285,7),("chopper",330,7),("chopper",363,7),("chopper",165,7),("chopper",345,7)],
 "k16_delta":[("cav",285,W),("cav",315,W),("cav",345,W),("cav",405,W),("cav",435,W),("cav",465,W)],
 "k16_crew2":[("chopper",255,7),("chopper",270,7),("chopper",390,7),("chopper",420,7)],
 "k16_huey":[("cav",225,9),("cav",255,9),("cav",360,9),("cav",450,9),("cav",615,9),("heliops",885,9),("cav",645,9),("heliops",900,9),("cav",675,9),("heliops",1200,9),("cav",570,9),("heliops",1215,9),("heliops",1230,9),("heliops",1320,9),("heliops",1395,9)],
 "k16_cobra":[("shotgun",70,W),("shotgun",90,W),("shotgun",435,W),("shotgun",465,W),("shotgun",480,W),("shotgun",495,W),("heliops",1140,W),("heliops",1275,W),("heliops",1365,W),("cav",405,W)],
 "k16_land":[("heliops",915,8),("heliops",900,8),("shotgun",450,8),("shotgun",465,8)],
 "k16_son":[("chopper",255,8),("chopper",285,8),("chopper",360,8),("chopper",390,8),("chopper",420,8),("chopper",480,8),("chopper",495,8),("chopper",525,8),("chopper",540,8),("chopper",585,8),("chopper",75,8)],
}
def seg(name,i,src,ss,d):
    f=f"/tmp/k16seg_{name}_{i}.mp4"
    # crop 4:3 -> 16:9 (centre), upscale to 1080p, 30p
    vf="crop=iw:iw*9/16,scale=1920:1080:flags=lanczos,fps=30,format=yuv420p,setsar=1"
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(ss),"-i",f"{DL}/{SRC[src]}","-t",str(d),"-vf",vf,"-an","-c:v","libx264","-preset","veryfast","-crf","18",f],check=True)
    return f
names=sys.argv[1:] or list(PLAN)
for n in names:
    segs=[seg(n,i,*w) for i,w in enumerate(PLAN[n])]
    lst=f"/tmp/k16_{n}.txt"; open(lst,"w").write("".join(f"file '{s}'\n" for s in segs))
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",lst,"-f","lavfi","-i","anullsrc=r=48000:cl=stereo","-shortest","-c:v","libx264","-preset","veryfast","-crf","18","-c:a","aac","-b:a","64k",f"{OUT}/{n}.mp4"],check=True)
    print("made",n,flush=True)

# ceremony windows (DVIDS 879402, 1280x720 3000k rendition, fetched by ffmpeg -ss over HTTPS): 124,164,204,1960,2124,2324,2224 (8 s each) -> k16_end
