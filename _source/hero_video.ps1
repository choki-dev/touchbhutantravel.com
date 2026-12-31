# Makes the silent homepage film from the original video, using only what Windows already has. Run it twice:
# powershell -ExecutionPolicy Bypass -File _source\hero_video.ps1 2560 1440 9000000 hero.mp4
# powershell -ExecutionPolicy Bypass -File _source\hero_video.ps1 1920 1080 3000000 hero-small.mp4
param([int]$w=2560,[int]$h=1440,[int]$rate=9000000,$name='hero.mp4',$src="$env:USERPROFILE\Downloads",$out="$PSScriptRoot\..\assets\video")
$ErrorActionPreference='Stop'; $out=(Resolve-Path $out).Path
# file, start second, end second
$cuts=@(,@('Spring.mp4',0,30.04))
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$null=[Windows.Storage.StorageFile,Windows.Storage,ContentType=WindowsRuntime];$null=[Windows.Storage.StorageFolder,Windows.Storage,ContentType=WindowsRuntime]
$null=[Windows.Media.Editing.MediaClip,Windows.Media.Editing,ContentType=WindowsRuntime];$null=[Windows.Media.Editing.MediaComposition,Windows.Media.Editing,ContentType=WindowsRuntime]
$null=[Windows.Media.MediaProperties.H264ProfileIds,Windows.Media.MediaProperties,ContentType=WindowsRuntime];$null=[Windows.Media.MediaProperties.MediaEncodingProfile,Windows.Media.MediaProperties,ContentType=WindowsRuntime];$null=[Windows.Media.Transcoding.TranscodeFailureReason,Windows.Media.Transcoding,ContentType=WindowsRuntime]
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
$p.Audio=$null; $p.Video.Width=$w; $p.Video.Height=$h; $p.Video.Bitrate=$rate; $p.Video.FrameRate.Numerator=25; $p.Video.FrameRate.Denominator=1; $p.Video.ProfileId=[Windows.Media.MediaProperties.H264ProfileIds]::High
$dir=Wait-Op ([Windows.Storage.StorageFolder]::GetFolderFromPathAsync($out)) ([Windows.Storage.StorageFolder])
$dst=Wait-Op ($dir.CreateFileAsync($name,[Windows.Storage.CreationCollisionOption]::ReplaceExisting)) ([Windows.Storage.StorageFile])
$t=$prog.MakeGenericMethod([Windows.Media.Transcoding.TranscodeFailureReason],[double]).Invoke($null,@($k.RenderToFileAsync($dst,[Windows.Media.Editing.MediaTrimmingPreference]::Precise,$p)))
$t.Wait(); "$name $($t.Result)"
