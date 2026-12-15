# Kalkulator Pajak & RAB THT

Aplikasi perencanaan & RAB ERP — **CV. TRI HASTA TUNGGALINDO**
(Kontraktor MEP, Perdagangan Umum, Instalasi Listrik & Automation)

Fitur:

- Kalkulator pajak: PPN (11% inklusif/eksklusif) dan unsur PPh 23 (2%) / PPh 21 atas jasa
- RAB (Rencana Anggaran Biaya): item, volume, harga satuan, total otomatis, cetak A4 dengan kop resmi
- Invoice & Faktur Pajak: nomor faktur, DPP, PPN, PPh terutang, status e-Faktur
- Offline penuh: Tailwind, FontAwesome, dan font di-vendor lokal (Electron & APK tidak butuh internet)

## Download

Release publik: **https://github.com/anggasastra/kalkulator-pajak-rab-tht/releases/tag/v1.0.0**

- Windows (installer NSIS): `Kalkulator.Pajak.RAB.THT.Setup.1.0.0.exe`
- Android (APK sideload): `Kalkulator.Pajak.RAB.THT-v1.0.apk`

## Build

```bash
npm install
npm run build:win     # installer Windows NSIS -> release/
npx cap sync android  # salin www/ ke project Android
# (di folder android/) ./gradlew assembleRelease   # APK release bertanda tangan -> app/build/outputs/apk/release/
```

APK dibuat untuk **sideload** (tanpa Google Play Console). Keystore release disimpan lokal di `release/tht-release.keystore` dan **tidak** di-commit ke repo — jaga file itu agar update APK berikutnya tetap bisa memakai signature yang sama.

## Deploy web gratis

Repo ini menyertakan workflow GitHub Actions (`.github/workflows/pages.yml`) yang mempublikasikan folder `www/` ke **GitHub Pages** setiap push ke `main`. URL: `https://<username>.github.io/kalkulator-pajak-rab-tht/`.
