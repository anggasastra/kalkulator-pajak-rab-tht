# Kalkulator Pajak & RAB THT v1.4.0

Rilis ini menjawab dua keluhan utama: **hasil Excel tanpa kop & tabel berantakan** dan **teks PDF terlalu besar**, plus modul **Karyawan** baru.

## 1. Export Excel — kop resmi + tabel rapi
- Semua export Excel (RAB, Invoice, Penawaran, BAST, Rekap Pajak) kini memakai **kop resmi CV. TRI HASTA TUNGGALINDO**: nama perusahaan, tagline, alamat lengkap, dan kontak/WA, diikuti garis pemisah.
- Judul dokumen + blok meta (proyek, klien, lokasi, tanggal / no. invoice) di bawah kop, masing-masing digabung (merge) selebar tabel.
- Lebar kolom diatur (No 5, Uraian 62, Volume 11, Satuan 11, Harga Satuan 21, Jumlah 21) sehingga tabel tidak lagi berantakan.
- Baris **TOTAL** dan **Terbilang** ikut tertulis di file.
- Berlaku juga untuk slip gaji & rekap absensi karyawan.

## 2. PDF proporsional (A4)
- Ukuran halaman eksplisit **A4 portrait, margin 12 mm atas/bawah dan 14 mm kiri/kanan**.
- Font dokumen diturunkan ke **10–10,5 pt**, tabel 10 pt, kop 15 pt — tidak lagi kebesaran dan tidak terpotong.
- Tabel memakai `table-layout: fixed` saat cetak supaya kolom rapi di kertas.

## 3. Modul Karyawan (baru)
Tab **Karyawan** berisi:
- **Data karyawan (CRUD)**: nama, NIK, jabatan, HP, alamat, gaji pokok, upah per hari, status, catatan. Ringkasan total karyawan/aktif/payroll langsung terlihat.
- **Absensi**: input manual (tanggal, status Hadir/Izin/Sakit/Alpa, jam masuk & pulang, keterangan) dan **import JSON/CSV** — format ini yang nanti dipakai aplikasi khusus karyawan, plus contoh template bisa diunduh.
- **Slip gaji**: pilih karyawan → gaji pokok, tunjangan, upah HOK otomatis dari catatan HOK, potongan lain, kasbon, PPh 21 sederhana → gaji bersih; bisa disimpan, dicetak ke PDF, dan diekspor ke Excel.
- Catatan HOK kini bisa ditautkan ke karyawan (`employeeId`), jadi upah harian slip gaji terisi otomatis.

## Catatan teknis
- Data karyawan/absensi/slip tersimpan di penyimpanan aplikasi yang sama (localStorage + mirror backup JSON), ikut pada Backup/Restore.
- Web (GitHub Pages), installer Windows, dan APK Android memakai sumber `www/` yang sama.
