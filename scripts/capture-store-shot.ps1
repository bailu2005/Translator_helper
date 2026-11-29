param(
  [string]$Out = 'store/screenshots/01-main.png',
  [int]$Width = 1280,
  [int]$Height = 800,
  [int]$Delay = 8,
  [string]$Background = '#ffffff'
)

Add-Type -AssemblyName System.Drawing
Add-Type @'
using System;
using System.Runtime.InteropServices;

public static class Win32Capture {
    [DllImport("user32.dll")]
    public static extern IntPtr GetForegroundWindow();

    [DllImport("user32.dll")]
    public static extern bool GetClientRect(IntPtr hWnd, out RECT lpRect);

    [DllImport("user32.dll")]
    public static extern bool ClientToScreen(IntPtr hWnd, ref POINT lpPoint);

    [DllImport("user32.dll")]
    public static extern bool SetProcessDPIAware();

    public struct RECT { public int Left, Top, Right, Bottom; }
    public struct POINT { public int X, Y; }
}
'@

[Win32Capture]::SetProcessDPIAware() | Out-Null

Write-Host "Switch to the browser window now. Capturing in $Delay seconds..." -ForegroundColor Cyan
Start-Sleep -Seconds $Delay

$handle = [Win32Capture]::GetForegroundWindow()
if ($handle -eq [IntPtr]::Zero) {
  throw 'No foreground window found.'
}

$rect = New-Object Win32Capture+RECT
[Win32Capture]::GetClientRect($handle, [ref]$rect) | Out-Null
$origin = New-Object Win32Capture+POINT
[Win32Capture]::ClientToScreen($handle, [ref]$origin) | Out-Null

$clientWidth = $rect.Right - $rect.Left
$clientHeight = $rect.Bottom - $rect.Top
if ($clientWidth -le 0 -or $clientHeight -le 0) {
  throw 'Foreground window has no client area.'
}

$source = New-Object System.Drawing.Bitmap $clientWidth, $clientHeight
$sourceGraphics = [System.Drawing.Graphics]::FromImage($source)
$sourceGraphics.CopyFromScreen($origin.X, $origin.Y, 0, 0, $source.Size)

$scale = [Math]::Min($Width / $clientWidth, $Height / $clientHeight)
$drawWidth = [int]($clientWidth * $scale)
$drawHeight = [int]($clientHeight * $scale)

$canvas = New-Object System.Drawing.Bitmap $Width, $Height
$canvasGraphics = [System.Drawing.Graphics]::FromImage($canvas)
$canvasGraphics.Clear([System.Drawing.ColorTranslator]::FromHtml($Background))
$canvasGraphics.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
$canvasGraphics.DrawImage(
  $source,
  [int](($Width - $drawWidth) / 2),
  [int](($Height - $drawHeight) / 2),
  $drawWidth,
  $drawHeight
)

$resolvedOut = if ([System.IO.Path]::IsPathRooted($Out)) {
  $Out
} else {
  Join-Path (Get-Location) $Out
}
$outPath = [System.IO.Path]::GetFullPath($resolvedOut)
$outDir = [System.IO.Path]::GetDirectoryName($outPath)
if ($outDir) {
  New-Item -ItemType Directory -Force -Path $outDir | Out-Null
}
$canvas.Save($outPath, [System.Drawing.Imaging.ImageFormat]::Png)

$sourceGraphics.Dispose()
$source.Dispose()
$canvasGraphics.Dispose()
$canvas.Dispose()

Write-Host "Saved $Width x $Height screenshot to $outPath" -ForegroundColor Green
