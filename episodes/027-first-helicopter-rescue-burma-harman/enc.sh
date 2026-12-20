cd /home/claude/keptalive_media/episodes/027-first-helicopter-rescue-burma-harman
D=$(python3 -c "import json;print(json.load(open('timing.json'))['total'])"); FO=$(python3 -c "print($D-0.8)")
ffmpeg -nostdin -v error -y -i video_raw.mp4 -i mix.wav -vf "fade=t=out:st=$FO:d=0.8,ass=subs.ass" -c:v libx264 -preset veryfast -crf 23 -maxrate 3800k -bufsize 8000k -pix_fmt yuv420p -af "volume=-2dB,alimiter=limit=0.7:level=disabled" -c:a aac -b:a 160k -ar 48000 -t "$D" -movflags +faststart long.final.mp4
ls -la long.final.mp4
