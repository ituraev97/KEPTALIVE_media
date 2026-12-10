import json, subprocess, os, sys
from PIL import Image, ImageDraw, ImageFilter
CL="/home/claude/clips"; IMG="/home/claude/work/img"
# key: (leaf-page file, y0, y1) highlighted rows in original pixels (2598x4361)
SHOTS={
 "d_33":(128,2027,2262),"d_15":(128,2262,2428),"d_1400":(128,1193,1496),"d_48":(128,1609,1829),"d_third":(128,1777,2012),
 "g_geneva":(96,1975,2278),"g_red":(96,2224,2361),"g_pistols":(96,2308,2528),"g_armor":(96,2475,2628),"g_m60":(96,2892,3116)}
meta=json.load(open(f"{CL}/clips.json"))
for k,(p,y0,y1) in SHOTS.items():
    out=f"{CL}/ph_{k}.mp4"
    page=Image.open(f"{IMG}/p{p}.jpg").convert("RGB")
    hl=Image.new("RGB",page.size,(255,225,60)); mask=Image.new("L",page.size,0); ImageDraw.Draw(mask).rectangle([150,y0-12,page.width-130,y1+12],fill=255)
    from PIL import ImageChops
    page=Image.composite(ImageChops.multiply(page,hl),page,mask)
    yc=(y0+y1)//2; H=2806; top=max(0,min(page.height-H,yc-H//2))
    fg=page.crop((0,top,page.width,top+H)).resize((980,1080),Image.LANCZOS)
    bg=page.resize((1920,int(page.height*1920/page.width))).crop((0,200,1920,1280)).filter(ImageFilter.GaussianBlur(25)).point(lambda v:int(v*0.35))
    bg.paste(fg,(470,0)); bg=bg.resize((3840,2160),Image.LANCZOS); bg.save(f"/tmp/ph_{k}.png")
    vf="zoompan=z='min(zoom+0.0004,1.3)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=600:s=1920x1080:fps=30,format=yuv420p"
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-loop","1","-i",f"/tmp/ph_{k}.png","-vf",vf,"-frames:v","600","-an","-c:v","libx264","-preset","veryfast","-crf","18","-t","20",out],check=True)
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-i",out,"-f","lavfi","-i","anullsrc=r=48000:cl=stereo","-c:v","copy","-c:a","aac","-shortest",out+".a.mp4"],check=True); os.replace(out+".a.mp4",out)
    meta[f"ph_{k}"]={"cuts":[]}
json.dump(meta,open(f"{CL}/clips.json","w"),indent=1)
print("ok")
