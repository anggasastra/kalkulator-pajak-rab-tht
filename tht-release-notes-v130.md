## Kalkulator Pajak & RAB THT v1.3.0

### Fitur bisnis baru (tab **Bisnis**)
- **Rekap Pembayaran & Piutang** — catat pembayaran per proyek (manual / proyek tersimpan), total nilai proyek, terbayar, sisa piutang, dan rekap per proyek.
- **Surat Penawaran** — otomatis dari RAB aktif (nomor, masa berlaku, tempat/tanggal, kop & TTD mengikuti RAB), cetak PDF / Excel.
- **Rekap Pajak Bulanan** — detail per bulan (DPP, PPN, PPh) dari riwayat kalkulator + RAB tersimpan + catatan pajak manual; export Excel per bulan.
- **HOK Tukang/Helper per proyek** — hari × upah per pekerja, ringkasan per proyek dan per peran.
- **BAST Otomatis** — berita acara serah terima dari item RAB (kondisi "Baik, berfungsi"), penerima & jabatan editable, cetak PDF / Excel.
- **Foto Dokumentasi Progres** — upload banyak foto (otomatis diperkecil 800px JPEG), keterangan + tanggal per foto, centang **Ikut Cetak**, cetak lembar foto.
- **Stok Material + Harga Beli Terakhir** — mutasi masuk/keluar per material; harga beli terakhir otomatis masuk database harga RAB.

### Simpan RAB yang fleksibel
- Tombol **Simpan** di RAB: menyimpan draft RAB (nomor, meta, setting, item) **sekalian memperbarui database harga** dari `modalAwal` tiap item.
- Klik **Export Excel / PDF / Cetak** otomatis ikut menyimpan draft + update harga — jadi bisa simpan saja sebagai draft, atau langsung export.

### Mirror database + backup otomatis (Electron)
- Setiap perubahan data menulis mirror ke `tht-latest.json` + snapshot berkala di folder `backup` data aplikasi (retensi bisa diatur: interval 15/30/60/180 menit, simpan 10/30/50 snapshot).
- Jika `localStorage` kosong saat aplikasi dibuka, data dipulihkan dari mirror secepatnya.

### Perbaikan tampilan
- Meta RAB dirapikan: Nama Pekerjaan, Instansi/Klien, Lokasi, Nomor RAB, Tanggal, Keterangan Harga kini tidak menumpuk.

### Unduhan
- `Kalkulator.Pajak.RAB.THT.Setup.v1.3.0.exe` — installer Windows (x64).
- APK Android (`Kalkulator.Pajak.RAB.THT-v1.3.0.apk`) menyusul dari build lokal bertanda tangan.

Web: https://anggasastra.github.io/kalkulator-pajak-rab-tht/
