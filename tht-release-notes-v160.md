# v1.6.0 — Tipografi PDF/print dibereskan (judul 16pt, isi 12pt, tabel 11pt)

Sebelumnya ukuran teks dokumen campur-aduk: judul 13,5pt, isi 9–10,5pt,
catatan 6,8pt — jadi terlihat "kurang enak dilihat" dan tidak konsisten.

## Skala baru (berlaku untuk RAB, Invoice/Faktur, dokumen lain & Excel print)

| Bagian | Ukuran |
|---|---|
| Judul dokumen (mis. RENCANA ANGGARAN BIAYA) | **16pt** tebal |
| Nama perusahaan di kop | **16pt** tebal |
| Tagline & alamat kop | 9,5pt |
| Isi paragraf / catatan penawaran / baris TTD | **12pt** |
| Isi tabel (uraian, volume, harga) | **11pt** |
| Header tabel | 10,5pt (sub-label 9pt) |
| Metadata proyek (label : nilai) | 10pt : 11pt |
| Terbilang | 11pt |
| Sub-judul bagian | 12pt |

## Perbaikan lain

- Baris tabel tidak lagi terpotong di pergantian halaman (`break-inside: avoid`).
- Header tabel dicetak ulang di halaman berikutnya bila tabel berlanjut.
- Blok terbilang & tanda tangan tidak terpisah ke halaman lain.
- Tinggi baris tabel dirapatkan (line-height 1,3) supaya kepadatan tetap enak.

## Catatan

Karena isi dokumen kini lebih besar (sebelumnya 9–10,5pt), RAB dengan banyak
item akan memakai halaman lebih banyak — itu konsekuensi wajar dari teks yang
lebih mudah dibaca. Tidak ada perubahan pada perhitungan, kop, atau nama file.
