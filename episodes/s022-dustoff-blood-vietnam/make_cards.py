import subprocess
from PIL import Image, ImageDraw, ImageFont
Image.MAX_IMAGE_PIXELS=None
F="/root/.fonts/"
def font(n,s): return ImageFont.truetype(F+n,s)
GAUZE,STEEL,PANEL,SCRUB,MON="#EEF2EF","#8A9AA0","#13242A","#2BB3A3","#6CF29A"
import numpy as np
def snap(g,y,x0,x1,r=28):
    ys=range(max(0,y-r),min(g.shape[0],y+r)); return min(ys,key=lambda k:(g[k,x0:x1]<140).sum())
def fr(page,box):
    im=Image.open(f'hi-{page:03d}.png').convert('RGB'); w,h=im.size; g=np.array(im.convert('L'))
    x0,x1=int(box[0]*w),int(box[2]*w); y0=snap(g,int(box[1]*h),x0,x1); y1=snap(g,int(box[3]*h),x0,x1)
    return im.crop((x0,y0,x1,y1))
def card(name,crops,kicker,hl=None):
    W,H=1920,1080; cv=Image.new('RGB',(W,H),'#0A1214'); d=ImageDraw.Draw(cv)
    tot=sum(int(c.height*940/c.width)+14 for c in crops)+90; y=max(40,(H-tot)//2)
    for c in crops:
        sc=940/c.width; c=c.resize((940,int(c.height*sc)),Image.LANCZOS)
        cv.paste(c,((W-940)//2,y)); y+=c.height+14
    d.text((W//2,y+24),kicker,font=font("MartianMono-Medium.ttf",24),fill=STEEL,anchor="mm")
    d.text((W//2,y+62),"PUBLIC-DOMAIN ARMY HISTORY",font=font("MartianMono-Medium.ttf",20),fill=SCRUB,anchor="mm")
    cv.save(f"card_{name}.png")
    subprocess.run(["ffmpeg","-v","error","-y","-loop","1","-i",f"card_{name}.png","-f","lavfi","-i","anullsrc=r=48000:cl=stereo",
     "-filter_complex","[0:v]scale=7680:-2,zoompan=z='1+0.0003*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=600:s=1920x1080:fps=30,format=yuv420p[v]",
     "-map","[v]","-map","1:a","-t","20","-c:v","libx264","-preset","veryfast","-crf","16","-c:a","aac",f"/home/claude/clips/{name}.mp4"],check=True)
card("pg_neel70",[fr(88,(.07,.462,.95,.604))],"NEEL, U.S. ARMY · VIETNAM · P.70")
card("pg_neel73",[fr(91,(.07,.108,.95,.229))],"NEEL, U.S. ARMY · VIETNAM · P.73")
card("pg_neel114",[fr(132,(.12,.755,.95,.93))],"NEEL, U.S. ARMY · VIETNAM · P.114")
a=fr(142,(.46,.327,.94,.4385)); b=fr(142,(.08,.4385,.94,.4565))
card("pg_neel124",[a,b],"NEEL, U.S. ARMY · VIETNAM · P.124")
