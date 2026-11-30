param(
    [ValidateSet('Stills', 'Proxy', 'Final')]
    [string]$Mode = 'Stills',
    [ValidateRange(0, 1439)]
    [int]$FrameStart = 0,
    [ValidateRange(0, 1439)]
    [int]$FrameEnd = 1439,
    [ValidatePattern('^[a-zA-Z0-9_-]+$')]
    [string]$Revision = 'clean-cuts',
    [string]$Blender = 'C:/Program Files/Blender Foundation/Blender 5.3/blender.exe',
    [string]$Device = ''
)

$ErrorActionPreference = 'Stop'
$Project = Split-Path $PSScriptRoot
$Kit = Split-Path (Split-Path $Project)
$Raw = Join-Path $Project 'Raw'
$Data = Join-Path $Raw "cinematic-data-$Revision"
$Cards = Join-Path $Data 'cards'
$FrameFolder = Join-Path $Raw ("cinematic-{0}-{1}" -f $Mode.ToLowerInvariant(), $Revision)
$Source = Join-Path $Raw "cinematic-scene-$Revision.py"
$Builder = Join-Path $Kit 'blender/build.py'
$Exporter = Join-Path $Kit 'blender/cinematic/export_cards.mjs'
$Cast = Join-Path $PSScriptRoot 'cast.mjs'
$Narration = Join-Path $Raw 'elevenlabs-narration.mp3'
$Hash = (Get-FileHash $Cast, $Exporter, (Join-Path $Kit 'characters/rick.js')).Hash -join ':'
$HashFile = Join-Path $Data 'card-source.txt'

if ($FrameEnd -lt $FrameStart) { throw 'FrameEnd must be greater than or equal to FrameStart.' }
if (-not (Test-Path -LiteralPath $Narration -PathType Leaf)) { throw 'Use the user-supplied ElevenLabs take at Raw/elevenlabs-narration.mp3.' }
if (-not (Test-Path -LiteralPath $Blender -PathType Leaf)) { throw "Blender executable not found at $Blender" }
if (-not ((Test-Path -LiteralPath $HashFile) -and (Get-Content $HashFile -Raw).Trim() -eq $Hash -and (Test-Path (Join-Path $Cards 'hands.json')))) {
    node $Exporter $Cast $Cards
    if ($LASTEXITCODE -ne 0) { throw "Pose export failed with exit code $LASTEXITCODE." }
    Set-Content -LiteralPath $HashFile -Value $Hash -Encoding ascii
}

$StageParts = @(
    'a_lib.py',
    'b_props.py',
    (Join-Path $Kit 'blender/cinematic/surfaces.py'),
    (Join-Path $Kit 'blender/cinematic/stage.py'),
    (Join-Path $PSScriptRoot 'world.py'),
    (Join-Path $PSScriptRoot 'timeline.py'),
    (Join-Path $PSScriptRoot 'run.py')
)
python $Builder $Source --parts @StageParts
if ($LASTEXITCODE -ne 0) { throw "Scene assembly failed with exit code $LASTEXITCODE." }

$Arguments = @('--demo', '--cinematic', '--batch-static', '--data', $Data, '--out', $FrameFolder)
switch ($Mode) {
    'Stills' { $Arguments += @('--still-midpoints', '--scale', '.48', '--samples', '10') }
    'Proxy' { $Arguments += @('--frames', "$FrameStart-$FrameEnd", '--scale', '.30', '--samples', '5', '--resume') }
    'Final' { $Arguments += @('--frames', "$FrameStart-$FrameEnd", '--scale', '1', '--samples', '12', '--resume') }
}
$Graphics = @()
if ($Device) { $Graphics = @('--gpu-backend', 'vulkan', '--gpu-device', $Device, '--gpu-device-no-fallback') }
& $Blender -b @Graphics -t 8 --python-exit-code 13 -P $Source -- @Arguments
if ($LASTEXITCODE -ne 0) { throw "Blender render failed with exit code $LASTEXITCODE." }
if ($Mode -eq 'Stills' -or $FrameStart -ne 0 -or $FrameEnd -ne 1439) { return }
if ($Mode -eq 'Proxy') {
    ffmpeg -hide_banner -loglevel error -y -framerate 30 -i (Join-Path $FrameFolder 'f%04d.jpg') -frames:v 1440 -an -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p (Join-Path $Raw "cinematic-proxy-$Revision.mp4")
    if ($LASTEXITCODE -ne 0) { throw "Proxy encoding failed with exit code $LASTEXITCODE." }
} else {
    python (Join-Path $PSScriptRoot 'retime_elevenlabs.py') export --frames-dir $FrameFolder
    if ($LASTEXITCODE -ne 0) { throw "Final encoding failed with exit code $LASTEXITCODE." }
}
