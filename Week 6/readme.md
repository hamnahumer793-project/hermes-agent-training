# Week 6

This was my last training week. I fixed my English and French Letter A videos, checked them and wrote down how I made them.

## My videos
- English:https://drive.google.com/file/d/1RN1oIgYBAlOXwLPBBTL8akfGyG78jOKA/view?usp=drive_link
 (30.5 seconds)
- French:https://drive.google.com/file/d/1Qf-rQLLjnUqWFk3pVXjuOvd8yO7nKoqV/view?usp=drive_link
 (32 seconds). I still need a fluent French speaker to check it.
- French garden:https://drive.google.com/file/d/1qdH1667SyxuDGVXgBPQC9kVyB43cABXy/view?usp=drive_link
-  This is just an idea I tried for another lesson. It isn't approved yet.

## What I fixed
In English clip 3, things were overlapping before.

In French clip 4, I had to remove the flags and keep the airplane away from the letter A.

## How I put the clips together
For English, I ran this from my Week 5 folder:
```
powershell -ExecutionPolicy Bypass -File .\assemble_pro.ps1 -Lang EN
```
For French, I ran this from clips\FR:
```
ffmpeg -f concat -safe 0 -i list.txt -c:v libx264 -pix_fmt yuv420p -c:a aac Amina_Classroom_FR_final.mp4
```
Then I checked each video:
```
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height -of default=noprint_wrappers=1 "[video].mp4"
```
Both are 1280×720.
