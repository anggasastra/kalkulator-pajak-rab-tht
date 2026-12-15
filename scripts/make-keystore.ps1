# Buat keystore baru (alias trihasta) lalu build APK release.
# Password diminta dari terminal (tidak tampil di layar/chat).
$ErrorActionPreference = 'Stop'

$root = 'C:\Users\ANGGA\Downloads\Kalkulator-Pajak-RAB-THT'
$jbr  = 'C:\Program Files\Android\Android Studio\jbr'
$keytool = Join-Path $jbr 'bin\keytool.exe'
$ks = Join-Path $root 'release\tht-release.keystore'

if (!(Test-Path $keytool)) { throw "keytool tidak ditemukan: $keytool" }

# Cadangkan keystore lama (password lama tidak diketahui -> tidak bisa dipakai)
if (Test-Path $ks) {
    $bak = Join-Path $root ('release\tht-release-old-' + (Get-Date -Format 'yyyyMMdd-HHmmss') + '.keystore')
    Move-Item $ks $bak
    Write-Host "Keystore lama dicadangkan ke: $bak"
}

function Read-SecretPlain([string]$prompt) {
    $sec = Read-Host $prompt -AsSecureString
    return [Runtime.InteropServices.Marshal]::PtrToStringAuto(
        [Runtime.InteropServices.Marshal]::SecureStringToBSTR($sec))
}

$plain  = Read-SecretPlain 'Password keystore baru (minimal 6 karakter)'
$plain2 = Read-SecretPlain 'Ulangi password'
if ($plain -ne $plain2) { throw 'Password tidak sama. Ulangi script.' }
if ($plain.Length -lt 6) { throw 'Password minimal 6 karakter. Ulangi script.' }

& $keytool -genkeypair -v -keystore $ks -alias trihasta -keyalg RSA -keysize 2048 `
    -validity 10000 -storepass $plain -keypass $plain `
    -dname "CN=CV. TRI HASTA TUNGGALINDO, OU=IT, O=CV. TRI HASTA TUNGGALINDO, L=Negara, ST=Bali, C=ID"
if ($LASTEXITCODE -ne 0) { throw 'keytool gagal membuat keystore.' }
Write-Host "Keystore baru dibuat: $ks"

$env:JAVA_HOME = 'C:/Program Files/Android/Android Studio/jbr'
$env:THT_KEYSTORE_PASSWORD = $plain
$env:THT_KEY_PASSWORD = $plain

Set-Location (Join-Path $root 'android')
& .\gradlew.bat assembleRelease --console=plain
if ($LASTEXITCODE -eq 0) {
    Write-Host 'BUILD_APK_SELESAI - balas "selesai" di chat Hermes.'
} else {
    Write-Host 'BUILD_APK_GAGAL - lihat error di atas.'
}
