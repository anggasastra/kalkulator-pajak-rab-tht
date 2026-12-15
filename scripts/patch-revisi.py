# -*- coding: utf-8 -*-
"""Revisi user (11 poin) -> www/index.html. LF-only, assert anchor count."""
import sys

P = 'www/index.html'
raw = open(P, 'rb').read()
had_crlf = raw.count(b'\r\n')
t = raw.decode('utf-8').replace('\r\n', '\n')

def rep(old, new, expected=1):
    global t
    n = t.count(old)
    assert n == expected, f'anchor count {n} != {expected}: {old[:90]!r}'
    t = t.replace(old, new)

def rep_all(old, new, expected):
    global t
    n = t.count(old)
    assert n == expected, f'anchor-all count {n} != {expected}: {old[:90]!r}'
    t = t.replace(old, new)

# ---------------------------------------------------------------- r3: judul universal
rep('<title>Kalkulator Pajak & RAB - CV. TRI HASTA TUNGGALINDO</title>',
    '<title>Kalkulator Pajak & RAB</title>')

# r3: header aplikasi universal (tanpa kop/nama perusahaan)
rep('''            <!-- Brand & Corporate Info -->
            <div class="flex items-center gap-2.5 sm:gap-3.5 min-w-0">
                <div class="w-9 h-9 sm:w-10 sm:h-10 rounded-xl bg-white flex items-center justify-center shadow-lg shadow-amber-500/20 shrink-0 overflow-hidden p-1">
                    <img src="assets/logo-tri-hasta.png" alt="Logo CV. TRI HASTA TUNGGALINDO" class="w-full h-full object-contain">
                </div>
                <div class="min-w-0">
                    <div class="flex items-center gap-1.5 sm:gap-2">
                        <h1 class="font-extrabold text-xs sm:text-base tracking-tight text-white truncate">CV. TRI HASTA TUNGGALINDO</h1>
                        <span class="px-1.5 sm:px-2 py-0.5 rounded text-[9px] sm:text-[10px] font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30 shrink-0">
                            KONTRAKTOR MEP & AUTOMATION
                        </span>
                    </div>
                    <p class="text-[10px] sm:text-xs text-slate-400 truncate mt-0.5">Kalkulator Pajak (PPN + PPh), RAB Otomatis, Invoice & Perencanaan Proyek</p>
                </div>
            </div>''',
    '''            <!-- Brand aplikasi universal (bukan kop perusahaan; kop hanya di dokumen) -->
            <div class="flex items-center gap-2.5 sm:gap-3.5 min-w-0">
                <div class="w-9 h-9 sm:w-10 sm:h-10 rounded-xl bg-amber-500 flex items-center justify-center shadow-lg shadow-amber-500/20 shrink-0">
                    <i class="fa-solid fa-calculator text-slate-900 text-base sm:text-lg"></i>
                </div>
                <div class="min-w-0">
                    <div class="flex items-center gap-1.5 sm:gap-2">
                        <h1 class="font-extrabold text-xs sm:text-base tracking-tight text-white truncate">Kalkulator Pajak &amp; RAB</h1>
                        <span class="px-1.5 sm:px-2 py-0.5 rounded text-[9px] sm:text-[10px] font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30 shrink-0">
                            PPN &bull; PPh &bull; RAB &bull; INVOICE
                        </span>
                    </div>
                    <p class="text-[10px] sm:text-xs text-slate-400 truncate mt-0.5">Kalkulator Pajak (PPN + PPh), RAB Otomatis, Invoice &amp; Faktur Pajak</p>
                </div>
            </div>''')

# chip versi di header (universal)
rep('<span>Auto-Save Lokal</span>',
    '<span>Auto-Save Lokal</span>\n                <span class="text-slate-500">|</span>\n                <span>v1.2.0</span>')

# input file TTD tersembunyi (dipakai tombol di toolbar RAB & Invoice)
rep('<div id="toast-container" class="fixed bottom-5 right-5 z-50 flex flex-col gap-2 pointer-events-none no-print"></div>',
    '''<div id="toast-container" class="fixed bottom-5 right-5 z-50 flex flex-col gap-2 pointer-events-none no-print"></div>
    <input type="file" id="ttd-rab-file" accept="image/*" class="hidden" onchange="handleSignFile(this, 'rab')">
    <input type="file" id="ttd-inv-file" accept="image/*" class="hidden" onchange="handleSignFile(this, 'invoice')">
    <input type="file" id="ttd-fp-file" accept="image/*" class="hidden" onchange="handleSignFile(this, 'faktur')">''')

# ---------------------------------------------------------------- r4: kop RAB dinamis
rep('''                <!-- KOP SURAT RESMI CV. TRI HASTA TUNGGALINDO -->
                <div class="kop-official mb-2">
                    <div class="kop-official-row">
                        <div class="kop-official-logo"><img src="assets/logo-tri-hasta.png" alt="Logo CV. TRI HASTA TUNGGALINDO"></div>
                        <div class="kop-official-text">
                            <div class="kop-official-name">CV. TRI HASTA TUNGGALINDO</div>
                            <div class="kop-official-tag">KONTRAKTOR MEP, PERDAGANGAN UMUM, INSTALATIR LISTRIK &amp; AUTOMATION</div>
                            <div class="kop-official-addr">Jl. Danau Toba No. 29, Desa Lelateng, Kec. Negara, Kab. Jembrana, Bali 82214</div>
                            <div class="kop-official-addr">Telp/WA <b>0812-3645-4525</b> / <b>+62 818-0558-0462</b> &nbsp;•&nbsp; Email <b>cv.trihastatunggalindo@gmail.com</b> • trihastatunggalindo@yahoo.com</div>
                        </div>
                    </div>
                </div>''',
    '''                <!-- KOP SURAT (bisa diganti lewat tombol Ganti Kop) -->
                <div class="kop-official mb-2">
                    <div class="kop-official-row">
                        <div class="kop-official-logo"><img class="kop-logo-img" src="assets/logo-tri-hasta.png" alt="Logo perusahaan"></div>
                        <div class="kop-official-text">
                            <div class="kop-official-name kop-nama">CV. TRI HASTA TUNGGALINDO</div>
                            <div class="kop-official-tag kop-tagline">KONTRAKTOR MEP, PERDAGANGAN UMUM, INSTALATIR LISTRIK &amp; AUTOMATION</div>
                            <div class="kop-official-addr kop-addr-1">Jl. Danau Toba No. 29, Desa Lelateng, Kec. Negara, Kab. Jembrana, Bali 82214</div>
                            <div class="kop-official-addr kop-addr-2">Telp/WA 0812-3645-4525 / +62 818-0558-0462 &bull; Email cv.trihastatunggalindo@gmail.com</div>
                        </div>
                    </div>
                </div>''')

# ---------------------------------------------------------------- r8: grid meta RAB rata (: sejajar)
rep('''                    <div class="grid grid-cols-1 md:grid-cols-2 gap-3.5 sm:gap-4 text-xs bg-slate-50/80 p-3.5 sm:p-4 rounded-xl border border-slate-200">
                        <div class="space-y-2">
                            <div class="flex flex-col sm:flex-row sm:items-center gap-1 sm:gap-2">
                                <span class="sm:w-28 font-bold text-slate-600 shrink-0">Nama Pekerjaan :</span>
                                <input type="text" id="rab-meta-proyek" value="Pengadaan & Instalasi Sistem CCTV dan Panel SDP" onchange="saveRabMeta()" class="flex-1 min-w-0 font-bold text-slate-900 border-b border-slate-300 focus:border-amber-500 px-1 py-0.5 bg-transparent">
                            </div>
                            <div class="flex flex-col sm:flex-row sm:items-center gap-1 sm:gap-2">
                                <span class="sm:w-28 font-bold text-slate-600 shrink-0">Instansi / Klien :</span>
                                <input type="text" id="rab-meta-klien" value="Dinas Pendidikan Kepemudaan dan Olahraga" onchange="saveRabMeta()" class="flex-1 min-w-0 font-semibold text-slate-800 border-b border-slate-300 focus:border-amber-500 px-1 py-0.5 bg-transparent">
                            </div>
                            <div class="flex flex-col sm:flex-row sm:items-center gap-1 sm:gap-2">
                                <span class="sm:w-28 font-bold text-slate-600 shrink-0">Lokasi Proyek :</span>
                                <input type="text" id="rab-meta-lokasi" value="Kabupaten Jembrana, Bali" onchange="saveRabMeta()" class="flex-1 min-w-0 text-slate-800 border-b border-slate-300 focus:border-amber-500 px-1 py-0.5 bg-transparent">
                            </div>
                        </div>

                        <div class="space-y-2">
                            <div class="flex flex-col sm:flex-row sm:items-center gap-1 sm:gap-2">
                                <span class="sm:w-28 font-bold text-slate-600 shrink-0">Nomor RAB :</span>
                                <input type="text" id="rab-meta-nomor" value="014/RAB-THT/XII/2026" onchange="saveRabMeta()" class="flex-1 min-w-0 font-mono font-bold text-slate-900 border-b border-slate-300 focus:border-amber-500 px-1 py-0.5 bg-transparent">
                            </div>
                            <div class="flex flex-col sm:flex-row sm:items-center gap-1 sm:gap-2">
                                <span class="sm:w-28 font-bold text-slate-600 shrink-0">Tanggal :</span>
                                <input type="text" id="rab-meta-tanggal" value="15 Desember 2026" onchange="saveRabMeta()" class="flex-1 min-w-0 text-slate-800 border-b border-slate-300 focus:border-amber-500 px-1 py-0.5 bg-transparent">
                            </div>
                            <div class="flex flex-col sm:flex-row sm:items-center gap-1 sm:gap-2">
                                <span class="sm:w-28 font-bold text-slate-600 shrink-0">Keterangan Harga :</span>
                                <span class="font-semibold text-emerald-700">Sudah Termasuk PPN & PPh (All-In)</span>
                            </div>
                        </div>
                    </div>''',
    '''                    <div class="grid grid-cols-1 md:grid-cols-2 gap-3.5 sm:gap-4 text-xs bg-slate-50/80 p-3.5 sm:p-4 rounded-xl border border-slate-200">
                        <div class="space-y-2">
                            <div class="tht-meta-row">
                                <span class="tht-meta-label">Nama Pekerjaan<span class="tht-meta-colon">:</span></span>
                                <input type="text" id="rab-meta-proyek" value="Pengadaan & Instalasi Sistem CCTV dan Panel SDP" onchange="saveRabMeta()" class="flex-1 min-w-0 font-bold text-slate-900 border-b border-slate-300 focus:border-amber-500 px-1 py-0.5 bg-transparent">
                            </div>
                            <div class="tht-meta-row">
                                <span class="tht-meta-label">Instansi / Klien<span class="tht-meta-colon">:</span></span>
                                <input type="text" id="rab-meta-klien" value="Dinas Pendidikan Kepemudaan dan Olahraga" onchange="saveRabMeta()" class="flex-1 min-w-0 font-semibold text-slate-800 border-b border-slate-300 focus:border-amber-500 px-1 py-0.5 bg-transparent">
                            </div>
                            <div class="tht-meta-row">
                                <span class="tht-meta-label">Lokasi Proyek<span class="tht-meta-colon">:</span></span>
                                <input type="text" id="rab-meta-lokasi" value="Kabupaten Jembrana, Bali" onchange="saveRabMeta()" class="flex-1 min-w-0 text-slate-800 border-b border-slate-300 focus:border-amber-500 px-1 py-0.5 bg-transparent">
                            </div>
                        </div>

                        <div class="space-y-2">
                            <div class="tht-meta-row">
                                <span class="tht-meta-label">Nomor RAB<span class="tht-meta-colon">:</span></span>
                                <span class="flex items-center gap-1 min-w-0">
                                    <input type="text" id="rab-meta-nomor" value="014/RAB-THT/XII/2026" onchange="saveRabMeta()" class="flex-1 min-w-0 font-mono font-bold text-slate-900 border-b border-slate-300 focus:border-amber-500 px-1 py-0.5 bg-transparent">
                                    <button type="button" onclick="applyNextNumber('rab')" title="Pakai nomor RAB berikutnya (anti duplikat)" class="btn btn-xs btn-secondary shrink-0 no-print"><i class="fa-solid fa-forward-step"></i></button>
                                </span>
                            </div>
                            <div class="tht-meta-row">
                                <span class="tht-meta-label">Tanggal<span class="tht-meta-colon">:</span></span>
                                <input type="text" id="rab-meta-tanggal" value="15 Desember 2026" onchange="saveRabMeta()" class="flex-1 min-w-0 text-slate-800 border-b border-slate-300 focus:border-amber-500 px-1 py-0.5 bg-transparent">
                            </div>
                            <div class="tht-meta-row">
                                <span class="tht-meta-label">Keterangan Harga<span class="tht-meta-colon">:</span></span>
                                <span class="font-semibold text-emerald-700">Sudah Termasuk PPN & PPh (All-In)</span>
                            </div>
                        </div>
                    </div>''')

# ---------------------------------------------------------------- r7: slot TTD RAB
rep('<div class="h-16 sm:h-20"></div>',
    '<div class="h-16 sm:h-20 flex items-end justify-center"><img id="rab-sign-img" class="sign-img hidden" alt="Tanda tangan"></div>')

# ---------------------------------------------------------------- r5: toggle Invoice/Faktur + TTD buttons
rep('''                        <button type="button" onclick="printSpecificDoc('print-faktur-only')" class="btn btn-sm btn-success whitespace-nowrap">
                            <i class="fa-solid fa-file-invoice"></i> Cetak Faktur Pajak
                        </button>
                    </div>''',
    '''                        <button type="button" onclick="printSpecificDoc('print-faktur-only')" class="btn btn-sm btn-success whitespace-nowrap">
                            <i class="fa-solid fa-file-invoice"></i> Cetak Faktur Pajak
                        </button>
                    </div>
                    <div class="flex flex-wrap items-center gap-2 pt-1">
                        <span class="text-xs font-bold text-slate-600">Tampilan dokumen:</span>
                        <button type="button" id="btn-show-invoice" onclick="showInvoiceDoc('invoice')" class="btn btn-sm btn-primary whitespace-nowrap"><i class="fa-solid fa-file-invoice-dollar"></i> Invoice</button>
                        <button type="button" id="btn-show-faktur" onclick="showInvoiceDoc('faktur')" class="btn btn-sm btn-secondary whitespace-nowrap"><i class="fa-solid fa-receipt"></i> Faktur Pajak</button>
                        <span class="text-slate-300">|</span>
                        <button type="button" onclick="document.getElementById('ttd-inv-file').click()" class="btn btn-sm btn-secondary whitespace-nowrap"><i class="fa-solid fa-pen-nib"></i> TTD Invoice</button>
                        <button type="button" onclick="document.getElementById('ttd-fp-file').click()" class="btn btn-sm btn-secondary whitespace-nowrap"><i class="fa-solid fa-pen-nib"></i> TTD Faktur</button>
                        <button type="button" onclick="openKopModal()" class="btn btn-sm btn-secondary whitespace-nowrap"><i class="fa-solid fa-building-columns"></i> Ganti Kop</button>
                    </div>''')

# r5: satu kolom, default Invoice tampil & Faktur hidden
rep('<div class="grid grid-cols-1 xl:grid-cols-12 gap-6 items-start">',
    '<div class="space-y-6">')
rep('<div id="invoice-wrapper" class="xl:col-span-7">', '<div id="invoice-wrapper">')
rep('<div id="faktur-pajak-wrapper" class="xl:col-span-5">', '<div id="faktur-pajak-wrapper" class="hidden">')

# r4+r6: kop Invoice dinamis + tombol nomor invoice berikutnya
rep('''                        <!-- KOP SURAT INVOICE -->
                        <div class="kop-official">
                            <div class="kop-official-row">
                                <div class="kop-official-logo"><img src="assets/logo-tri-hasta.png" alt="Logo CV. TRI HASTA TUNGGALINDO"></div>
                                <div class="kop-official-text flex-1">
                                    <div class="kop-official-name">CV. TRI HASTA TUNGGALINDO</div>
                                    <div class="kop-official-tag">KONTRAKTOR MEP, PERDAGANGAN UMUM, INSTALATIR LISTRIK &amp; AUTOMATION</div>
                                    <div class="kop-official-addr">Jl. Danau Toba No. 29, Desa Lelateng, Kec. Negara, Kab. Jembrana, Bali 82214 &nbsp;•&nbsp; Telp/WA <b>0812-3645-4525</b></div>
                                </div>
                                <div class="text-center sm:text-right shrink-0 w-full sm:w-auto pt-2 sm:pt-0 border-t sm:border-t-0 border-slate-200 self-start">
                                    <span class="px-3 py-1 rounded-lg bg-slate-900 text-amber-400 font-extrabold text-xs sm:text-sm tracking-widest uppercase inline-block">INVOICE</span>
                                    <p class="text-xs font-mono font-bold text-slate-800 mt-2">No: <input type="text" id="inv-no" value="028/INV-THT/XII/2026" onchange="saveAndRenderInvoice()" class="font-mono font-bold text-slate-900 border-b border-slate-300 w-40 sm:w-44 text-center sm:text-right bg-transparent"></p>
                                    <p class="text-xs text-slate-600 mt-1">Tgl: <input type="text" id="inv-tgl" value="15 Desember 2026" onchange="saveAndRenderInvoice()" class="text-slate-800 border-b border-slate-300 w-36 text-center sm:text-right bg-transparent"></p>
                                </div>
                            </div>
                        </div>''',
    '''                        <!-- KOP SURAT INVOICE (ngikut pengaturan Ganti Kop) -->
                        <div class="kop-official">
                            <div class="kop-official-row">
                                <div class="kop-official-logo"><img class="kop-logo-img" src="assets/logo-tri-hasta.png" alt="Logo perusahaan"></div>
                                <div class="kop-official-text flex-1">
                                    <div class="kop-official-name kop-nama">CV. TRI HASTA TUNGGALINDO</div>
                                    <div class="kop-official-tag kop-tagline">KONTRAKTOR MEP, PERDAGANGAN UMUM, INSTALATIR LISTRIK &amp; AUTOMATION</div>
                                    <div class="kop-official-addr kop-addr-1">Jl. Danau Toba No. 29, Desa Lelateng, Kec. Negara, Kab. Jembrana, Bali 82214</div>
                                    <div class="kop-official-addr kop-addr-2">Telp/WA 0812-3645-4525 / +62 818-0558-0462 &bull; Email cv.trihastatunggalindo@gmail.com</div>
                                </div>
                                <div class="text-center sm:text-right shrink-0 w-full sm:w-auto pt-2 sm:pt-0 border-t sm:border-t-0 border-slate-200 self-start">
                                    <span class="px-3 py-1 rounded-lg bg-slate-900 text-amber-400 font-extrabold text-xs sm:text-sm tracking-widest uppercase inline-block">INVOICE</span>
                                    <p class="text-xs font-mono font-bold text-slate-800 mt-2">No: <span class="inline-flex items-center gap-1"><input type="text" id="inv-no" value="028/INV-THT/XII/2026" onchange="saveAndRenderInvoice()" class="font-mono font-bold text-slate-900 border-b border-slate-300 w-40 sm:w-44 text-center sm:text-right bg-transparent"><button type="button" onclick="applyNextNumber('invoice')" title="Pakai nomor Invoice berikutnya (anti duplikat)" class="btn btn-xs btn-secondary shrink-0 no-print"><i class="fa-solid fa-forward-step"></i></button></span></p>
                                    <p class="text-xs text-slate-600 mt-1">Tgl: <input type="text" id="inv-tgl" value="15 Desember 2026" onchange="saveAndRenderInvoice()" class="text-slate-800 border-b border-slate-300 w-36 text-center sm:text-right bg-transparent"></p>
                                </div>
                            </div>
                        </div>''')

# r8: grid meta Invoice sama rata juga
rep_all('<div class="flex flex-col sm:flex-row sm:items-center gap-0.5 sm:gap-2">', '<div class="tht-meta-row">', 3)
rep('<span class="sm:w-28 font-bold text-slate-600 shrink-0">No. SP / Kontrak :</span>',
    '<span class="tht-meta-label">No. SP / Kontrak<span class="tht-meta-colon">:</span></span>')
rep('<span class="sm:w-28 font-bold text-slate-600 shrink-0">Jatuh Tempo :</span>',
    '<span class="tht-meta-label">Jatuh Tempo<span class="tht-meta-colon">:</span></span>')
rep('<span class="sm:w-28 font-bold text-slate-600 shrink-0">Rekening Transfer :</span>',
    '<span class="tht-meta-label">Rekening Transfer<span class="tht-meta-colon">:</span></span>')
rep('''                                <div class="flex items-center gap-2 pt-0.5">
                                    <span class="font-bold text-slate-600 shrink-0">NPWP Klien:</span>''',
    '''                                <div class="tht-meta-row">
                                    <span class="tht-meta-label">NPWP Klien<span class="tht-meta-colon">:</span></span>''')

# r7: slot TTD Invoice & Faktur
rep('<div class="h-16"></div>',
    '<div class="h-16 flex items-end justify-center"><img id="inv-sign-img" class="sign-img hidden" alt="Tanda tangan"></div>')
rep('<div class="h-10"></div>',
    '<div class="h-10 flex items-end justify-center"><img id="fp-sign-img" class="sign-img hidden" alt="Tanda tangan"></div>')

# r6: tombol NSFP berikutnya di Faktur
rep('<input type="text" id="fp-nsfp" value="010.004-26.48291088" onchange="saveAndRenderInvoice()" class="font-extrabold text-slate-950 border-b border-slate-400 bg-transparent w-full sm:w-44">',
    '<span class="inline-flex items-center gap-1"><input type="text" id="fp-nsfp" value="010.004-26.48291088" onchange="saveAndRenderInvoice()" class="font-extrabold text-slate-950 border-b border-slate-400 bg-transparent w-full sm:w-44"><button type="button" onclick="applyNextNumber(\'faktur\')" title="Pakai NSFP berikutnya (anti duplikat)" class="btn btn-xs btn-secondary shrink-0 no-print"><i class="fa-solid fa-forward-step"></i></button></span>')

# r1: label tombol Excel tersisa diperjelas (tombol CSV-"Excel" dihapus via line edit di bawah)
rep('<i class="fa-solid fa-file-excel"></i> Excel (.xlsx)', '<i class="fa-solid fa-file-excel"></i> Export Excel (.xlsx)')

# ---------------------------------------------------------------- state default baru
rep('''            priceDb: null,
            projects: []
        };''',
    '''            priceDb: null,
            projects: [],
            kop: {
                nama: 'CV. TRI HASTA TUNGGALINDO',
                tagline: 'KONTRAKTOR MEP, PERDAGANGAN UMUM, INSTALATIR LISTRIK & AUTOMATION',
                alamat: 'Jl. Danau Toba No. 29, Desa Lelateng, Kec. Negara, Kab. Jembrana, Bali 82214',
                kontak: 'Telp/WA 0812-3645-4525 / +62 818-0558-0462 • Email cv.trihastatunggalindo@gmail.com',
                logoDataUrl: '',
                logoSize: 116
            },
            signImages: { rab: '', invoice: '', faktur: '' },
            uiDokumen: 'invoice',
            numberRegistry: {
                rab: { next: 15, pattern: '{seq:03}/RAB-THT/{bulan:ROM}/{tahun}', used: [{ n: '014/RAB-THT/XII/2026', at: '2026-12-15T00:00:00.000Z' }] },
                invoice: { next: 29, pattern: '{seq:03}/INV-THT/{bulan:ROM}/{tahun}', used: [{ n: '028/INV-THT/XII/2026', at: '2026-12-15T00:00:00.000Z' }] },
                faktur: { next: 48291089, pattern: '{kode}.004-26.{seq:08}', used: [{ n: '010.004-26.48291088', at: '2026-12-15T00:00:00.000Z' }] }
            }
        };''')

# r6: catat nomor RAB manual ke registry (anti duplikat)
rep('''            document.getElementById('rab-sign-date').innerText = appState.rabMeta.tanggal;
            saveAppState();''',
    '''            document.getElementById('rab-sign-date').innerText = appState.rabMeta.tanggal;
            _noteDocumentNumber('rab', appState.rabMeta.nomor);
            saveAppState();''')

# r6: catat nomor Invoice & NSFP manual ke registry
rep('''            d.priceMode = document.getElementById('inv-price-mode').value;

            saveAppState();''',
    '''            d.priceMode = document.getElementById('inv-price-mode').value;
            _noteDocumentNumber('invoice', d.noInv);
            _noteDocumentNumber('faktur', d.nsfp);

            saveAppState();''')

# ---------------------------------------------------------------- r10: Excel tanpa Harga Satuan Awal
rep('return [idx + 1, item.nama, item.qty, item.satuan, Number(item.modalAwal) || 0, calc.hargaSatuanRab, (Number(item.qty) || 0) * calc.hargaSatuanRab];',
    'return [idx + 1, item.nama, item.qty, item.satuan, calc.hargaSatuanRab, (Number(item.qty) || 0) * calc.hargaSatuanRab];')
rep("const grand = rows.reduce((s, r) => s + r[6], 0);",
    "const grand = rows.reduce((s, r) => s + r[5], 0);")
rep("footerRows = [['', '', '', '', '', 'TOTAL RAB', grand]];",
    "footerRows = [['', '', '', '', 'TOTAL RAB', grand]];")
rep("fname = 'Invoice_CV-Tri-Hasta-Tunggalindo_' + _thtFileName(d.noInv || 'Invoice') + '.xlsx';",
    "fname = 'Invoice_' + _thtFileName(d.noInv || 'Invoice') + '.xlsx';")
rep("fname = 'RAB_CV-Tri-Hasta-Tunggalindo_' + _thtFileName(appState.rabMeta.nomor || 'RAB') + '.xlsx';",
    "fname = 'RAB_' + _thtFileName(appState.rabMeta.nomor || 'RAB') + '.xlsx';")
rep('''                const aoa = isInvoice
                    ? [['CV. TRI HASTA TUNGGALINDO'], ['INVOICE — ' + (appState.invoiceData.noInv || '')], [], ['No', 'Deskripsi', 'Volume', 'Satuan', 'Harga Satuan (DPP)', 'Jumlah (Rp)'], ...rows, [], ...footerRows]
                    : [['CV. TRI HASTA TUNGGALINDO'], ['RENCANA ANGGARAN BIAYA (RAB) — ' + (appState.rabMeta.nomor || '')], [], ['No', 'Uraian Barang / Pekerjaan', 'Volume', 'Satuan', 'Harga Satuan Awal (Modal)', 'Harga Satuan RAB', 'Jumlah Harga RAB'], ...rows, [], ...footerRows];
                const ws = XLSX.utils.aoa_to_sheet(aoa);
                ws['!cols'] = [{ wch: 5 }, { wch: 70 }, { wch: 10 }, { wch: 10 }, { wch: 22 }, { wch: 22 }, { wch: 22 }];''',
    '''                const aoa = isInvoice
                    ? [[kopNamaDokumen()], ['INVOICE — ' + (appState.invoiceData.noInv || '')], [], ['No', 'Deskripsi', 'Volume', 'Satuan', 'Harga Satuan (DPP)', 'Jumlah (Rp)'], ...rows, [], ...footerRows]
                    : [[kopNamaDokumen()], ['RENCANA ANGGARAN BIAYA (RAB) — ' + (appState.rabMeta.nomor || '')], [], ['No', 'Uraian Barang / Pekerjaan', 'Volume', 'Satuan', 'Harga Satuan RAB', 'Jumlah Harga RAB'], ...rows, [], ...footerRows];
                const ws = XLSX.utils.aoa_to_sheet(aoa);
                ws['!cols'] = [{ wch: 5 }, { wch: 70 }, { wch: 10 }, { wch: 10 }, { wch: 22 }, { wch: 22 }];''')

# nama file PDF universal (tanpa nama perusahaan)
rep("label + '_CV-Tri-Hasta-Tunggalindo_' +", "label + '_' +")
rep("'RAB_CV-Tri-Hasta-Tunggalindo_' +", "'RAB_' +")

# ---------------------------------------------------------------- r2: CRUD Database Harga lengkap
rep('''        function openPriceDbModal() {
            const db = getPriceDb();
            const rows = db.map((p, i) => `
                <div class="tht-db-row p-2 rounded-lg border border-slate-200 bg-slate-50/70">
                    <input type="text" value="${escapeHtmlText(p.nama)}" onchange="updatePriceDbRow(${i}, 'nama', this.value)" class="px-2 py-1.5 rounded-lg border border-slate-300 text-xs font-semibold bg-white min-w-0" placeholder="Uraian">
                    <input type="text" value="${escapeHtmlText(p.satuan)}" onchange="updatePriceDbRow(${i}, 'satuan', this.value)" class="db-sat px-2 py-1.5 rounded-lg border border-slate-300 text-xs font-semibold bg-white text-center" placeholder="Satuan">
                    <input type="number" value="${Number(p.modalAwal) || 0}" min="0" step="100" onchange="updatePriceDbRow(${i}, 'modalAwal', Number(this.value))" class="px-2 py-1.5 rounded-lg border border-amber-300 text-xs font-mono font-bold bg-white text-right min-w-0" placeholder="Modal">
                    <button type="button" onclick="removePriceDbRow(${i})" class="btn btn-xs btn-danger justify-center"><i class="fa-solid fa-trash-can"></i></button>
                </div>`).join('');
            document.getElementById('modal-title').innerText = 'Database Harga Satuan — CV. TRI HASTA TUNGGALINDO';
            document.getElementById('modal-body').innerHTML = `<div class="space-y-2">${rows || '<p class="text-xs text-slate-400 text-center py-6">Database kosong.</p>'}</div>`;
            document.getElementById('modal-footer').innerHTML = `
                <button type="button" onclick="addPriceDbRow()" class="btn btn-sm btn-amber mr-auto"><i class="fa-solid fa-plus"></i> Baris Baru</button>
                <button type="button" onclick="resetPriceDb()" class="btn btn-sm btn-secondary">Reset Default</button>
                <button type="button" onclick="closeConfirmModal()" class="btn btn-sm btn-primary">Selesai</button>`;
            document.getElementById('custom-modal').classList.remove('hidden');
        }''',
    '''        let _priceDbQuery = '';
        let _priceDbSort = 'nama';

        function openPriceDbModal() {
            document.getElementById('modal-title').innerText = 'Database Harga Satuan (CRUD)';
            document.getElementById('modal-body').innerHTML = `
                <div class="space-y-3">
                    <p class="text-xs text-slate-500">Tambah, ubah, cari, urutkan, dan hapus item di sini. Perubahan langsung tersimpan dan langsung dipakai di form RAB.</p>
                    <div class="flex flex-col sm:flex-row gap-2">
                        <input type="text" id="pdb-search" value="${escapeHtmlText(_priceDbQuery)}" oninput="_priceDbQuery = this.value; renderPriceDbModalList();" placeholder="Cari uraian / satuan..." class="flex-1 min-w-0 px-3 py-2 rounded-lg border border-slate-300 text-xs font-semibold bg-white">
                        <select id="pdb-sort" onchange="_priceDbSort = this.value; renderPriceDbModalList();" class="px-2 py-2 rounded-lg border border-slate-300 text-xs font-bold bg-white shrink-0">
                            <option value="nama" ${_priceDbSort === 'nama' ? 'selected' : ''}>Urut: A-Z</option>
                            <option value="murah" ${_priceDbSort === 'murah' ? 'selected' : ''}>Harga termurah</option>
                            <option value="mahal" ${_priceDbSort === 'mahal' ? 'selected' : ''}>Harga termahal</option>
                        </select>
                    </div>
                    <p id="pdb-count" class="text-[11px] font-bold text-slate-500"></p>
                    <div id="pdb-list" class="space-y-2"></div>
                </div>`;
            document.getElementById('modal-footer').innerHTML = `
                <button type="button" onclick="addPriceDbRow()" class="btn btn-sm btn-amber mr-auto"><i class="fa-solid fa-plus"></i> Tambah Item</button>
                <button type="button" onclick="resetPriceDb()" class="btn btn-sm btn-secondary">Reset Default</button>
                <button type="button" onclick="closeConfirmModal()" class="btn btn-sm btn-primary">Selesai</button>`;
            document.getElementById('custom-modal').classList.remove('hidden');
            renderPriceDbModalList();
        }

        function renderPriceDbModalList() {
            const listEl = document.getElementById('pdb-list');
            if (!listEl) return;
            const db = getPriceDb();
            const q = String(_priceDbQuery || '').trim().toLowerCase();
            let entries = db.map((p, i) => ({ p, i })).filter(({ p }) =>
                !q || String(p.nama || '').toLowerCase().includes(q) || String(p.satuan || '').toLowerCase().includes(q));
            if (_priceDbSort === 'murah') entries.sort((a, b) => (Number(a.p.modalAwal) || 0) - (Number(b.p.modalAwal) || 0));
            else if (_priceDbSort === 'mahal') entries.sort((a, b) => (Number(b.p.modalAwal) || 0) - (Number(a.p.modalAwal) || 0));
            else entries.sort((a, b) => String(a.p.nama || '').localeCompare(String(b.p.nama || '')));
            const cnt = document.getElementById('pdb-count');
            if (cnt) cnt.innerText = 'Menampilkan ' + entries.length + ' dari ' + db.length + ' item';
            listEl.innerHTML = entries.map(({ p, i }) => `
                <div class="tht-db-row p-2 rounded-lg border border-slate-200 bg-slate-50/70">
                    <input type="text" value="${escapeHtmlText(p.nama)}" onchange="updatePriceDbRow(${i}, 'nama', this.value)" class="px-2 py-1.5 rounded-lg border border-slate-300 text-xs font-semibold bg-white min-w-0" placeholder="Uraian">
                    <input type="text" value="${escapeHtmlText(p.satuan)}" onchange="updatePriceDbRow(${i}, 'satuan', this.value)" class="db-sat px-2 py-1.5 rounded-lg border border-slate-300 text-xs font-semibold bg-white text-center" placeholder="Satuan">
                    <span class="flex items-center gap-1 min-w-0">
                        <input type="number" value="${Number(p.modalAwal) || 0}" min="0" step="100" onchange="updatePriceDbRow(${i}, 'modalAwal', Number(this.value))" class="w-full px-2 py-1.5 rounded-lg border border-amber-300 text-xs font-mono font-bold bg-white text-right min-w-0" placeholder="Modal">
                    </span>
                    <span class="flex items-center gap-1">
                        <button type="button" onclick="usePriceDbRow(${i})" title="Pakai harga ini di form RAB" class="btn btn-xs btn-success justify-center"><i class="fa-solid fa-download"></i></button>
                        <button type="button" onclick="removePriceDbRow(${i})" title="Hapus item" class="btn btn-xs btn-danger justify-center"><i class="fa-solid fa-trash-can"></i></button>
                    </span>
                </div>`).join('') || '<p class="text-xs text-slate-400 text-center py-6">Tidak ada item yang cocok. Klik Tambah Item untuk membuat baru.</p>';
        }''')

rep('''        function updatePriceDbRow(i, field, val) {
            const db = getPriceDb();
            if (!db[i]) return;
            db[i][field] = field === 'modalAwal' ? Math.max(0, Number(val) || 0) : val;
            savePriceDbToState(db);
        }''',
    '''        function updatePriceDbRow(i, field, val) {
            const db = getPriceDb();
            if (!db[i]) return;
            db[i][field] = field === 'modalAwal' ? Math.max(0, Number(val) || 0) : val;
            savePriceDbToState(db);
            if (field === 'nama') {
                const q = String(val || '').trim().toLowerCase();
                if (q && db.some((p, idx) => idx !== i && String(p.nama || '').trim().toLowerCase() === q)) {
                    showToast('Nama item sudah ada di database (duplikat).', 'error');
                }
            }
            const cnt = document.getElementById('pdb-count');
            if (cnt) cnt.innerText = 'Menampilkan ' + document.querySelectorAll('#pdb-list .tht-db-row').length + ' dari ' + db.length + ' item';
        }

        function usePriceDbRow(i) {
            const p = getPriceDb()[i];
            if (!p) return;
            const namaEl = document.getElementById('rab-form-nama');
            if (namaEl) {
                namaEl.value = p.nama;
                _rabFormSuggestFromDb();
                showToast('Item dipakai di form RAB: ' + p.nama, 'success');
            } else {
                showToast(p.nama + ' — ' + formatRupiah(p.modalAwal), 'info');
            }
        }''')

rep('''        function removePriceDbRow(i) {
            const db = getPriceDb().filter((_, idx) => idx !== i);
            savePriceDbToState(db);
            openPriceDbModal();
        }''',
    '''        function removePriceDbRow(i) {
            const p = getPriceDb()[i];
            if (!p) return;
            openConfirmModal('Hapus Item Database', `<p>Hapus item <strong>${escapeHtmlText(p.nama)}</strong> (${formatRupiah(p.modalAwal)}) dari database harga?</p>`, () => {
                const db = getPriceDb().filter((_, idx) => idx !== i);
                savePriceDbToState(db);
                showToast('Item database dihapus', 'info');
                setTimeout(openPriceDbModal, 0);
            });
        }''')

rep('''        function addPriceDbRow() {
            const db = getPriceDb();
            db.push({ nama: 'Item Baru', satuan: 'Unit', modalAwal: 0 });
            savePriceDbToState(db);
            openPriceDbModal();
        }''',
    '''        function addPriceDbRow() {
            const db = getPriceDb();
            db.push({ nama: 'Item Baru', satuan: 'Unit', modalAwal: 0 });
            savePriceDbToState(db);
            _priceDbQuery = '';
            openPriceDbModal();
            showToast('Item baru ditambahkan — ubah nama, satuan, dan harga modalnya.', 'info');
        }''')

# ---------------------------------------------------------------- JS baru (r4 kop editor, r5 toggle, r6 nomor, r7 TTD)
NEW_JS = r'''
        // =====================================================================
        // REVISI v1.2.0: GANTI KOP, TOGGLE INVOICE/FAKTUR, NOMOR ANTI-DUPLIKAT, TTD GAMBAR
        // =====================================================================
        const KOP_DEFAULT = {
            nama: 'CV. TRI HASTA TUNGGALINDO',
            tagline: 'KONTRAKTOR MEP, PERDAGANGAN UMUM, INSTALATIR LISTRIK & AUTOMATION',
            alamat: 'Jl. Danau Toba No. 29, Desa Lelateng, Kec. Negara, Kab. Jembrana, Bali 82214',
            kontak: 'Telp/WA 0812-3645-4525 / +62 818-0558-0462 • Email cv.trihastatunggalindo@gmail.com',
            logoDataUrl: '',
            logoSize: 116
        };

        function kopNamaDokumen() {
            const k = (appState.kop && String(appState.kop.nama || '').trim()) || KOP_DEFAULT.nama;
            return k;
        }

        function applyKop() {
            appState.kop = Object.assign({}, KOP_DEFAULT, appState.kop || {});
            const k = appState.kop;
            document.querySelectorAll('.kop-nama').forEach(el => { el.innerText = k.nama || ''; });
            document.querySelectorAll('.kop-tagline').forEach(el => { el.innerText = k.tagline || ''; });
            document.querySelectorAll('.kop-addr-1').forEach(el => { el.innerText = k.alamat || ''; });
            document.querySelectorAll('.kop-addr-2').forEach(el => { el.innerText = k.kontak || ''; });
            document.querySelectorAll('.kop-logo-img').forEach(img => {
                if (k.logoDataUrl) img.src = k.logoDataUrl;
                else img.src = 'assets/logo-tri-hasta.png';
            });
            const size = Math.max(56, Math.min(240, Number(k.logoSize) || 116));
            document.querySelectorAll('.kop-official-logo').forEach(el => { el.style.width = size + 'px'; });
        }

        function openKopModal() {
            applyKop();
            const k = appState.kop;
            document.getElementById('modal-title').innerText = 'Ganti Kop Surat';
            document.getElementById('modal-body').innerHTML = `
                <div class="space-y-3 text-xs">
                    <p class="text-slate-500">Kop ini tampil di RAB, Invoice, dan Faktur Pajak. Kosongkan nama bila ingin tanpa kop teks.</p>
                    <div><label class="block font-bold text-slate-600 mb-1">Nama perusahaan / instansi</label>
                    <input type="text" id="kop-in-nama" value="${escapeHtmlText(k.nama)}" class="w-full px-2.5 py-2 rounded-lg border border-slate-300 font-extrabold bg-white"></div>
                    <div><label class="block font-bold text-slate-600 mb-1">Tagline / bidang usaha</label>
                    <input type="text" id="kop-in-tagline" value="${escapeHtmlText(k.tagline)}" class="w-full px-2.5 py-2 rounded-lg border border-slate-300 font-semibold bg-white"></div>
                    <div><label class="block font-bold text-slate-600 mb-1">Alamat</label>
                    <textarea id="kop-in-alamat" rows="2" class="w-full px-2.5 py-2 rounded-lg border border-slate-300 font-semibold bg-white">${escapeHtmlText(k.alamat)}</textarea></div>
                    <div><label class="block font-bold text-slate-600 mb-1">Kontak (telepon/WA & email)</label>
                    <input type="text" id="kop-in-kontak" value="${escapeHtmlText(k.kontak)}" class="w-full px-2.5 py-2 rounded-lg border border-slate-300 font-semibold bg-white"></div>
                    <div><label class="block font-bold text-slate-600 mb-1">Ukuran logo kop: <span id="kop-size-label">${Number(k.logoSize) || 116}px</span></label>
                    <input type="range" id="kop-in-size" min="56" max="240" step="2" value="${Number(k.logoSize) || 116}" oninput="document.getElementById('kop-size-label').innerText = this.value + 'px';" class="w-full"></div>
                    <div class="flex items-center gap-3 p-3 rounded-xl border border-slate-200 bg-slate-50">
                        <img id="kop-logo-preview" src="${k.logoDataUrl || 'assets/logo-tri-hasta.png'}" alt="Logo kop" class="h-16 w-auto object-contain bg-white rounded-lg border border-slate-200 p-1">
                        <div class="space-y-1.5">
                            <label class="btn btn-sm btn-secondary cursor-pointer"><i class="fa-solid fa-image"></i> Upload Logo<input type="file" accept="image/*" class="hidden" onchange="handleKopLogoFile(this)"></label>
                            <button type="button" onclick="resetKopLogo()" class="btn btn-sm btn-secondary"><i class="fa-solid fa-eraser"></i> Logo Bawaan</button>
                        </div>
                    </div>
                </div>`;
            document.getElementById('modal-footer').innerHTML = `
                <button type="button" onclick="resetKopDefault()" class="btn btn-sm btn-secondary mr-auto">Reset Kop Bawaan</button>
                <button type="button" onclick="closeConfirmModal()" class="btn btn-sm btn-secondary">Batal</button>
                <button type="button" onclick="saveKopFromModal()" class="btn btn-sm btn-primary"><i class="fa-solid fa-floppy-disk"></i> Simpan Kop</button>`;
            document.getElementById('custom-modal').classList.remove('hidden');
        }

        function saveKopFromModal() {
            appState.kop = {
                nama: document.getElementById('kop-in-nama').value.trim(),
                tagline: document.getElementById('kop-in-tagline').value.trim(),
                alamat: document.getElementById('kop-in-alamat').value.trim(),
                kontak: document.getElementById('kop-in-kontak').value.trim(),
                logoDataUrl: (appState.kop && appState.kop.logoDataUrl) || '',
                logoSize: Number(document.getElementById('kop-in-size').value) || 116
            };
            saveAppState();
            applyKop();
            closeConfirmModal();
            showToast('Kop surat disimpan', 'success');
        }

        function resetKopLogo() {
            if (appState.kop) appState.kop.logoDataUrl = '';
            saveAppState();
            applyKop();
            const prev = document.getElementById('kop-logo-preview');
            if (prev) prev.src = 'assets/logo-tri-hasta.png';
            showToast('Logo kop dikembalikan ke bawaan', 'info');
        }

        function resetKopDefault() {
            openConfirmModal('Reset Kop', '<p>Kembalikan kop surat ke kop bawaan? Logo & teks kustom akan dibuang.</p>', () => {
                appState.kop = JSON.parse(JSON.stringify(KOP_DEFAULT));
                saveAppState();
                applyKop();
                showToast('Kop dikembalikan ke bawaan', 'info');
                setTimeout(openKopModal, 0);
            });
        }

        function _compressImageFile(file, maxW, cb) {
            const url = URL.createObjectURL(file);
            const img = new Image();
            img.onload = () => {
                try {
                    const scale = Math.min(1, maxW / Math.max(1, img.naturalWidth));
                    const w = Math.max(1, Math.round(img.naturalWidth * scale));
                    const h = Math.max(1, Math.round(img.naturalHeight * scale));
                    const canvas = document.createElement('canvas');
                    canvas.width = w; canvas.height = h;
                    canvas.getContext('2d').drawImage(img, 0, 0, w, h);
                    cb(canvas.toDataURL('image/png'));
                } finally {
                    URL.revokeObjectURL(url);
                }
            };
            img.onerror = () => { URL.revokeObjectURL(url); showToast('Gagal membaca file gambar', 'error'); };
            img.src = url;
        }

        function handleKopLogoFile(input) {
            const file = input.files && input.files[0];
            input.value = '';
            if (!file) return;
            _compressImageFile(file, 512, (dataUrl) => {
                if (!appState.kop) appState.kop = Object.assign({}, KOP_DEFAULT);
                appState.kop.logoDataUrl = dataUrl;
                saveAppState();
                applyKop();
                const prev = document.getElementById('kop-logo-preview');
                if (prev) prev.src = dataUrl;
                showToast('Logo kop berhasil diganti (klik Simpan Kop untuk menyimpan teks)', 'success');
            });
        }

        // ---- Toggle Invoice / Faktur (default Invoice) ----
        function showInvoiceDoc(mode) {
            const isFaktur = mode === 'faktur';
            appState.uiDokumen = isFaktur ? 'faktur' : 'invoice';
            const invWrap = document.getElementById('invoice-wrapper');
            const fpWrap = document.getElementById('faktur-pajak-wrapper');
            if (invWrap) invWrap.classList.toggle('hidden', isFaktur);
            if (fpWrap) fpWrap.classList.toggle('hidden', !isFaktur);
            const bInv = document.getElementById('btn-show-invoice');
            const bFp = document.getElementById('btn-show-faktur');
            if (bInv) bInv.className = 'btn btn-sm whitespace-nowrap ' + (!isFaktur ? 'btn-primary' : 'btn-secondary');
            if (bFp) bFp.className = 'btn btn-sm whitespace-nowrap ' + (isFaktur ? 'btn-success' : 'btn-secondary');
            saveAppState();
            if (isFaktur) renderInvoiceAndFaktur();
        }

        // ---- Tanda tangan gambar ----
        function applySignImages() {
            if (!appState.signImages) appState.signImages = { rab: '', invoice: '', faktur: '' };
            const map = { rab: 'rab-sign-img', invoice: 'inv-sign-img', faktur: 'fp-sign-img' };
            Object.keys(map).forEach(target => {
                const img = document.getElementById(map[target]);
                if (!img) return;
                const src = appState.signImages[target] || '';
                if (src) { img.src = src; img.classList.remove('hidden'); }
                else { img.removeAttribute('src'); img.classList.add('hidden'); }
            });
        }

        function handleSignFile(input, target) {
            const file = input.files && input.files[0];
            input.value = '';
            if (!file) return;
            _compressImageFile(file, 480, (dataUrl) => {
                if (!appState.signImages) appState.signImages = { rab: '', invoice: '', faktur: '' };
                appState.signImages[target] = dataUrl;
                saveAppState();
                applySignImages();
                showToast('Tanda tangan gambar berhasil ditambahkan', 'success');
            });
        }

        function clearSignImage(target) {
            if (!appState.signImages) appState.signImages = { rab: '', invoice: '', faktur: '' };
            appState.signImages[target] = '';
            saveAppState();
            applySignImages();
            showToast('Tanda tangan dihapus', 'info');
        }

        // ---- Database nomor dokumen (anti duplikat) ----
        let _lastDupWarn = '';

        function _monthRoman(m) {
            return ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII'][Math.min(11, Math.max(0, (Number(m) || 1) - 1))];
        }

        function _ensureNumberRegistry() {
            if (!appState.numberRegistry || typeof appState.numberRegistry !== 'object') {
                appState.numberRegistry = JSON.parse(JSON.stringify(defaultState.numberRegistry));
                return appState.numberRegistry;
            }
            const defs = defaultState.numberRegistry;
            Object.keys(defs).forEach(kind => {
                const cur = appState.numberRegistry[kind];
                if (!cur || typeof cur !== 'object') { appState.numberRegistry[kind] = JSON.parse(JSON.stringify(defs[kind])); return; }
                if (typeof cur.pattern !== 'string' || !cur.pattern) cur.pattern = defs[kind].pattern;
                if (!Number.isFinite(Number(cur.next))) cur.next = defs[kind].next;
                if (!Array.isArray(cur.used)) cur.used = [];
            });
            return appState.numberRegistry;
        }

        function _formatDocNumber(kind, seq) {
            ensureInvoiceData();
            const reg = _ensureNumberRegistry()[kind];
            const now = new Date();
            let out = String(reg.pattern || '{seq}');
            const kode = (appState.invoiceData && appState.invoiceData.kodeFaktur) || '010';
            out = out.replace(/\{seq:(\d+)\}/g, (_, n) => String(seq).padStart(Math.max(1, parseInt(n, 10) || 0), '0'));
            out = out.replace(/\{seq\}/g, String(seq));
            out = out.replace(/\{bulan:ROM\}/g, _monthRoman(now.getMonth() + 1));
            out = out.replace(/\{bulan:NUM\}/g, String(now.getMonth() + 1).padStart(2, '0'));
            out = out.replace(/\{bulan\}/g, String(now.getMonth() + 1));
            out = out.replace(/\{tahun\}/g, String(now.getFullYear()));
            out = out.replace(/\{kode\}/g, String(kode));
            return out;
        }

        function nextDocumentNumber(kind) {
            const reg = _ensureNumberRegistry()[kind];
            let seq = Math.max(1, parseInt(reg.next, 10) || 1);
            let candidate = _formatDocNumber(kind, seq);
            let guard = 0;
            while (reg.used.some(u => u.n === candidate) && guard < 100000) {
                seq++;
                candidate = _formatDocNumber(kind, seq);
                guard++;
            }
            reg.next = seq + 1;
            reg.used.push({ n: candidate, at: new Date().toISOString() });
            saveAppState();
            return candidate;
        }

        function _noteDocumentNumber(kind, nomor) {
            const val = String(nomor || '').trim();
            if (!val) return;
            const reg = _ensureNumberRegistry()[kind];
            if (!reg) return;
            if (reg.used.some(u => u.n === val)) {
                if (_lastDupWarn !== kind + ':' + val) {
                    _lastDupWarn = kind + ':' + val;
                    showToast('Nomor ' + kind.toUpperCase() + ' "' + val + '" sudah pernah tercatat (cegah duplikat: pakai tombol nomor berikutnya).', 'error');
                }
                return;
            }
            reg.used.push({ n: val, at: new Date().toISOString() });
        }

        function applyNextNumber(kind) {
            const nomor = nextDocumentNumber(kind);
            if (kind === 'rab') {
                const el = document.getElementById('rab-meta-nomor');
                if (el) el.value = nomor;
                saveRabMeta();
                showToast('Nomor RAB berikutnya: ' + nomor, 'success');
            } else if (kind === 'invoice') {
                const el = document.getElementById('inv-no');
                if (el) el.value = nomor;
                saveAndRenderInvoice();
                showToast('Nomor Invoice berikutnya: ' + nomor, 'success');
            } else if (kind === 'faktur') {
                const el = document.getElementById('fp-nsfp');
                if (el) el.value = nomor;
                saveAndRenderInvoice();
                showToast('NSFP berikutnya: ' + nomor, 'success');
            }
        }

'''
rep('''        // =====================================================================
        // INITIALIZATION
        // =====================================================================''',
    NEW_JS + '''        // =====================================================================
        // INITIALIZATION
        // =====================================================================''')

# init: terapkan kop, TTD, registry nomor, posisi toggle awal
rep('''            renderProjects();
            refreshPriceDatalist();
        });''',
    '''            renderProjects();
            refreshPriceDatalist();
            _ensureNumberRegistry();
            applyKop();
            applySignImages();
            showInvoiceDoc(appState.uiDokumen === 'faktur' ? 'faktur' : 'invoice');
        });''')

# restore backup: terapkan ulang kop/TTD/toggle
rep('renderChecklist(); renderProjects(); refreshPriceDatalist();',
    '''renderChecklist(); renderProjects(); refreshPriceDatalist();
                    _ensureNumberRegistry(); applyKop(); applySignImages();
                    showInvoiceDoc(appState.uiDokumen === 'faktur' ? 'faktur' : 'invoice');''')

# ---------------------------------------------------------------- CSS: r8 grid meta, r9 header tengah, r7 TTD, print col modal
EXTRA_CSS = '''
        /* ===== REVISI v1.2.0: grid meta rata, header tabel tengah, TTD, export bersih ===== */
        .rab-table thead th { text-align: center !important; }
        .tht-meta-row { display: grid; grid-template-columns: 8.75rem 0.85rem minmax(0, 1fr); align-items: center; gap: 0.15rem 0.35rem; }
        .tht-meta-label { font-weight: 700; color: #475569; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
        .tht-meta-colon { font-weight: 700; color: #475569; }
        @media (min-width: 640px) { .tht-meta-row { grid-template-columns: 9.25rem 0.85rem minmax(0, 1fr); } }
        .sign-img { max-height: 100%; max-width: 230px; object-fit: contain; display: block; margin: 0 auto; }
        @media print {
            .rab-table thead th { text-align: center !important; }
            .rab-table col.internal-only { display: none !important; }
            .tht-meta-row { display: grid !important; grid-template-columns: 9.25rem 0.85rem minmax(0, 1fr) !important; }
        }
'''
rep('</style>', EXTRA_CSS + '</style>', 1)

# ---------------------------------------------------------------- line edits: r1 hapus tombol CSV-"Excel", tambah tombol Kop/TTD di toolbar RAB
lines = t.split('\n')
def find_line(pred, start=0):
    for i in range(start, len(lines)):
        if pred(lines[i]):
            return i
    raise AssertionError('line not found')

# hapus blok tombol exportRabToCsv (label "Ekspor Excel") di toolbar RAB
i = find_line(lambda l: 'onclick="exportRabToCsv()"' in l and 'thtApi' not in l)
j = i
while '</button>' not in lines[j] and j - i < 4:
    j += 1
assert '</button>' in lines[j], lines[i:j+1]
del lines[i:j+1]

# sisipkan tombol Ganti Kop + TTD setelah tombol Database Harga di toolbar RAB
i = find_line(lambda l: 'onclick="openPriceDbModal()"' in l)
j = i
while '</button>' not in lines[j] and j - i < 4:
    j += 1
assert '</button>' in lines[j], lines[i:j+1]
ins = [
    '                        <button type="button" onclick="openKopModal()" class="btn btn-sm btn-secondary whitespace-nowrap">',
    '                            <i class="fa-solid fa-building-columns"></i> Ganti Kop',
    '                        </button>',
    '                        <button type="button" onclick="document.getElementById(\'ttd-rab-file\').click()" class="btn btn-sm btn-secondary whitespace-nowrap">',
    '                            <i class="fa-solid fa-pen-nib"></i> TTD Gambar',
    '                        </button>',
    '                        <button type="button" onclick="clearSignImage(\'rab\')" class="btn btn-sm btn-secondary whitespace-nowrap">',
    '                            <i class="fa-solid fa-eraser"></i> Hapus TTD',
    '                        </button>',
]
lines[j+1:j+1] = ins
t = '\n'.join(lines)

open(P, 'w', encoding='utf-8', newline='').write(t) if False else open(P, 'wb').write(t.encode('utf-8'))
print('patched OK bytes:', len(t.encode('utf-8')), 'crlf_before:', had_crlf)
