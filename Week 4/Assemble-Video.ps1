# Assemble-Video.ps1
# Joins CLIP_001..CLIP_004 into one MP4 with crossfades and matched audio levels.
# Usage (PowerShell, inside the folder with your clips):
#   powershell -ExecutionPolicy Bypass -File .\Assemble-Video.ps1

$ErrorActionPreference = "Stop"

# ---------- Settings ----------
$Clips  = @("CLIP_001.mp4", "CLIP_002.mp4", "CLIP_003.mp4", "CLIP_004.mp4")
$Output = "CP1_FR_001_Final.mp4"
$Fade   = 0.4          # crossfade seconds (0.3 to 0.5 works well)
$Width  = 1280
$Height = 720
$Fps    = 24
$Temp   = "_norm"
# ------------------------------

# Check tools
foreach ($tool in @("ffmpeg", "ffprobe")) {
    if (-not (Get-Command $tool -ErrorAction SilentlyContinue)) {
        throw "$tool not found. Install with: winget install Gyan.FFmpeg  (then reopen PowerShell)"
    }
}
foreach ($c in $Clips) {
    if (-not (Test-Path $c)) { throw "Missing file: $c" }
}

New-Item -ItemType Directory -Force -Path $Temp | Out-Null

# Step 1: normalize every clip (same size, fps, audio format, loudness)
$Norm = @()
foreach ($c in $Clips) {
    $out = Join-Path $Temp $c
    Write-Host "Normalizing $c ..."
    ffmpeg -y -loglevel error -i $c `
        -vf "scale=${Width}:${Height}:force_original_aspect_ratio=decrease,pad=${Width}:${Height}:(ow-iw)/2:(oh-ih)/2,fps=${Fps},format=yuv420p,setsar=1" `
        -af "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo" `
        -c:v libx264 -preset medium -crf 18 -c:a aac -b:a 192k -ar 48000 $out
    if ($LASTEXITCODE -ne 0) { throw "Normalizing failed for $c" }
    $Norm += $out
}

# Step 2: measure real durations and compute crossfade offsets
$Dur = @()
foreach ($n in $Norm) {
    $d = & ffprobe -v error -show_entries format=duration -of csv=p=0 $n
    $Dur += [double]::Parse($d.Trim(), [Globalization.CultureInfo]::InvariantCulture)
}

$inv = [Globalization.CultureInfo]::InvariantCulture
$vf = ""; $af = ""
$offset = 0.0
$prevV = "[0:v]"; $prevA = "[0:a]"
for ($i = 1; $i -lt $Norm.Count; $i++) {
    $offset += $Dur[$i-1] - $Fade
    $o = $offset.ToString("0.###", $inv)
    $f = $Fade.ToString("0.###", $inv)
    $vf += "$prevV[$i`:v]xfade=transition=fade:duration=${f}:offset=${o}[v$i];"
    $af += "$prevA[$i`:a]acrossfade=d=${f}[a$i];"
    $prevV = "[v$i]"; $prevA = "[a$i]"
}
$last = $Norm.Count - 1
# Final gentle loudness pass on the full mix
$filter = $vf + $af + "[a$last]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[aout]"

# Step 3: final export
$inputs = @()
foreach ($n in $Norm) { $inputs += @("-i", $n) }

Write-Host "Exporting $Output ..."
ffmpeg -y -loglevel error -stats @inputs `
    -filter_complex $filter `
    -map "[v$last]" -map "[aout]" `
    -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p `
    -c:a aac -b:a 192k -ar 48000 `
    -movflags +faststart $Output
if ($LASTEXITCODE -ne 0) { throw "Final export failed" }

$total = & ffprobe -v error -show_entries format=duration -of csv=p=0 $Output
Write-Host ("Done: {0}  (duration {1:N1} s)" -f $Output, [double]::Parse($total.Trim(), $inv))
Remove-Item -Recurse -Force $Temp
