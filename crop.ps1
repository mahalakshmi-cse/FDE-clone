Add-Type -AssemblyName System.Drawing
$path = 'C:\Users\mahal\OneDrive\Desktop\Webpractical\fde-clone\assets\img\faculty\arvind-p.jpg'
$tmp = 'C:\Users\mahal\OneDrive\Desktop\Webpractical\fde-clone\assets\img\faculty\arvind-p-crop.jpg'
$src = [System.Drawing.Image]::FromFile($path)
$bmp = New-Object System.Drawing.Bitmap 600,600
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
$dst = New-Object System.Drawing.Rectangle 0,0,600,600
$srcR = New-Object System.Drawing.Rectangle 0,140,576,576
$g.DrawImage($src, $dst, $srcR, [System.Drawing.GraphicsUnit]::Pixel)
$bmp.Save($tmp, [System.Drawing.Imaging.ImageFormat]::Jpeg)
$g.Dispose(); $bmp.Dispose(); $src.Dispose()
Move-Item -Force $tmp $path
Write-Output 'cropped'
