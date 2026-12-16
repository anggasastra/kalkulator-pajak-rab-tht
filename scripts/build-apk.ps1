<#
  Build APK release Kalkulator Pajak & RAB THT (versi mengikuti android/app/build.gradle).
  Keystore: release\tht-release.keystore. Password diminta dari terminal (tidak tampil di layar/chat),
  hanya dipakai proses ini. Script menyinkronkan www/ -> android assets dulu (npx cap sync android)
  supaya isi APK selalu mengikuti www/index.html terbaru, baru menjalankan Gradle.
#>
$ErrorActionPreference = 'Stop'

$root = 'C:\Users\ANGGA\Downloads\Kalkulator-Pajak-RAB-THT'
$ks   = Join-Path $root 'release\tht-release.keystore'
if (!(Test-Path $ks)) { throw "Keystore tidak ditemukan: $ks" }

function Read-SecretPlain([string]$prompt) {
    $sec = Read-Host $prompt -AsSecureString
    return [Runtime.InteropServices.Marshal]::PtrToStringAuto(
        [Runtime.InteropServices.Marshal]::SecureStringToBSTR($sec))
}

$plain = Read-SecretPlain 'Password keystore (yang sama dengan pembuatan keystore terakhir)'
if ($plain.Length -lt 6) { throw 'Password minimal 6 karakter. Ulangi script.' }

$env:JAVA_HOME = 'C:/Program Files/Android/Android Studio/jbr'
$env:THT_KEYSTORE_PASSWORD = $plain
$env:THT_KEY_PASSWORD = $plain

# 1) Sinkronkan webDir (www) ke aset Android — tanpa ini APK memuat index.html lama.
Set-Location $root
& .\node_modules\.bin\cap.cmd sync android
if ($LASTEXITCODE -ne 0) { throw "cap sync android gagal (exit $LASTEXITCODE)" }

# Pastikan index.html hasil sync sama persis dengan www/index.html
$src = Join-Path $root 'www\index.html'
$dst = Join-Path $root 'android\app\src\main\assets\public\index.html'
if ((Get-FileHash $src).Hash -ne (Get-FileHash $dst).Hash) {
    throw 'Hasil cap sync TIDAK sama dengan www/index.html — build dibatalkan.'
}
Write-Host 'SYNC_OK - www/index.html tersinkron ke APK.'

# 2) Build release APK.
Set-Location (Join-Path $root 'android')
& .\gradlew.bat assembleRelease --console=plain
if ($LASTEXITCODE -eq 0) {
    Write-Host 'BUILD_APK_SELESAI - balas "selesai" di chat Hermes untuk verifikasi & upload ke Release.'
} else {
    Write-Host 'BUILD_APK_GAGAL - lihat error di atas (kemungkinan password salah).'
}
