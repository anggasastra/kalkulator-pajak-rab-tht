# v1.5.0 — Status bar jadi menu kelompok fitur (dropdown)

**Yang berubah: navigasi saja.** Semua fitur lama tetap di tempatnya, hanya
dikelompokkan supaya status bar tidak lagi berisi 7 tab panjang.

## Status bar baru: 5 kelompok

| Kelompok | Isi |
|---|---|
| **Pajak** | Kalkulator PPN + PPh · Rekap Pajak Bulanan |
| **RAB & Proyek** | Pembuat RAB (Kop CV) · Rekap Proyek · Negosiasi, Termin & Checklist |
| **Dokumen** | Invoice & Faktur Pajak · Penawaran & BAST |
| **Keuangan** | Pembayaran & Piutang · HOK Tukang/Helper · Stok Material · Foto Progres · Mirror & Backup |
| **Karyawan** | Data Karyawan · Absensi · Slip Gaji |

## Detail perilaku

- Klik kelompok → dropdown berisi fiturnya (ikon + nama + keterangan singkat).
- Item yang menunjuk ke bagian dalam satu halaman (Keuangan, Karyawan) langsung
  menggulir ke bagian itu, jadi tidak perlu cari sendiri.
- Kelompok & item yang sedang dibuka ditandai kuning (amber) agar posisi jelas.
- Dropdown menutup saat item dipilih, klik di luar, atau tekan `Esc`.
- Di HP, kelompok turun jadi dua baris dan dropdown terbuka penuh selebar layar
  (tidak terpotong), tombol tetap besar untuk jempol.
- Pemanggilan lama `switchTab('rab')` tetap jalan (kompatibel dengan tombol lain
  di dalam aplikasi).

## Tidak ada perubahan pada

- Hitungan pajak, RAB, invoice, HOK, stok, slip gaji.
- Kop resmi CV. TRI HASTA TUNGGALINDO pada PDF/Excel.
- Format & nama file export.
