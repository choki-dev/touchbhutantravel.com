# Makes the silent homepage film from the original trek videos, using only what Windows already has.
# powershell -ExecutionPolicy Bypass -File _source\hero_video.ps1 1920 1080 4500000 hero.mp4
param([int]$w=1920,[int]$h=1080,[int]$rate=4500000,$name='hero.mp4',$src='D:\WEBSITE TOUCH BHUTAN TRAVEL\Landscape',$out="$PSScriptRoot\..\assets\video")
$ErrorActionPreference='Stop'; $out=(Resolve-Path $out).Path
# file, start second, end second
$cuts=@(@('1731312064991916 2.MP4',203.2,207.4),@('1731851266324063.mov',3,8),@('1731842620833328.mov',4,9),@('1731312064991916 2.MP4',4.4,8.3))
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$null=[Windows.Storage.StorageFile,Windows.Storage,ContentType=WindowsRuntime];$null=[Windows.Storage.StorageFolder,Windows.Storage,ContentType=WindowsRuntime]
$null=[Windows.Media.Editing.MediaClip,Windows.Media.Editing,ContentType=WindowsRuntime];$null=[Windows.Media.Editing.MediaComposition,Windows.Media.Editing,ContentType=WindowsRuntime]
$null=[Windows.Media.MediaProperties.MediaEncodingProfile,Windows.Media.MediaProperties,ContentType=WindowsRuntime];$null=[Windows.Media.Transcoding.TranscodeFailureReason,Windows.Media.Transcoding,ContentType=WindowsRuntime]
$all=[System.WindowsRuntimeSystemExtensions].GetMethods()|?{$_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1}
$one=($all|?{$_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1'})[0]; $prog=($all|?{$_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperationWithProgress`2'})[0]
function Wait-Op($o,$t){$k=$one.MakeGenericMethod($t).Invoke($null,@($o));$k.Wait();$k.Result}
$k=New-Object Windows.Media.Editing.MediaComposition; $add=[System.Collections.Generic.ICollection[Windows.Media.Editing.MediaClip]].GetMethod('Add')
foreach($c in $cuts){
  $f=Wait-Op ([Windows.Storage.StorageFile]::GetFileFromPathAsync((Join-Path $src $c[0]))) ([Windows.Storage.StorageFile])
  $m=Wait-Op ([Windows.Media.Editing.MediaClip]::CreateFromFileAsync($f)) ([Windows.Media.Editing.MediaClip])
  $m.TrimTimeFromStart=[TimeSpan]::FromSeconds($c[1]); $m.TrimTimeFromEnd=$m.OriginalDuration-[TimeSpan]::FromSeconds($c[2]); $m.Volume=0
  [void]$add.Invoke($k.Clips,@($m))
}
$p=[Windows.Media.MediaProperties.MediaEncodingProfile]::CreateMp4([Windows.Media.MediaProperties.VideoEncodingQuality]::HD1080p)
$p.Audio=$null; $p.Video.Width=$w; $p.Video.Height=$h; $p.Video.Bitrate=$rate
$dir=Wait-Op ([Windows.Storage.StorageFolder]::GetFolderFromPathAsync($out)) ([Windows.Storage.StorageFolder])
$dst=Wait-Op ($dir.CreateFileAsync($name,[Windows.Storage.CreationCollisionOption]::ReplaceExisting)) ([Windows.Storage.StorageFile])
$t=$prog.MakeGenericMethod([Windows.Media.Transcoding.TranscodeFailureReason],[double]).Invoke($null,@($k.RenderToFileAsync($dst,[Windows.Media.Editing.MediaTrimmingPreference]::Precise,$p)))
$t.Wait(); "$name $($t.Result)"
