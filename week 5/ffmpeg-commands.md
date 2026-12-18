# Joining the clips with FFmpeg in PowerShell

My folder looks like this:
- WEEK 5\assemble_pro.ps1
- WEEK 5\clips\FR\S1.mp4 to S4.mp4
- WEEK 5\clips\EN\S1.mp4 to S4.mp4

I open PowerShell inside the WEEK 5 folder and run one of these:

powershell -ExecutionPolicy Bypass -File .\assemble_pro.ps1 -Lang FR
powershell -ExecutionPolicy Bypass -File .\assemble_pro.ps1 -Lang EN

The finished video is saved in the final folder as CP1_FR_002_Final.mp4 or CP1_EN_002_Final.mp4.

What the script does: it makes all four clips the same size (1280x720), frame rate and sound format, joins them in order with a short 0.5 second dissolve between clips, evens out the volume, and adds a short fade at the start and the end. Four clips of 8 seconds with three dissolves come to 30.5 seconds. At the end it prints the duration and size so I can check them.

The English video took about 21 seconds to make.
