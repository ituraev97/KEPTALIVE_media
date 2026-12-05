import json, subprocess, os, sys
from PIL import Image, ImageDraw, ImageFilter
CL="/home/claude/clips"; IMG="/home/claude/work/img"
# key: (leaf-page file, y0, y1) highlighted rows in original pixels (2598x4361)
SHOTS={
 "n_died":(92,1704,1900),"n_dust":(93,1231,1400),"n_lights":(93,3135,3700),"n_reduced":(94,758,1100),
 "b_age":(107,1123,1700),"b_seven":(107,3201,3700),"b_six":(108,2681,2850),"b_thirty":(108,3880,4100),"b_29":(109,1300,1600)}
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
