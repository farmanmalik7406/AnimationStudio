# Generate crisp 1080x1920 RGBA PNG overlays for ep02 (Hindi Devanagari subtitles, Mom SMS card, title card).
# Uses Windows WPF FormattedText (DirectWrite) for flawless Devanagari conjunct shaping.
param(
    [string]$Root = (Split-Path -Parent $PSScriptRoot)
)
$ErrorActionPreference = "Stop"

Add-Type -AssemblyName PresentationCore
Add-Type -AssemblyName PresentationFramework
Add-Type -AssemblyName WindowsBase

$outDir = Join-Path $Root "cache\ep02_subs"
New-Item -ItemType Directory -Force -Path $outDir | Out-Null

$manifestPath = Join-Path $Root "episodes\ep02\voice\dialogue_manifest.json"
$manifest = Get-Content -Raw -Encoding UTF8 $manifestPath | ConvertFrom-Json

$W = 1080.0
$H = 1920.0
$dpi = 96.0
$culture = [System.Globalization.CultureInfo]::GetCultureInfo("hi-IN")
$family = New-Object System.Windows.Media.FontFamily("Nirmala UI")
$tfBold = New-Object System.Windows.Media.Typeface($family, [System.Windows.FontStyles]::Normal, [System.Windows.FontWeights]::Bold, [System.Windows.FontStretches]::Normal)
$tfReg = New-Object System.Windows.Media.Typeface($family, [System.Windows.FontStyles]::Normal, [System.Windows.FontWeights]::Normal, [System.Windows.FontStretches]::Normal)

function New-Brush([string]$hex) {
    $c = [System.Windows.Media.ColorConverter]::ConvertFromString($hex)
    return New-Object System.Windows.Media.SolidColorBrush($c)
}

function Save-Canvas([System.Windows.Media.DrawingVisual]$dv, [string]$filePath) {
    $rtb = New-Object System.Windows.Media.Imaging.RenderTargetBitmap(1080, 1920, $dpi, $dpi, [System.Windows.Media.PixelFormats]::Pbgra32)
    $rtb.Render($dv)
    $enc = New-Object System.Windows.Media.Imaging.PngBitmapEncoder
    $enc.Frames.Add([System.Windows.Media.Imaging.BitmapFrame]::Create($rtb))
    $fs = [System.IO.File]::Create($filePath)
    try { $enc.Save($fs) } finally { $fs.Dispose() }
}

$speakerColors = @{
    "NARRATOR"     = "#F5D06A"
    "PAPPU"        = "#55D6FF"
    "UNCLE"        = "#FFB366"
    "DOOSRA_PAPPU" = "#B8FFE8"
    "DOOSRA_UNCLE" = "#FF8B8B"
    "MOM"          = "#FF9BD2"
}
$speakerLabels = @{
    "NARRATOR"     = ""
    "PAPPU"        = "पप्पू"
    "UNCLE"        = "अंकल"
    "DOOSRA_PAPPU" = "दूसरा पप्पू"
    "DOOSRA_UNCLE" = "???"
    "MOM"          = "माँ (SMS)"
}

# 1. Subtitle PNG for every line in dialogue_manifest.json
foreach ($line in $manifest.lines) {
    $dv = New-Object System.Windows.Media.DrawingVisual
    $dc = $dv.RenderOpen()
    $sp = [string]$line.speaker
    $accent = if ($speakerColors.ContainsKey($sp)) { $speakerColors[$sp] } else { "#FFFFFF" }
    $label = if ($speakerLabels.ContainsKey($sp)) { $speakerLabels[$sp] } else { $sp }

    $ft = New-Object System.Windows.Media.FormattedText(
        [string]$line.text, $culture, [System.Windows.FlowDirection]::LeftToRight,
        $tfBold, 44.0, (New-Brush "#FFFFFF"), 1.0
    )
    $ft.MaxTextWidth = 880.0
    $ft.TextAlignment = [System.Windows.TextAlignment]::Center
    $ft.LineHeight = 60.0

    $hasLabel = $label -ne ""
    $labelH = if ($hasLabel) { 42.0 } else { 0.0 }
    $padX = 42.0
    $padY = 26.0
    $boxW = [Math]::Min(960.0, [Math]::Max(360.0, $ft.WidthIncludingTrailingWhitespace + $padX * 2))
    $boxH = $ft.Height + $labelH + $padY * 2
    $boxX = ($W - $boxW) / 2.0
    $boxY = 1660.0 - $boxH

    $rect = New-Object System.Windows.Rect($boxX, $boxY, $boxW, $boxH)
    $dc.DrawRoundedRectangle((New-Brush "#C80B1020"), (New-Object System.Windows.Media.Pen((New-Brush $accent), 3.0)), $rect, 26.0, 26.0)

    if ($hasLabel) {
        $lft = New-Object System.Windows.Media.FormattedText(
            $label, $culture, [System.Windows.FlowDirection]::LeftToRight,
            $tfBold, 28.0, (New-Brush $accent), 1.0
        )
        $lft.TextAlignment = [System.Windows.TextAlignment]::Center
        $dc.DrawText($lft, (New-Object System.Windows.Point(($W / 2.0), ($boxY + 14.0))))
    }

    $dc.DrawText($ft, (New-Object System.Windows.Point((($W - 880.0) / 2.0), ($boxY + $padY + $labelH))))
    $dc.Close()

    $outPath = Join-Path $outDir ("sub_{0}.png" -f $line.id)
    Save-Canvas $dv $outPath
}

# 2. Glowing Mom SMS Notification Card (for Shot 3: line_009)
$dv = New-Object System.Windows.Media.DrawingVisual
$dc = $dv.RenderOpen()
$cardRect = New-Object System.Windows.Rect(90.0, 170.0, 900.0, 320.0)
$dc.DrawRoundedRectangle((New-Brush "#E611241E"), (New-Object System.Windows.Media.Pen((New-Brush "#4CE6C2"), 5.0)), $cardRect, 34.0, 34.0)

$hdr = New-Object System.Windows.Media.FormattedText(
    "माँ  •  अभी आया मैसेज", $culture, [System.Windows.FlowDirection]::LeftToRight,
    $tfBold, 34.0, (New-Brush "#4CE6C2"), 1.0
)
$dc.DrawText($hdr, (New-Object System.Windows.Point(140.0, 206.0)))

$body = New-Object System.Windows.Media.FormattedText(
    "बेटा, अभी तूने फ़ोन करके दरवाज़े की चाबी के बारे में क्यों पूछा? तेरी आवाज़ इतनी गीली क्यों थी?",
    $culture, [System.Windows.FlowDirection]::LeftToRight,
    $tfBold, 42.0, (New-Brush "#F6FFFC"), 1.0
)
$body.MaxTextWidth = 800.0
$body.LineHeight = 58.0
$dc.DrawText($body, (New-Object System.Windows.Point(140.0, 270.0)))
$dc.Close()
Save-Canvas $dv (Join-Path $outDir "card_mom_sms.png")

# 3. Title Card Overlay ("दूसरा पप्पू")
$dv = New-Object System.Windows.Media.DrawingVisual
$dc = $dv.RenderOpen()
$tRect = New-Object System.Windows.Rect(140.0, 200.0, 800.0, 210.0)
$dc.DrawRoundedRectangle((New-Brush "#C8080B18"), (New-Object System.Windows.Media.Pen((New-Brush "#F5D06A"), 4.0)), $tRect, 30.0, 30.0)
$ttl = New-Object System.Windows.Media.FormattedText(
    "दूसरा पप्पू", $culture, [System.Windows.FlowDirection]::LeftToRight,
    $tfBold, 84.0, (New-Brush "#F5D06A"), 1.0
)
$ttl.TextAlignment = [System.Windows.TextAlignment]::Center
$dc.DrawText($ttl, (New-Object System.Windows.Point(540.0, 226.0)))
$sub = New-Object System.Windows.Media.FormattedText(
    "रात 3:00 बजे की कहानी", $culture, [System.Windows.FlowDirection]::LeftToRight,
    $tfReg, 34.0, (New-Brush "#B8C7E8"), 1.0
)
$sub.TextAlignment = [System.Windows.TextAlignment]::Center
$dc.DrawText($sub, (New-Object System.Windows.Point(540.0, 342.0)))
$dc.Close()
Save-Canvas $dv (Join-Path $outDir "card_title.png")

# 4. Ending Blackout Sting Card ("सो गए क्या?")
$dv = New-Object System.Windows.Media.DrawingVisual
$dc = $dv.RenderOpen()
$dc.DrawRectangle((New-Brush "#FF04060D"), $null, (New-Object System.Windows.Rect(0, 0, $W, $H)))
$endTxt = New-Object System.Windows.Media.FormattedText(
    "सो गए क्या?", $culture, [System.Windows.FlowDirection]::LeftToRight,
    $tfBold, 92.0, (New-Brush "#FF5858"), 1.0
)
$endTxt.TextAlignment = [System.Windows.TextAlignment]::Center
$dc.DrawText($endTxt, (New-Object System.Windows.Point(540.0, 860.0)))
$dc.Close()
Save-Canvas $dv (Join-Path $outDir "card_ending.png")

Write-Output ("[OK] Generated {0} PNG overlays in {1}" -f (Get-ChildItem $outDir -Filter "*.png").Count, $outDir)
