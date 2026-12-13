# Generates the Android boot splash PNG from scratch (no external assets).
# Run on Windows:
#   powershell -NoProfile -ExecutionPolicy Bypass -File tools/gen_splash.ps1
#
# Output: assets/sprites/splash_android.png (1080x1920).

Add-Type -AssemblyName System.Drawing

$width = 1080
$height = 1920
$outPath = Join-Path $PSScriptRoot "..\assets\sprites\splash_android.png"

$bitmap = New-Object System.Drawing.Bitmap($width, $height)
$graphics = [System.Drawing.Graphics]::FromImage($bitmap)
$graphics.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
$graphics.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit

$rect = New-Object System.Drawing.Rectangle 0, 0, $width, $height
$top = [System.Drawing.Color]::FromArgb(255, 24, 33, 59)
$bottom = [System.Drawing.Color]::FromArgb(255, 8, 11, 20)
$gradient = New-Object System.Drawing.Drawing2D.LinearGradientBrush($rect, $top, $bottom, 90)
$graphics.FillRectangle($gradient, $rect)

function Add-Glow {
    param($cx, $cy, $radius, $r, $g, $b)
    for ($i = 14; $i -ge 1; $i--) {
        $size = $radius * $i / 14.0
        $alpha = [int](4 + (14 - $i) * 0.6)
        $color = [System.Drawing.Color]::FromArgb($alpha, $r, $g, $b)
        $brush = New-Object System.Drawing.SolidBrush($color)
        $graphics.FillEllipse($brush, $cx - $size, $cy - $size, $size * 2, $size * 2)
        $brush.Dispose()
    }
}

Add-Glow 280 1720 520 53 224 208
Add-Glow 880 330 430 255 77 141

$random = New-Object System.Random(7)
for ($i = 0; $i -lt 110; $i++) {
    $x = $random.Next(0, $width)
    $y = $random.Next(0, $height)
    $size = $random.Next(2, 6)
    $alpha = $random.Next(35, 150)
    $star = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb($alpha, 216, 228, 255))
    $graphics.FillEllipse($star, $x, $y, $size, $size)
    $star.Dispose()
}

function New-RoundedRect {
    param($x, $y, $w, $h, $r)
    $path = New-Object System.Drawing.Drawing2D.GraphicsPath
    $d = $r * 2
    $path.AddArc($x, $y, $d, $d, 180, 90)
    $path.AddArc($x + $w - $d, $y, $d, $d, 270, 90)
    $path.AddArc($x + $w - $d, $y + $h - $d, $d, $d, 0, 90)
    $path.AddArc($x, $y + $h - $d, $d, $d, 90, 90)
    $path.CloseFigure()
    return $path
}

function Fill-Rounded {
    param($x, $y, $w, $h, $r, $color)
    $path = New-RoundedRect $x $y $w $h $r
    $brush = New-Object System.Drawing.SolidBrush($color)
    $graphics.FillPath($brush, $path)
    $brush.Dispose()
    $path.Dispose()
}

# Falling blocks.
Fill-Rounded 250 300 190 190 44 ([System.Drawing.Color]::FromArgb(255, 255, 77, 141))
Fill-Rounded 640 430 150 150 34 ([System.Drawing.Color]::FromArgb(255, 255, 194, 75))
Fill-Rounded 470 600 110 110 26 ([System.Drawing.Color]::FromArgb(190, 255, 122, 168))

# Player body.
Fill-Rounded 380 820 320 300 118 ([System.Drawing.Color]::FromArgb(255, 53, 224, 208))
Fill-Rounded 398 838 284 264 104 ([System.Drawing.Color]::FromArgb(255, 95, 242, 224))

$eyeBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(255, 11, 16, 32))
$graphics.FillEllipse($eyeBrush, 470, 930, 46, 46)
$graphics.FillEllipse($eyeBrush, 566, 930, 46, 46)
$eyeBrush.Dispose()

$smile = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(255, 11, 16, 32), 12)
$graphics.DrawLine($smile, 500, 1010, 580, 1010)
$smile.Dispose()

# Text.
$center = New-Object System.Drawing.StringFormat
$center.Alignment = [System.Drawing.StringAlignment]::Center

$titleFont = New-Object System.Drawing.Font("Arial", 124, [System.Drawing.FontStyle]::Bold)
$accentFont = New-Object System.Drawing.Font("Arial", 54, [System.Drawing.FontStyle]::Bold)
$taglineFont = New-Object System.Drawing.Font("Arial", 27, [System.Drawing.FontStyle]::Regular)
$footerFont = New-Object System.Drawing.Font("Arial", 19, [System.Drawing.FontStyle]::Regular)

$white = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(255, 238, 243, 255))
$cyan = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(255, 53, 224, 208))
$muted = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(255, 147, 160, 191))

$graphics.DrawString("DODGE", $titleFont, $white, [float]($width / 2), 1190, $center)
$graphics.DrawString("THE BLOCKS", $accentFont, $cyan, [float]($width / 2), 1400, $center)
$graphics.DrawString("dodge, graze, survive", $taglineFont, $muted, [float]($width / 2), 1510, $center)
$graphics.DrawString("made with Godot", $footerFont, $muted, [float]($width / 2), 1790, $center)

$script:ok = $true
try {
    $bitmap.Save($outPath, [System.Drawing.Imaging.ImageFormat]::Png)
} catch {
    Write-Error "Could not save splash: $_"
    $script:ok = $false
}

$titleFont.Dispose()
$accentFont.Dispose()
$taglineFont.Dispose()
$footerFont.Dispose()
$white.Dispose()
$cyan.Dispose()
$muted.Dispose()
$gradient.Dispose()
$graphics.Dispose()
$bitmap.Dispose()

if ($script:ok) {
    Write-Output "saved $outPath"
    exit 0
}
exit 1
