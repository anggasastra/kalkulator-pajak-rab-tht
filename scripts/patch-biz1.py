# Patch v1.3.0: fitur bisnis (rekap pembayaran/piutang, surat penawaran, rekap pajak
# bulanan detail, HOK per proyek, BAST otomatis, foto dokumentasi progres,
# stok material + harga beli terakhir, mirror database + backup otomatis),
# tombol Simpan RAB (auto-update database harga; export PDF/Excel/Cetak otomatis
# ikut menyimpan sebagai draft), dan refaktor layout meta RAB agar tidak menumpuk.
# LF-only, assert anchor count == 1.
import pathlib

P = pathlib.Path('www/index.html')
raw = P.read_bytes().decode('utf-8')
txt = raw.replace('\r\n', '\n')
assert '\r' not in txt, 'CR tersisa setelah normalisasi'

def rep(old, new, label):
    global txt
    c = txt.count(old)
    assert c == 1, (label, c)
    txt = txt.replace(old, new, 1)

def rep_seg(start_marker, end_marker, new_block, label):
    """Replace text[start:end] (end excluded) with new_block."""
    global txt
    assert txt.count(start_marker) == 1, (label + ':start', txt.count(start_marker))
    assert txt.count(end_marker) == 1, (label + ':end', txt.count(end_marker))
    a = txt.index(start_marker)
    b = txt.index(end_marker)
    assert a < b, label
    txt = txt[:a] + new_block + txt[b:]

# ---------------------------------------------------------------- CSS
CSS = '''
        /* ===== v1.3.0: refaktor meta RAB (baris penuh, tidak menumpuk) + fitur bisnis ===== */
        .tht-meta-panel { box-shadow: inset 0 1px 0 #ffffff; }
        .tht-meta-full-row { display: grid; grid-template-columns: 10.75rem 0.8rem minmax(0, 1fr); align-items: center; gap: 0.15rem 0.4rem; padding: 0.42rem 0; border-bottom: 1px solid #e2e8f0; }
        .tht-meta-full-row.last { border-bottom: 0; padding-bottom: 0.1rem; }
        .tht-meta-full-row input { line-height: 1.5; }
        .tht-meta-subgrid { display: grid; grid-template-columns: 1.3fr 0.85fr 1.45fr; gap: 0.65rem; margin-top: 0.7rem; }
        @media (max-width: 767px) { .tht-meta-subgrid { grid-template-columns: 1fr; } }
        @media (max-width: 480px) { .tht-meta-full-row { grid-template-columns: 7.5rem 0.7rem minmax(0, 1fr); } }
        .tht-meta-card { background: #ffffff; border: 1px solid #e2e8f0; border-radius: 0.75rem; padding: 0.5rem 0.65rem; min-width: 0; }
        .tht-meta-card .tht-meta-label { display: block; margin-bottom: 0.12rem; }
        @media print {
            .tht-meta-full-row { display: grid !important; grid-template-columns: 10.75rem 0.8rem minmax(0, 1fr) !important; border-bottom-color: #cbd5e1 !important; }
            .tht-meta-subgrid { display: grid !important; grid-template-columns: 1.3fr 0.85fr 1.45fr !important; }
        }
        /* Dokumen bisnis (Penawaran, BAST, Foto) */
        .doc-sheet { color: #0f172a; font-size: 11pt; line-height: 1.55; }
        .doc-sheet table { width: 100%; border-collapse: collapse; }
        .doc-sheet th, .doc-sheet td { border: 1px solid #94a3b8; padding: 5px 7px; vertical-align: top; }
        .doc-sheet th { background: #ffffff; text-align: center; }
        .doc-sign-slot { height: 64px; display: flex; align-items: flex-end; justify-content: center; }
        #foto-print-sheet .foto-print-card { break-inside: avoid; border: 1px solid #94a3b8; padding: 8px; margin-bottom: 10px; }
        #foto-print-sheet img.foto-print-img { width: 100%; height: 180px; object-fit: contain; background: #ffffff; display: block; }
        @media print {
            body.print-invoice-only #view-business, body.print-faktur-only #view-business { display: none !important; }
            body.print-penawaran-only #view-tax, body.print-penawaran-only #view-rab, body.print-penawaran-only #view-invoice,
            body.print-penawaran-only #view-tools, body.print-penawaran-only #view-projects, body.print-penawaran-only #view-business,
            body.print-penawaran-only #bast-sheet, body.print-penawaran-only #foto-print-sheet { display: none !important; }
            body.print-bast-only #view-tax, body.print-bast-only #view-rab, body.print-bast-only #view-invoice,
            body.print-bast-only #view-tools, body.print-bast-only #view-projects, body.print-bast-only #view-business,
            body.print-bast-only #penawaran-sheet, body.print-bast-only #foto-print-sheet { display: none !important; }
            body.print-foto-only main > * { display: none !important; }
            body.print-foto-only #foto-print-sheet { display: block !important; }
            body.print-penawaran-only #penawaran-sheet, body.print-bast-only #bast-sheet { display: block !important; }
            #penawaran-sheet, #bast-sheet, #foto-print-sheet { box-shadow: none !important; border: none !important; padding: 0 !important; margin: 0 !important; width: 100% !important; }
        }
        .biz-scroll-x { overflow-x: auto; -webkit-overflow-scrolling: touch; }
        .biz-scroll-x table { min-width: 640px; }
        @media print { .biz-scroll-x { overflow: visible; } .biz-scroll-x table { min-width: 0; } }
'''
rep('</style>', CSS + '</style>', 'css-append')

# ---------------------------------------------------------------- Header version + nav
rep('<span>v1.2.0</span>', '<span>v1.3.0</span>', 'header-version')

BIZ_NAV = '''                    <button type="button" onclick="switchTab('business')" id="nav-btn-business" class="nav-tab-btn flex items-center justify-center sm:justify-start gap-1.5 sm:gap-2 px-2.5 sm:px-4 py-2 sm:py-3 rounded-lg sm:rounded-none text-[11px] sm:text-xs font-semibold border border-slate-800 sm:border-0 sm:border-b-2 sm:border-transparent text-slate-300 sm:text-slate-400 bg-industrial-950/50 sm:bg-transparent hover:text-white hover:border-slate-300 transition-all">
                        <i class="fa-solid fa-hand-holding-dollar text-xs shrink-0"></i>
                        <span class="truncate">Bisnis & Proyek</span>
                    </button>
'''
rep('''                    <button type="button" onclick="switchTab('tools')"''',
    BIZ_NAV + '''                    <button type="button" onclick="switchTab('tools')"''', 'nav-business')

# ---------------------------------------------------------------- RAB toolbar: Simpan + Penawaran + BAST; Cetak ikut simpan
RAB_BTNS = '''                        <button type="button" onclick="saveRabDraftBtn()" class="btn btn-sm btn-primary whitespace-nowrap">
                            <i class="fa-solid fa-floppy-disk"></i> Simpan RAB (Draft)
                        </button>
                        <button type="button" onclick="printBusinessDoc('penawaran')" class="btn btn-sm btn-secondary whitespace-nowrap">
                            <i class="fa-solid fa-file-contract"></i> Surat Penawaran (PDF)
                        </button>
                        <button type="button" onclick="printBusinessDoc('bast')" class="btn btn-sm btn-secondary whitespace-nowrap">
                            <i class="fa-solid fa-clipboard-check"></i> BAST (PDF)
                        </button>
'''
rep('''                        <button type="button" onclick="exportRabToExcel()" class="btn btn-sm btn-success whitespace-nowrap">''',
    RAB_BTNS + '''                        <button type="button" onclick="exportRabToExcel()" class="btn btn-sm btn-success whitespace-nowrap">''',
    'rab-toolbar-btns')

rep('''<button type="button" onclick="window.print()" class="btn btn-sm btn-secondary whitespace-nowrap">
                            <i class="fa-solid fa-print"></i> Cetak RAB
                        </button>''',
    '''<button type="button" onclick="printRabWithSave()" class="btn btn-sm btn-secondary whitespace-nowrap">
                            <i class="fa-solid fa-print"></i> Cetak RAB
                        </button>''', 'print-rab-save')

# ---------------------------------------------------------------- Kartu daftar draft RAB (di atas lembar dokumen)
DRAFT_CARD = '''
            <!-- ===== DAFTAR RAB TERSIMPAN (DRAFT) v1.3.0, tidak tercetak ===== -->
            <div class="bg-white rounded-2xl p-4 sm:p-5 border border-slate-200 shadow-xs space-y-3 no-print">
                <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
                    <div>
                        <h3 class="font-extrabold text-sm text-slate-900">RAB Tersimpan (Draft)</h3>
                        <p class="text-[11px] text-slate-500 mt-0.5">Tombol <strong>Simpan RAB</strong> menyimpan versi ini. Export Excel/PDF/Cetak juga otomatis menyimpan. Setiap simpan memperbarui Database Harga dari harga modal tiap item.</p>
                    </div>
                    <button type="button" onclick="saveRabDraftBtn()" class="btn btn-sm btn-primary shrink-0 whitespace-nowrap self-start sm:self-auto"><i class="fa-solid fa-floppy-disk"></i> Simpan RAB Sekarang</button>
                </div>
                <div id="rab-drafts-list" class="space-y-2 text-xs"><p class="text-slate-400">Belum ada draft RAB tersimpan.</p></div>
            </div>
'''
rep('''            <!-- =============================================================== -->
            <!-- OFFICIAL RAB DOCUMENT SHEET WITH CORPORATE LETTERHEAD (KOP)     -->''',
    DRAFT_CARD + '''
            <!-- =============================================================== -->
            <!-- OFFICIAL RAB DOCUMENT SHEET WITH CORPORATE LETTERHEAD (KOP)     -->''',
    'rab-drafts-card')

# ---------------------------------------------------------------- Refaktor meta RAB (segment replace)
META_NEW = '''<div class="tht-meta-panel text-xs bg-slate-50/80 p-3.5 sm:p-4 rounded-xl border border-slate-200">
                        <p class="text-[10px] font-extrabold uppercase tracking-widest text-slate-400 mb-1">Data Proyek</p>
                        <div class="tht-meta-full-row">
                            <span class="tht-meta-label">Nama Pekerjaan<span class="tht-meta-colon">:</span></span>
                            <span></span>
                            <input type="text" id="rab-meta-proyek" value="Pengadaan &amp; Instalasi Sistem CCTV dan Panel SDP" onchange="saveRabMeta()" class="min-w-0 w-full font-bold text-slate-900 border-b border-slate-300 focus:border-amber-500 px-1 py-1 bg-transparent">
                        </div>
                        <div class="tht-meta-full-row">
                            <span class="tht-meta-label">Instansi / Klien<span class="tht-meta-colon">:</span></span>
                            <span></span>
                            <input type="text" id="rab-meta-klien" value="Dinas Pendidikan Kepemudaan dan Olahraga" onchange="saveRabMeta()" class="min-w-0 w-full font-semibold text-slate-800 border-b border-slate-300 focus:border-amber-500 px-1 py-1 bg-transparent">
                        </div>
                        <div class="tht-meta-full-row last">
                            <span class="tht-meta-label">Lokasi Proyek<span class="tht-meta-colon">:</span></span>
                            <span></span>
                            <input type="text" id="rab-meta-lokasi" value="Kabupaten Jembrana, Bali" onchange="saveRabMeta()" class="min-w-0 w-full text-slate-800 border-b border-slate-300 focus:border-amber-500 px-1 py-1 bg-transparent">
                        </div>
                        <div class="tht-meta-subgrid">
                            <div class="tht-meta-card">
                                <span class="tht-meta-label">Nomor RAB<span class="tht-meta-colon">:</span></span>
                                <span class="flex items-center gap-1 min-w-0">
                                    <input type="text" id="rab-meta-nomor" value="014/RAB-THT/XII/2026" onchange="saveRabMeta()" class="flex-1 min-w-0 w-full font-mono font-bold text-slate-900 border-b border-slate-300 focus:border-amber-500 px-1 py-0.5 bg-transparent">
                                    <button type="button" onclick="applyNextNumber('rab')" title="Pakai nomor RAB berikutnya (anti duplikat)" class="btn btn-xs btn-secondary shrink-0 no-print"><i class="fa-solid fa-forward-step"></i></button>
                                </span>
                            </div>
                            <div class="tht-meta-card">
                                <span class="tht-meta-label">Tanggal<span class="tht-meta-colon">:</span></span>
                                <input type="text" id="rab-meta-tanggal" value="15 Desember 2026" onchange="saveRabMeta()" class="min-w-0 w-full text-slate-800 border-b border-slate-300 focus:border-amber-500 px-1 py-0.5 bg-transparent">
                            </div>
                            <div class="tht-meta-card">
                                <span class="tht-meta-label">Keterangan Harga<span class="tht-meta-colon">:</span></span>
                                <span class="font-semibold text-emerald-700 leading-snug block">Sudah Termasuk PPN &amp; PPh (All-In)</span>
                            </div>
                        </div>
                    </div>
                </div>

                '''
rep_seg('<div class="grid grid-cols-1 md:grid-cols-2 gap-3.5 sm:gap-4 text-xs bg-slate-50/80 p-3.5 sm:p-4 rounded-xl border border-slate-200">',
        '<!-- Tabel Item RAB -->', META_NEW, 'meta-refactor')

# ---------------------------------------------------------------- Section Bisnis + lembar dokumen (sebelum </main>)
KOP_BLOCK = '''<div class="kop-official mb-3">
                    <div class="kop-official-row">
                        <div class="kop-official-logo"><img class="kop-logo-img" src="assets/logo-tri-hasta.png" alt="Logo perusahaan"></div>
                        <div class="kop-official-text">
                            <div class="kop-official-name kop-nama">CV. TRI HASTA TUNGGALINDO</div>
                            <div class="kop-official-tag kop-tagline">KONTRAKTOR MEP, PERDAGANGAN UMUM, INSTALATIR LISTRIK &amp; AUTOMATION</div>
                            <div class="kop-official-addr kop-addr-1">Jl. Danau Toba No. 29, Desa Lelateng, Kec. Negara, Kab. Jembrana, Bali 82214</div>
                            <div class="kop-official-addr kop-addr-2">Telp/WA 0812-3645-4525 / +62 818-0558-0462 &bull; Email cv.trihastatunggalindo@gmail.com</div>
                        </div>
                    </div>
                </div>'''

INP = 'w-full px-3 py-2 rounded-xl border border-slate-300 font-semibold text-xs text-slate-900 bg-white'
LBL = 'block text-[11px] font-bold text-slate-600 mb-1'
SEL = 'w-full px-3 py-2 rounded-xl border border-slate-300 font-bold text-xs text-slate-800 bg-white h-[38px]'

BUSINESS_HTML = '''
        <!-- ===================================================================== -->
        <!-- TAB: BISNIS & PROYEK v1.3.0 (Pembayaran/Piutang, HOK, Stok, Foto, Pajak, Dokumen, Backup) -->
        <!-- ===================================================================== -->
        <section id="view-business" class="tab-view hidden space-y-5 sm:space-y-6">

            <div class="bg-white rounded-2xl p-4 sm:p-5 border border-slate-200 shadow-xs">
                <h2 class="text-base sm:text-xl font-extrabold text-slate-900">Bisnis &amp; Proyek</h2>
                <p class="text-xs text-slate-500 mt-0.5 leading-relaxed">Rekap pembayaran/piutang, HOK per proyek, stok material, foto progres, rekap pajak bulanan, dokumen penawaran &amp; BAST, serta mirror/backup otomatis. Semua tersimpan lokal (dan di-mirror ke folder data aplikasi di Electron).</p>
            </div>

            <!-- 1. REKAP PEMBAYARAN & PIUTANG -->
            <div class="bg-white rounded-2xl p-4 sm:p-5 border border-slate-200 shadow-xs space-y-4">
                <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
                    <div>
                        <h3 class="font-extrabold text-sm text-slate-900"><i class="fa-solid fa-hand-holding-dollar text-emerald-600"></i> Rekap Pembayaran &amp; Piutang</h3>
                        <p class="text-[11px] text-slate-500 mt-0.5">Catat uang masuk per proyek; sisa piutang = nilai proyek &minus; total terbayar.</p>
                    </div>
                    <input type="text" id="pay-search" oninput="renderPayments()" placeholder="Cari proyek/klien..." class="px-3 py-2 rounded-xl border border-slate-300 text-xs font-semibold bg-white w-full sm:w-56">
                </div>
                <div class="grid grid-cols-2 lg:grid-cols-4 gap-3 text-xs">
                    <div class="p-3 rounded-xl bg-slate-50 border border-slate-200"><span class="block text-slate-500 font-bold">Total Nilai Proyek</span><span id="pay-sum-nilai" class="font-mono font-extrabold text-slate-900">Rp 0</span></div>
                    <div class="p-3 rounded-xl bg-emerald-50 border border-emerald-100"><span class="block text-emerald-600 font-bold">Total Terbayar</span><span id="pay-sum-bayar" class="font-mono font-extrabold text-emerald-700">Rp 0</span></div>
                    <div class="p-3 rounded-xl bg-rose-50 border border-rose-100"><span class="block text-rose-600 font-bold">Sisa Piutang</span><span id="pay-sum-sisa" class="font-mono font-extrabold text-rose-700">Rp 0</span></div>
                    <div class="p-3 rounded-xl bg-blue-50 border border-blue-100"><span class="block text-blue-600 font-bold">Transaksi Masuk</span><span id="pay-sum-count" class="font-mono font-extrabold text-blue-700">0</span></div>
                </div>
                <div class="grid grid-cols-1 md:grid-cols-12 gap-3 items-end">
                    <div class="md:col-span-3"><label class="''' + LBL + '''" for="pay-proyek-select">Proyek (dari Rekap Proyek)</label><select id="pay-proyek-select" class="''' + SEL + '''"></select></div>
                    <div class="md:col-span-3"><label class="''' + LBL + '''" for="pay-proyek-manual">Atau Nama Proyek Manual</label><input type="text" id="pay-proyek-manual" placeholder="Nama pekerjaan" class="''' + INP + '''"></div>
                    <div class="md:col-span-2"><label class="''' + LBL + '''" for="pay-klien">Klien</label><input type="text" id="pay-klien" placeholder="Nama klien" class="''' + INP + '''"></div>
                    <div class="md:col-span-2"><label class="''' + LBL + '''" for="pay-tanggal">Tanggal Terima</label><input type="text" id="pay-tanggal" placeholder="15 Desember 2026" class="''' + INP + '''"></div>
                    <div class="md:col-span-2"><label class="''' + LBL + '''" for="pay-jumlah">Jumlah (Rp)</label><input type="number" id="pay-jumlah" min="0" step="1000" placeholder="0" class="w-full px-3 py-2 rounded-xl border border-emerald-300 font-mono font-bold text-xs text-slate-900 bg-white"></div>
                    <div class="md:col-span-2"><label class="''' + LBL + '''" for="pay-metode">Metode</label><select id="pay-metode" class="''' + SEL + '''"><option>Transfer</option><option>Tunai</option><option>Giro</option><option>Cek</option><option>Lainnya</option></select></div>
                    <div class="md:col-span-3"><label class="''' + LBL + '''" for="pay-ket">Keterangan (DP/Termin/Pelunasan...)</label><input type="text" id="pay-ket" placeholder="Termin 1" class="''' + INP + '''"></div>
                    <div class="md:col-span-2"><button type="button" onclick="addPaymentRecord()" class="btn btn-sm btn-success w-full"><i class="fa-solid fa-plus"></i> Catat Pembayaran</button></div>
                </div>
                <div id="pay-by-project" class="space-y-2 text-xs"></div>
                <div class="biz-scroll-x rounded-xl border border-slate-200">
                    <table class="rab-table text-left text-xs w-full">
                        <thead><tr class="uppercase tracking-wider"><th class="border-b border-slate-200 py-2.5 px-3">Tanggal</th><th class="border-b border-slate-200 py-2.5 px-3">Proyek / Klien</th><th class="border-b border-slate-200 py-2.5 px-3 text-right">Jumlah</th><th class="border-b border-slate-200 py-2.5 px-3">Metode / Keterangan</th><th class="border-b border-slate-200 py-2.5 px-3 text-center">Aksi</th></tr></thead>
                        <tbody id="pay-tbody" class="divide-y divide-slate-100"></tbody>
                    </table>
                </div>
                <p id="pay-empty" class="hidden text-center text-xs text-slate-400 py-4">Belum ada pembayaran tercatat.</p>
            </div>

            <!-- 2. HOK TUKANG/HELPER PER PROYEK -->
            <div class="bg-white rounded-2xl p-4 sm:p-5 border border-slate-200 shadow-xs space-y-4">
                <div>
                    <h3 class="font-extrabold text-sm text-slate-900"><i class="fa-solid fa-helmet-safety text-amber-600"></i> HOK Tukang/Helper per Proyek</h3>
                    <p class="text-[11px] text-slate-500 mt-0.5">Hari Orang Kerja: hari × upah per hari, dikelompokkan per proyek &amp; peran.</p>
                </div>
                <div class="grid grid-cols-1 md:grid-cols-12 gap-3 items-end">
                    <div class="md:col-span-3"><label class="''' + LBL + '''" for="hok-proyek-select">Proyek</label><select id="hok-proyek-select" class="''' + SEL + '''"></select></div>
                    <div class="md:col-span-2"><label class="''' + LBL + '''" for="hok-nama">Nama Pekerja</label><input type="text" id="hok-nama" placeholder="Nama tukang/helper" class="''' + INP + '''"></div>
                    <div class="md:col-span-2"><label class="''' + LBL + '''" for="hok-peran">Peran</label><select id="hok-peran" class="''' + SEL + '''"><option>Tukang</option><option>Helper</option><option>Mandor</option><option>Teknisi</option><option>Lainnya</option></select></div>
                    <div class="md:col-span-2"><label class="''' + LBL + '''" for="hok-tanggal">Tanggal</label><input type="text" id="hok-tanggal" placeholder="15 Desember 2026" class="''' + INP + '''"></div>
                    <div class="md:col-span-1"><label class="''' + LBL + '''" for="hok-hari">HOK (Hari)</label><input type="number" id="hok-hari" min="0" step="0.5" value="1" class="''' + INP + '''"></div>
                    <div class="md:col-span-2"><label class="''' + LBL + '''" for="hok-upah">Upah/Hari (Rp)</label><input type="number" id="hok-upah" min="0" step="1000" placeholder="150000" class="w-full px-3 py-2 rounded-xl border border-amber-300 font-mono font-bold text-xs text-slate-900 bg-white"></div>
                    <div class="md:col-span-2"><button type="button" onclick="addHokRecord()" class="btn btn-sm btn-amber w-full"><i class="fa-solid fa-plus"></i> Catat HOK</button></div>
                </div>
                <div class="grid grid-cols-2 lg:grid-cols-4 gap-3 text-xs">
                    <div class="p-3 rounded-xl bg-slate-50 border border-slate-200"><span class="block text-slate-500 font-bold">Total HOK</span><span id="hok-sum-hari" class="font-mono font-extrabold text-slate-900">0 hari</span></div>
                    <div class="p-3 rounded-xl bg-amber-50 border border-amber-100"><span class="block text-amber-700 font-bold">Total Upah</span><span id="hok-sum-upah" class="font-mono font-extrabold text-amber-800">Rp 0</span></div>
                    <div class="p-3 rounded-xl bg-blue-50 border border-blue-100"><span class="block text-blue-600 font-bold">Tukang</span><span id="hok-sum-tukang" class="font-mono font-extrabold text-blue-700">Rp 0</span></div>
                    <div class="p-3 rounded-xl bg-emerald-50 border border-emerald-100"><span class="block text-emerald-600 font-bold">Helper</span><span id="hok-sum-helper" class="font-mono font-extrabold text-emerald-700">Rp 0</span></div>
                </div>
                <div id="hok-summary" class="space-y-2 text-xs"></div>
                <div class="biz-scroll-x rounded-xl border border-slate-200">
                    <table class="rab-table text-left text-xs w-full">
                        <thead><tr class="uppercase tracking-wider"><th class="border-b border-slate-200 py-2.5 px-3">Tanggal</th><th class="border-b border-slate-200 py-2.5 px-3">Pekerja</th><th class="border-b border-slate-200 py-2.5 px-3">Proyek</th><th class="border-b border-slate-200 py-2.5 px-3 text-center">HOK</th><th class="border-b border-slate-200 py-2.5 px-3 text-right">Upah/Hari</th><th class="border-b border-slate-200 py-2.5 px-3 text-right">Total</th><th class="border-b border-slate-200 py-2.5 px-3 text-center">Aksi</th></tr></thead>
                        <tbody id="hok-tbody" class="divide-y divide-slate-100"></tbody>
                    </table>
                </div>
                <p id="hok-empty" class="hidden text-center text-xs text-slate-400 py-4">Belum ada HOK tercatat.</p>
            </div>

            <!-- 3. STOK MATERIAL + HARGA BELI TERAKHIR -->
            <div class="bg-white rounded-2xl p-4 sm:p-5 border border-slate-200 shadow-xs space-y-4">
                <div>
                    <h3 class="font-extrabold text-sm text-slate-900"><i class="fa-solid fa-boxes-stacked text-blue-600"></i> Stok Material + Harga Beli Terakhir</h3>
                    <p class="text-[11px] text-slate-500 mt-0.5">Mutasi masuk/keluar gudang. Harga beli terakhir otomatis memperbarui Database Harga (modal awal) RAB.</p>
                </div>
                <div class="grid grid-cols-1 md:grid-cols-12 gap-3 items-end">
                    <div class="md:col-span-3"><label class="''' + LBL + '''" for="stok-nama">Nama Material</label><input type="text" id="stok-nama" list="stok-datalist" placeholder="Ketik/pilih material" class="''' + INP + '''"></div>
                    <div class="md:col-span-1"><label class="''' + LBL + '''" for="stok-satuan">Satuan</label><input type="text" id="stok-satuan" value="Unit" class="''' + INP + '''"></div>
                    <div class="md:col-span-2"><label class="''' + LBL + '''" for="stok-jenis">Jenis Mutasi</label><select id="stok-jenis" class="''' + SEL + '''"><option value="masuk">Masuk (Pembelian)</option><option value="keluar">Keluar (Dipakai)</option></select></div>
                    <div class="md:col-span-1"><label class="''' + LBL + '''" for="stok-qty">Jumlah</label><input type="number" id="stok-qty" min="0" step="any" value="1" class="''' + INP + '''"></div>
                    <div class="md:col-span-2"><label class="''' + LBL + '''" for="stok-harga">Harga Beli/Satuan (Rp)</label><input type="number" id="stok-harga" min="0" step="100" placeholder="0" class="w-full px-3 py-2 rounded-xl border border-blue-300 font-mono font-bold text-xs text-slate-900 bg-white"></div>
                    <div class="md:col-span-2"><label class="''' + LBL + '''" for="stok-tanggal">Tanggal</label><input type="text" id="stok-tanggal" placeholder="15 Desember 2026" class="''' + INP + '''"></div>
                    <div class="md:col-span-1"><button type="button" onclick="addStockMovement()" class="btn btn-sm btn-primary w-full"><i class="fa-solid fa-plus"></i> Mutasi</button></div>
                </div>
                <datalist id="stok-datalist"></datalist>
                <div class="grid grid-cols-2 lg:grid-cols-4 gap-3 text-xs">
                    <div class="p-3 rounded-xl bg-slate-50 border border-slate-200"><span class="block text-slate-500 font-bold">Jenis Material</span><span id="stok-sum-items" class="font-mono font-extrabold text-slate-900">0</span></div>
                    <div class="p-3 rounded-xl bg-blue-50 border border-blue-100"><span class="block text-blue-600 font-bold">Nilai Stok (Harga Terakhir)</span><span id="stok-sum-value" class="font-mono font-extrabold text-blue-700">Rp 0</span></div>
                    <div class="p-3 rounded-xl bg-emerald-50 border border-emerald-100"><span class="block text-emerald-600 font-bold">Mutasi Masuk</span><span id="stok-sum-in" class="font-mono font-extrabold text-emerald-700">0</span></div>
                    <div class="p-3 rounded-xl bg-rose-50 border border-rose-100"><span class="block text-rose-600 font-bold">Mutasi Keluar</span><span id="stok-sum-out" class="font-mono font-extrabold text-rose-700">0</span></div>
                </div>
                <div class="biz-scroll-x rounded-xl border border-slate-200">
                    <table class="rab-table text-left text-xs w-full">
                        <thead><tr class="uppercase tracking-wider"><th class="border-b border-slate-200 py-2.5 px-3">Material</th><th class="border-b border-slate-200 py-2.5 px-3 text-center">Satuan</th><th class="border-b border-slate-200 py-2.5 px-3 text-right">Stok Akhir</th><th class="border-b border-slate-200 py-2.5 px-3 text-right">Harga Beli Terakhir</th><th class="border-b border-slate-200 py-2.5 px-3 text-right">Nilai Stok</th><th class="border-b border-slate-200 py-2.5 px-3 text-center">Aksi</th></tr></thead>
                        <tbody id="stok-tbody" class="divide-y divide-slate-100"></tbody>
                    </table>
                </div>
                <p id="stok-empty" class="hidden text-center text-xs text-slate-400 py-4">Belum ada material tercatat. Catat mutasi masuk pertama.</p>
                <div>
                    <h4 class="font-bold text-xs text-slate-700 mb-1.5">Mutasi Terakhir</h4>
                    <div id="stok-movements" class="space-y-1.5 text-xs text-slate-600"><p class="text-slate-400">Belum ada mutasi.</p></div>
                </div>
            </div>

            <!-- 4. FOTO DOKUMENTASI PROGRES -->
            <div class="bg-white rounded-2xl p-4 sm:p-5 border border-slate-200 shadow-xs space-y-4">
                <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
                    <div>
                        <h3 class="font-extrabold text-sm text-slate-900"><i class="fa-solid fa-camera text-rose-600"></i> Foto Dokumentasi Progres</h3>
                        <p class="text-[11px] text-slate-500 mt-0.5">Upload banyak foto sekaligus (otomatis diperkecil agar ringan). Centang &ldquo;Ikut Cetak&rdquo; untuk lampiran PDF.</p>
                    </div>
                    <button type="button" onclick="printProgressPhotos()" class="btn btn-sm btn-secondary shrink-0 whitespace-nowrap self-start sm:self-auto"><i class="fa-solid fa-print"></i> Cetak Foto Terpilih (A4)</button>
                </div>
                <div class="grid grid-cols-1 md:grid-cols-12 gap-3 items-end">
                    <div class="md:col-span-4"><label class="''' + LBL + '''" for="foto-proyek-select">Proyek</label><select id="foto-proyek-select" class="''' + SEL + '''"></select></div>
                    <div class="md:col-span-2"><label class="''' + LBL + '''" for="foto-tanggal">Tanggal Foto</label><input type="text" id="foto-tanggal" placeholder="15 Desember 2026" class="''' + INP + '''"></div>
                    <div class="md:col-span-4"><label class="''' + LBL + '''" for="foto-ket">Keterangan Awal Semua Foto</label><input type="text" id="foto-ket" placeholder="Pemasangan panel SDP lantai 2" class="''' + INP + '''"></div>
                    <div class="md:col-span-2"><label class="btn btn-sm btn-primary w-full cursor-pointer justify-center"><i class="fa-solid fa-images"></i> Pilih Foto<input type="file" id="foto-input" accept="image/*" multiple class="hidden" onchange="handleProgressPhotos(this)"></label></div>
                </div>
                <div id="foto-grid" class="grid grid-cols-2 lg:grid-cols-3 gap-3"></div>
                <p id="foto-empty" class="text-center text-xs text-slate-400 py-4">Belum ada foto progres.</p>
            </div>

            <!-- 5. REKAP PAJAK BULANAN (DETAIL) -->
            <div class="bg-white rounded-2xl p-4 sm:p-5 border border-slate-200 shadow-xs space-y-4">
                <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
                    <div>
                        <h3 class="font-extrabold text-sm text-slate-900"><i class="fa-solid fa-calculator text-blue-600"></i> Rekap Pajak Bulanan</h3>
                        <p class="text-[11px] text-slate-500 mt-0.5">Dari riwayat kalkulator, catatan manual, dan RAB tersimpan (otomatis per Nomor RAB) &mdash; dikelompokkan per bulan untuk setoran.</p>
                    </div>
                    <div class="flex items-center gap-2 shrink-0">
                        <input type="text" id="taxm-month" placeholder="YYYY-MM" oninput="renderTaxMonthlyDetail()" class="w-28 px-3 py-2 rounded-xl border border-slate-300 text-xs font-mono font-bold bg-white">
                        <button type="button" onclick="exportTaxRecapExcel()" class="btn btn-sm btn-success whitespace-nowrap"><i class="fa-solid fa-file-excel"></i> Export Excel</button>
                    </div>
                </div>
                <div class="grid grid-cols-2 lg:grid-cols-4 gap-3 text-xs">
                    <div class="p-3 rounded-xl bg-slate-50 border border-slate-200"><span class="block text-slate-500 font-bold">DPP Bulan Ini</span><span id="taxm-card-dpp" class="font-mono font-extrabold text-slate-900">Rp 0</span></div>
                    <div class="p-3 rounded-xl bg-blue-50 border border-blue-100"><span class="block text-blue-600 font-bold">PPN Terutang</span><span id="taxm-card-ppn" class="font-mono font-extrabold text-blue-700">Rp 0</span></div>
                    <div class="p-3 rounded-xl bg-rose-50 border border-rose-100"><span class="block text-rose-600 font-bold">PPh Terpotong</span><span id="taxm-card-pph" class="font-mono font-extrabold text-rose-700">Rp 0</span></div>
                    <div class="p-3 rounded-xl bg-emerald-50 border border-emerald-100"><span class="block text-emerald-600 font-bold">Transaksi</span><span id="taxm-card-count" class="font-mono font-extrabold text-emerald-700">0</span></div>
                </div>
                <div class="grid grid-cols-1 md:grid-cols-12 gap-3 items-end">
                    <div class="md:col-span-3"><label class="''' + LBL + '''" for="tax-manual-nominal">Catat Pajak Manual: DPP/Nominal (Rp)</label><input type="number" id="tax-manual-nominal" min="0" step="1000" placeholder="0" class="w-full px-3 py-2 rounded-xl border border-blue-300 font-mono font-bold text-xs text-slate-900 bg-white"></div>
                    <div class="md:col-span-2"><label class="''' + LBL + '''" for="tax-manual-ppn">PPN (%)</label><input type="number" id="tax-manual-ppn" min="0" step="0.5" value="11" class="''' + INP + '''"></div>
                    <div class="md:col-span-2"><label class="''' + LBL + '''" for="tax-manual-pph">PPh (%)</label><input type="number" id="tax-manual-pph" min="0" step="0.5" value="2" class="''' + INP + '''"></div>
                    <div class="md:col-span-2"><label class="''' + LBL + '''" for="tax-manual-month">Bulan (YYYY-MM)</label><input type="text" id="tax-manual-month" placeholder="2026-12" class="''' + INP + '''"></div>
                    <div class="md:col-span-3"><button type="button" onclick="addManualTaxRecord()" class="btn btn-sm btn-secondary w-full"><i class="fa-solid fa-plus"></i> Catat ke Rekap Pajak</button></div>
                </div>
                <div id="tax-month-summary" class="space-y-1.5 text-xs"></div>
                <div class="biz-scroll-x rounded-xl border border-slate-200">
                    <table class="rab-table text-left text-xs w-full">
                        <thead><tr class="uppercase tracking-wider"><th class="border-b border-slate-200 py-2.5 px-3">Sumber</th><th class="border-b border-slate-200 py-2.5 px-3 text-right">DPP</th><th class="border-b border-slate-200 py-2.5 px-3 text-right">PPN</th><th class="border-b border-slate-200 py-2.5 px-3 text-right">PPh</th><th class="border-b border-slate-200 py-2.5 px-3 text-right">Hasil Akhir</th></tr></thead>
                        <tbody id="taxm-tbody" class="divide-y divide-slate-100"></tbody>
                    </table>
                </div>
                <p id="taxm-empty" class="hidden text-center text-xs text-slate-400 py-4">Belum ada catatan pajak pada bulan terpilih.</p>
            </div>

            <!-- 6. DOKUMEN PENAWARAN & BAST -->
            <div class="grid grid-cols-1 lg:grid-cols-2 gap-5">
                <div class="bg-white rounded-2xl p-4 sm:p-5 border border-slate-200 shadow-xs space-y-3">
                    <div>
                        <h3 class="font-extrabold text-sm text-slate-900"><i class="fa-solid fa-file-contract text-amber-600"></i> Surat Penawaran (Otomatis dari RAB)</h3>
                        <p class="text-[11px] text-slate-500 mt-0.5">Isi RAB di tab Pembuat RAB, lalu dokumen ini mengikuti nomor, klien, item &amp; totalnya.</p>
                    </div>
                    <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
                        <div><label class="''' + LBL + '''" for="doc-pen-nomor">Nomor Surat Penawaran</label><span class="flex items-center gap-1 min-w-0"><input type="text" id="doc-pen-nomor" placeholder="001/SP-THT/XII/2026" class="flex-1 min-w-0 ''' + INP + '''"><button type="button" onclick="applyNextNumber('penawaran')" title="Nomor berikutnya (anti duplikat)" class="btn btn-xs btn-secondary shrink-0"><i class="fa-solid fa-forward-step"></i></button></span></div>
                        <div><label class="''' + LBL + '''" for="doc-pen-tanggal">Tanggal</label><input type="text" id="doc-pen-tanggal" class="''' + INP + '''"></div>
                        <div><label class="''' + LBL + '''" for="doc-pen-berlaku">Masa Berlaku (hari)</label><input type="number" id="doc-pen-berlaku" min="1" step="1" value="30" class="''' + INP + '''"></div>
                        <div><label class="''' + LBL + '''" for="doc-pen-tempat">Tempat Terbit</label><input type="text" id="doc-pen-tempat" placeholder="Negara" class="''' + INP + '''"></div>
                    </div>
                    <div class="tht-toolbar">
                        <button type="button" onclick="previewBusinessDoc('penawaran')" class="btn btn-sm btn-secondary"><i class="fa-solid fa-eye"></i> Pratinjau</button>
                        <button type="button" onclick="printBusinessDoc('penawaran')" class="btn btn-sm btn-primary"><i class="fa-solid fa-file-pdf"></i> PDF Penawaran</button>
                        <button type="button" onclick="exportBusinessDocExcel('penawaran')" class="btn btn-sm btn-success"><i class="fa-solid fa-file-excel"></i> Excel Penawaran</button>
                    </div>
                </div>
                <div class="bg-white rounded-2xl p-4 sm:p-5 border border-slate-200 shadow-xs space-y-3">
                    <div>
                        <h3 class="font-extrabold text-sm text-label-900 text-slate-900"><i class="fa-solid fa-clipboard-check text-emerald-600"></i> BAST Otomatis (Berita Acara Serah Terima)</h3>
                        <p class="text-[11px] text-slate-500 mt-0.5">Daftar pekerjaan mengikuti RAB. Lengkapi penerima, lalu cetak untuk ditandatangani serah terima.</p>
                    </div>
                    <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
                        <div><label class="''' + LBL + '''" for="doc-bast-nomor">Nomor BAST</label><span class="flex items-center gap-1 min-w-0"><input type="text" id="doc-bast-nomor" placeholder="001/BAST-THT/XII/2026" class="flex-1 min-w-0 ''' + INP + '''"><button type="button" onclick="applyNextNumber('bast')" title="Nomor berikutnya (anti duplikat)" class="btn btn-xs btn-secondary shrink-0"><i class="fa-solid fa-forward-step"></i></button></span></div>
                        <div><label class="''' + LBL + '''" for="doc-bast-tanggal">Tanggal Serah Terima</label><input type="text" id="doc-bast-tanggal" class="''' + INP + '''"></div>
                        <div><label class="''' + LBL + '''" for="doc-bast-penerima">Nama Penerima (Pihak Kedua)</label><input type="text" id="doc-bast-penerima" placeholder="Nama pejabat/pimpinan klien" class="''' + INP + '''"></div>
                        <div><label class="''' + LBL + '''" for="doc-bast-jabatan">Jabatan Penerima</label><input type="text" id="doc-bast-jabatan" placeholder="Kepala Dinas / PPK" class="''' + INP + '''"></div>
                        <div class="sm:col-span-2"><label class="''' + LBL + '''" for="doc-bast-alamat">Alamat Penerima</label><input type="text" id="doc-bast-alamat" placeholder="Alamat instansi klien" class="''' + INP + '''"></div>
                        <div class="sm:col-span-2"><label class="''' + LBL + '''" for="doc-bast-catatan">Catatan Serah Terima</label><input type="text" id="doc-bast-catatan" placeholder="Pekerjaan selesai 100%, berfungsi baik, garansi pemeliharaan..." class="''' + INP + '''"></div>
                    </div>
                    <div class="tht-toolbar">
                        <button type="button" onclick="previewBusinessDoc('bast')" class="btn btn-sm btn-secondary"><i class="fa-solid fa-eye"></i> Pratinjau</button>
                        <button type="button" onclick="printBusinessDoc('bast')" class="btn btn-sm btn-primary"><i class="fa-solid fa-file-pdf"></i> PDF BAST</button>
                        <button type="button" onclick="exportBusinessDocExcel('bast')" class="btn btn-sm btn-success"><i class="fa-solid fa-file-excel"></i> Excel BAST</button>
                    </div>
                </div>
            </div>

            <!-- 7. MIRROR DATABASE + BACKUP OTOMATIS -->
            <div class="bg-white rounded-2xl p-4 sm:p-5 border border-slate-200 shadow-xs space-y-3">
                <div>
                    <h3 class="font-extrabold text-sm text-slate-900"><i class="fa-solid fa-database text-indigo-600"></i> Mirror Database &amp; Backup Otomatis</h3>
                    <p class="text-[11px] text-slate-500 mt-0.5">Di aplikasi desktop (Electron), setiap perubahan otomatis di-mirror ke folder data aplikasi (<span class="font-mono">tht-latest.json</span> + snapshot berkala) &mdash; termasuk database nomor anti-duplikat. Di browser/web, unduh Backup JSON secara berkala.</p>
                </div>
                <div class="flex flex-wrap items-center gap-3 text-xs">
                    <label class="flex items-center gap-2 font-bold text-slate-700 cursor-pointer"><input type="checkbox" id="bk-enabled" onchange="saveBackupSettingsFromInputs()" class="w-4 h-4"> Backup Otomatis Aktif</label>
                    <label class="flex items-center gap-1.5 font-bold text-slate-600">Tiap
                        <select id="bk-interval" onchange="saveBackupSettingsFromInputs()" class="px-2 py-1.5 rounded-lg border border-slate-300 font-bold text-xs bg-white"><option value="15">15 menit</option><option value="30">30 menit</option><option value="60">1 jam</option><option value="180">3 jam</option></select>
                    </label>
                    <label class="flex items-center gap-1.5 font-bold text-slate-600">Simpan snapshot terakhir
                        <select id="bk-keep" onchange="saveBackupSettingsFromInputs()" class="px-2 py-1.5 rounded-lg border border-slate-300 font-bold text-xs bg-white"><option value="10">10</option><option value="30">30</option><option value="50">50</option></select>
                    </label>
                </div>
                <p id="bk-status" class="text-[11px] text-slate-500">Belum ada backup tercatat sesi ini.</p>
                <div class="tht-toolbar">
                    <button type="button" onclick="forceMirrorBackup('manual')" class="btn btn-sm btn-primary"><i class="fa-solid fa-database"></i> Backup Sekarang (Mirror)</button>
                    <button type="button" onclick="exportBackupJson()" class="btn btn-sm btn-secondary"><i class="fa-solid fa-download"></i> Unduh Backup JSON</button>
                </div>
            </div>

        </section>'''

SHEETS = '''
        <!-- ===== LEMBAR CETAK v1.3.0: PENAWARAN / BAST / FOTO (terpisah dari section agar print bersih) ===== -->
        <div id="penawaran-sheet" class="doc-sheet hidden bg-white rounded-2xl border border-slate-300 shadow-md p-4 sm:p-8">
            ''' + KOP_BLOCK + '''
            <div class="text-center my-4">
                <h3 class="text-base sm:text-lg font-extrabold uppercase underline tracking-wide">SURAT PENAWARAN</h3>
                <p class="text-xs mt-1">Nomor: <span id="doc-pen-out-nomor" class="font-bold">-</span> &bull; Lampiran: RAB <span id="doc-pen-out-rab" class="font-bold">-</span></p>
            </div>
            <p class="text-sm"><span id="doc-pen-out-tempat">Negara</span>, <span id="doc-pen-out-tanggal">-</span></p>
            <p class="text-sm mt-2">Kepada Yth.<br><strong id="doc-pen-out-klien">Klien</strong><br><span id="doc-pen-out-lokasi">-</span><br>di Tempat</p>
            <p class="text-sm mt-3 text-justify">Dengan hormat, kami dari <strong class="kop-nama">CV. TRI HASTA TUNGGALINDO</strong> mengajukan penawaran harga untuk pekerjaan <strong id="doc-pen-out-proyek">-</strong> dengan rincian sebagai berikut:</p>
            <table class="text-xs mt-3">
                <thead><tr><th style="width:36px">No</th><th>Uraian Barang / Pekerjaan</th><th style="width:60px">Vol</th><th style="width:70px">Satuan</th><th style="width:150px">Harga Satuan (Rp)</th><th style="width:160px">Jumlah (Rp)</th></tr></thead>
                <tbody id="doc-pen-tbody"></tbody>
                <tfoot><tr><td colspan="5" class="font-extrabold text-right">TOTAL PENAWARAN (SUDAH TERMASUK PPN &amp; PPh)</td><td id="doc-pen-grand" class="font-extrabold text-right">Rp 0</td></tr></tfoot>
            </table>
            <p class="text-sm mt-3"><strong>Terbilang:</strong> <em id="doc-pen-terbilang" class="font-bold">Nol Rupiah</em></p>
            <p class="text-sm mt-2 text-justify">Harga di atas sudah termasuk pengiriman ke lokasi dan komponen pajak (PPN &amp; PPh). Masa berlaku penawaran ini <strong><span id="doc-pen-out-berlaku">30</span> hari kalender</strong> sejak tanggal surat. Pembayaran mengikuti termin yang disepakati bersama.</p>
            <p class="text-sm mt-2 text-justify">Demikian penawaran ini kami sampaikan. Atas perhatian dan kepercayaan Bapak/Ibu, kami ucapkan terima kasih.</p>
            <div class="mt-8 text-center" style="width:300px;margin-left:auto">
                <p class="text-sm">Hormat kami,</p>
                <p class="font-extrabold mt-0.5 kop-nama">CV. TRI HASTA TUNGGALINDO</p>
                <div class="doc-sign-slot"><img class="sign-img doc-sign-rab hidden" alt="Tanda tangan"></div>
                <p id="doc-pen-out-ttd" class="font-extrabold underline">Direktur Utama</p>
            </div>
        </div>

        <div id="bast-sheet" class="doc-sheet hidden bg-white rounded-2xl border border-slate-300 shadow-md p-4 sm:p-8">
            ''' + KOP_BLOCK + '''
            <div class="text-center my-4">
                <h3 class="text-base sm:text-lg font-extrabold uppercase underline tracking-wide">BERITA ACARA SERAH TERIMA PEKERJAAN</h3>
                <p class="text-xs mt-1">Nomor: <span id="doc-bast-out-nomor" class="font-bold">-</span></p>
            </div>
            <p class="text-sm text-justify">Pada hari ini, <span id="doc-bast-out-tanggal">-</span>, kami yang bertanda tangan di bawah ini:</p>
            <table class="text-sm mt-2" style="border:0">
                <tr><td style="border:0;width:110px" class="font-bold">PIHAK PERTAMA</td><td style="border:0">: <strong class="kop-nama">CV. TRI HASTA TUNGGALINDO</strong> diwakili oleh <strong id="doc-bast-out-pihak1">Direktur Utama</strong>, selanjutnya disebut Penyerah.</td></tr>
                <tr><td style="border:0" class="font-bold">PIHAK KEDUA</td><td style="border:0">: <strong id="doc-bast-out-penerima">-</strong> (<span id="doc-bast-out-jabatan">-</span>), <span id="doc-bast-out-alamat">-</span>, selanjutnya disebut Penerima.</td></tr>
            </table>
            <p class="text-sm mt-3 text-justify">Telah dilaksanakan serah terima pekerjaan <strong id="doc-bast-out-proyek">-</strong> pada instansi/klien <strong id="doc-bast-out-klien">-</strong>, lokasi <strong id="doc-bast-out-lokasi">-</strong> (acu Nomor RAB: <strong id="doc-bast-out-rab">-</strong>), dengan daftar pekerjaan sebagai berikut:</p>
            <table class="text-xs mt-3">
                <thead><tr><th style="width:36px">No</th><th>Uraian Pekerjaan yang Diserahkan</th><th style="width:60px">Vol</th><th style="width:70px">Satuan</th><th style="width:120px">Kondisi</th></tr></thead>
                <tbody id="doc-bast-tbody"></tbody>
            </table>
            <p class="text-sm mt-3 text-justify"><strong>Catatan:</strong> <span id="doc-bast-out-catatan">Pekerjaan selesai dan diterima dengan baik.</span></p>
            <p class="text-sm mt-2 text-justify">Berita acara ini dibuat untuk dipergunakan sebagaimana mestinya. Setelah menerima, Penerima bertanggung jawab atas pemanfaatan dan pemeliharaan hasil pekerjaan sesuai ketentuan yang berlaku.</p>
            <div class="grid grid-cols-2 gap-6 mt-8 text-center text-sm">
                <div>
                    <p>PIHAK KEDUA (Penerima),</p>
                    <div class="doc-sign-slot"></div>
                    <p id="doc-bast-out-penerima2" class="font-extrabold underline">-</p>
                    <p id="doc-bast-out-jabatan2">Penerima</p>
                </div>
                <div>
                    <p>PIHAK PERTAMA (Penyerah),</p>
                    <div class="doc-sign-slot"><img class="sign-img doc-sign-rab hidden" alt="Tanda tangan"></div>
                    <p id="doc-bast-out-ttd" class="font-extrabold underline">Direktur Utama</p>
                    <p class="kop-nama font-semibold text-xs">CV. TRI HASTA TUNGGALINDO</p>
                </div>
            </div>
        </div>

        <div id="foto-print-sheet" class="hidden">
            <div id="foto-print-content"></div>
        </div>
'''

rep('    </main>', BUSINESS_HTML + SHEETS + '\n    </main>', 'business-section')

# ---------------------------------------------------------------- State defaults
rep("            uiDokumen: 'invoice',",
    """            uiDokumen: 'invoice',
            businessDocs: {
                penawaran: { nomor: '', tanggal: '15 Desember 2026', berlakuHari: 30, tempat: 'Negara' },
                bast: { nomor: '', tanggal: '15 Desember 2026', penerimaNama: '', penerimaJabatan: '', penerimaAlamat: '', catatan: 'Pekerjaan selesai dan diterima dengan baik, berfungsi sebagaimana mestinya.' }
            },
            payments: [],
            hokRecords: [],
            stockItems: [],
            stockMovements: [],
            progressPhotos: [],
            rabDrafts: [],
            backupSettings: { enabled: true, intervalMin: 60, keep: 30, lastAt: '', lastReason: '' },""",
    'state-defaults')

rep("""                faktur: { next: 48291089, pattern: '{kode}.004-26.{seq:08}', used: [{ n: '010.004-26.48291088', at: '2026-12-15T00:00:00.000Z' }] }
            }""",
    """                faktur: { next: 48291089, pattern: '{kode}.004-26.{seq:08}', used: [{ n: '010.004-26.48291088', at: '2026-12-15T00:00:00.000Z' }] },
                penawaran: { next: 1, pattern: '{seq:03}/SP-THT/{bulan:ROM}/{tahun}', used: [] },
                bast: { next: 1, pattern: '{seq:03}/BAST-THT/{bulan:ROM}/{tahun}', used: [] }
            }""", 'number-registry')

# ---------------------------------------------------------------- saveAppState: mirror wrapper + 30s throttle + quota toast
rep("window.thtApi.writeBackup(JSON.parse(JSON.stringify(appState)));",
    "window.thtApi.writeBackup({ app: 'kalkulator-pajak-rab-tht', version: 1, exportedAt: new Date().toISOString(), reason: 'auto-save', settings: (appState.backupSettings || {}), state: JSON.parse(JSON.stringify(appState)) });",
    'mirror-wrapper')
rep('}, 1200);', '}, 30000);', 'mirror-throttle')
rep("""            } catch (e) {
                console.error('Failed saving state', e);
            }""",
    """            } catch (e) {
                console.error('Failed saving state', e);
                try {
                    if (!window.__thtQuotaWarned) {
                        window.__thtQuotaWarned = true;
                        showToast('Penyimpanan lokal hampir penuh — segera unduh Backup JSON lewat tombol Backup Sekarang.', 'error');
                    }
                } catch (e2) { /* abaikan */ }
            }""", 'quota-toast')

# ---------------------------------------------------------------- switchTab business
rep("""            if (tabId === 'tools') {
                calculateNegotiation();
                calculateTerminSchedule();
            }""",
    """            if (tabId === 'tools') {
                calculateNegotiation();
                calculateTerminSchedule();
            }
            if (tabId === 'business') {
                renderBusinessAll();
            }""", 'switchtab-business')

# ---------------------------------------------------------------- tax history cap 25 -> 500
rep('if (appState.taxHistory.length > 25) appState.taxHistory.pop();',
    'if (appState.taxHistory.length > 500) appState.taxHistory.pop();', 'tax-cap')

# ---------------------------------------------------------------- renderProjects -> also monthly detail
rep("""            renderTaxRecapMonthly();
        }

        function renderTaxRecapMonthly() {""",
    """            renderTaxRecapMonthly();
            renderTaxMonthlyDetail();
        }

        function renderTaxRecapMonthly() {""", 'projects-tax-detail')

# ---------------------------------------------------------------- Hooks: CSV/PDF/Excel/print RAB auto-save draft
rep("""        function exportRabToCsv() {
            const headers""",
    """        function exportRabToCsv() {
            saveCurrentRabDraft({ silent: true });
            const headers""", 'csv-autosave')

rep("""        async function saveRabPdf() {
            document.body.classList.remove('print-invoice-only', 'print-faktur-only');""",
    """        async function saveRabPdf() {
            saveCurrentRabDraft({ silent: true });
            document.body.classList.remove('print-invoice-only', 'print-faktur-only', 'print-penawaran-only', 'print-bast-only', 'print-foto-only');""",
    'pdf-autosave')

rep("""        async function exportRabToExcel(target) {
            const isInvoice = target === 'invoice';""",
    """        async function exportRabToExcel(target) {
            const isInvoice = target === 'invoice';
            if (!isInvoice) saveCurrentRabDraft({ silent: true });""", 'excel-autosave')

# ---------------------------------------------------------------- applySignImages -> dokumen bisnis
rep("""                if (src) { img.src = src; img.classList.remove('hidden'); }
                else { img.removeAttribute('src'); img.classList.add('hidden'); }
            });
        }""",
    """                if (src) { img.src = src; img.classList.remove('hidden'); }
                else { img.removeAttribute('src'); img.classList.add('hidden'); }
            });
            document.querySelectorAll('.doc-sign-rab').forEach(img => {
                const src = (appState.signImages && appState.signImages.rab) || '';
                if (src) { img.src = src; img.classList.remove('hidden'); }
                else { img.removeAttribute('src'); img.classList.add('hidden'); }
            });
        }""", 'sign-docs')

# ---------------------------------------------------------------- applyNextNumber penawaran/bast
rep("""            } else if (kind === 'faktur') {
                const el = document.getElementById('fp-nsfp');
                if (el) el.value = nomor;
                saveAndRenderInvoice();
                showToast('NSFP berikutnya: ' + nomor, 'success');
            }
        }""",
    """            } else if (kind === 'faktur') {
                const el = document.getElementById('fp-nsfp');
                if (el) el.value = nomor;
                saveAndRenderInvoice();
                showToast('NSFP berikutnya: ' + nomor, 'success');
            } else if (kind === 'penawaran' || kind === 'bast') {
                _ensureBusinessState();
                appState.businessDocs[kind].nomor = nomor;
                saveAppState();
                loadBusinessDocInputs();
                renderBusinessDocs();
                showToast('Nomor ' + kind.toUpperCase() + ' berikutnya: ' + nomor, 'success');
            }
        }""", 'next-number-docs')

# ---------------------------------------------------------------- import backup refresh
rep('renderChecklist(); renderProjects(); refreshPriceDatalist();',
    'renderChecklist(); renderProjects(); refreshPriceDatalist(); _ensureBusinessState(); renderRabDrafts(); renderBusinessAll(); loadBusinessDocInputs(); renderBusinessDocs(); renderBackupSettings();',
    'import-refresh')

# ---------------------------------------------------------------- init
rep("""            renderChecklist();
            renderProjects();
            refreshPriceDatalist();""",
    """            renderChecklist();
            renderProjects();
            refreshPriceDatalist();
            _ensureBusinessState();
            renderRabDrafts();
            renderBusinessAll();
            loadBusinessDocInputs();
            renderBusinessDocs();
            renderBackupSettings();
            startAutoBackupTimer();
            restoreMirrorIfLocalEmpty();""", 'init-business')

P.write_text(txt, encoding='utf-8', newline='')
print('patched stage1 OK bytes:', len(txt.encode('utf-8')))
