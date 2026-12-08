# Zmenší fotky na veľkosť vhodnú pre web a e-mail (JPEG, najdlhšia strana max. 1600 px, kvalita 78).
# Nič nesťahuje, používa len System.Drawing, ktorý je súčasťou Windowsu.
#
# Použitie (PowerShell):
#   .\foto_kompresia.ps1 -Zdroj "C:\cesta\k\fotkam" -Ciel "C:\cesta\vystup" [-MaxSirka 1600] [-Kvalita 78]
param(
  [Parameter(Mandatory = $true)][string]$Zdroj,
  [Parameter(Mandatory = $true)][string]$Ciel,
  [int]$MaxSirka = 1600,
  [int]$Kvalita = 78
)
Add-Type -AssemblyName System.Drawing
New-Item -ItemType Directory -Force $Ciel | Out-Null
$enc = [System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object { $_.MimeType -eq 'image/jpeg' }
$p = New-Object System.Drawing.Imaging.EncoderParameters 1
$p.Param[0] = New-Object System.Drawing.Imaging.EncoderParameter ([System.Drawing.Imaging.Encoder]::Quality), ([long]$Kvalita)

Get-ChildItem $Zdroj -File | Where-Object { $_.Extension -match '^\.(jpe?g|png|bmp)$' } | ForEach-Object {
  $img = [System.Drawing.Image]::FromFile($_.FullName)
  # fotky z mobilu bývajú otočené v EXIF údaji; ak je záber na výšku otočený, otočíme ho
  if ($img.PropertyIdList -contains 0x0112) {
    switch ($img.GetPropertyItem(0x0112).Value[0]) {
      3 { $img.RotateFlip([System.Drawing.RotateFlipType]::Rotate180FlipNone) }
      6 { $img.RotateFlip([System.Drawing.RotateFlipType]::Rotate90FlipNone) }
      8 { $img.RotateFlip([System.Drawing.RotateFlipType]::Rotate270FlipNone) }
    }
  }
  $ratio = [Math]::Min(1.0, $MaxSirka / [Math]::Max($img.Width, $img.Height))
  $w = [int]($img.Width * $ratio); $h = [int]($img.Height * $ratio)
  $bmp = New-Object System.Drawing.Bitmap $w, $h
  $g = [System.Drawing.Graphics]::FromImage($bmp)
  $g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
  $g.DrawImage($img, 0, 0, $w, $h)
  $to = Join-Path $Ciel ([IO.Path]::GetFileNameWithoutExtension($_.Name) + '.jpg')
  $bmp.Save($to, $enc, $p)
  '{0}: {1}x{2} -> {3}x{4}, {5} kB' -f $_.Name, $img.Width, $img.Height, $w, $h, [int]((Get-Item $to).Length / 1KB)
  $g.Dispose(); $bmp.Dispose(); $img.Dispose()
}
