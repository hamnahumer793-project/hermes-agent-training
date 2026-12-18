
# Usage: .\assemble_pro.ps1 -Lang FR (or EN)
# Clips: .\clips\FR\S1.mp4 ... S4.mp4
# Output: .\final\CP1_FR_002_Final.mp4

param([ValidateSet("FR","EN")][string]$Lang = "FR")

New-Item -ItemType Directory -Force -Path ".\final" | Out-Null

$c = ".\clips\$Lang"

foreach ($n in 1..4) {
    if (-not (Test-Path "$c\S$n.mp4")) {
        throw "Missing clip: $c\S$n.mp4"
    }
}

# 1. Standardize video and audio inputs
$prep = ""

foreach ($i in 0..3) {
    $prep += "[${i}:v]scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,fps=24,setsar=1,format=yuv420p[v$i];"
    $prep += "[${i}:a]aresample=48000,aformat=channel_layouts=stereo[a$i];"
}

# 2. Video transitions and final pixel format
$video = "[v0][v1]xfade=transition=fade:duration=0.5:offset=7.5[x1];[x1][v2]xfade=transition=fade:duration=0.5:offset=15[x2];[x2][v3]xfade=transition=fade:duration=0.5:offset=22.5[xv];[xv]fade=t=in:st=0:d=0.5,fade=t=out:st=30:d=0.5,format=yuv420p[v];"

# 3. Audio crossfades and loudness normalization
$audio = "[a0][a1]acrossfade=d=0.5[b1];[b1][a2]acrossfade=d=0.5[b2];[b2][a3]acrossfade=d=0.5[b3];[b3]loudnorm=I=-16:TP=-1.5:LRA=11,afade=t=in:st=0:d=0.3,afade=t=out:st=30.2:d=0.3[a]"

# 4. Output filename
$out = ".\final\CP1_${Lang}_002_Final.mp4"

# 5. Assemble using widely compatible H.264 and AAC settings
ffmpeg -y -i "$c\S1.mp4" -i "$c\S2.mp4" -i "$c\S3.mp4" -i "$c\S4.mp4" -filter_complex ($prep + $video + $audio) -map "[v]" -map "[a]" -c:v libx264 -profile:v high -level:v 3.1 -pix_fmt yuv420p -crf 18 -preset medium -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart "$out"

if ($LASTEXITCODE -ne 0) {
    throw "FFmpeg failed"
}

# 6. Verify output
if (-not (Test-Path $out)) {
    throw "Output file was not created: $out"
}

Write-Host "`nAssembly completed. Checking output..." -ForegroundColor Green

ffprobe -v error -show_entries format=duration -show_entries stream=codec_name,profile,width,height,pix_fmt,r_frame_rate,sample_rate,channels -of default=noprint_wrappers=1 "$out"
