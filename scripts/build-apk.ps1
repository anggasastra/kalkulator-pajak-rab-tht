# Build APK release (versi mengikuti android/app/build.gradle: versionName/versionCode) memakai keystore yang sudah ada (release\tht-release.keystore).
# Password diminta dari terminal (tidak tampil di layar/chat), hanya dipakai proses ini.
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

Set-Location (Join-Path $root 'android')
& .\gradlew.bat assembleRelease --console=plain
if ($LASTEXITCODE -eq 0) {
    Write-Host 'BUILD_APK_SELESAI - balas "selesai" di chat Hermes untuk verifikasi & upload ke Release.'
} else {
    Write-Host 'BUILD_APK_GAGAL - lihat error di atas (kemungkinan password salah).'
}
