import pathlib
p = pathlib.Path(r'C:\Users\ANGGA\Downloads\Kalkulator-Pajak-RAB-THT\www\index.html')
orig = p.read_bytes().decode('utf-8')
eol = '\r\n' if '\r\n' in orig else '\n'
txt = orig.replace('\r\n', '\n')

def rep(old, new, cnt=1):
    global txt
    n = txt.count(old)
    assert n == cnt, f'anchor count {n} != {cnt}: {old[:120]!r}'
    txt = txt.replace(old, new, cnt)

def rep_all(old, new, expected=None):
    global txt
    n = txt.count(old)
    if expected is not None:
        assert n == expected, f'anchor-all count {n} != {expected}: {old[:120]!r}'
    assert n >= 1, f'anchor-all missing: {old[:120]!r}'
    txt = txt.replace(old, new)

EXTRA_CSS = """
        /* ===== IMPROVE: header tabel putih formal + polish profesional ===== */
        .rab-table thead tr { background: #ffffff !important; color: #0f172a !important; }
        .rab-table thead th { background: #ffffff !important; color: #0f172a !important; border-color: #cbd5e1 !important; font-weight: 700; }
        .rab-table thead th .th-sub { color: #64748b !important; font-weight: 500; }
        .badge-status { display:inline-block; padding:2px 10px; border-radius:999px; font-size:11px; font-weight:700; border:1px solid #cbd5e1; background:#f8fafc; color:#334155; white-space:nowrap; }
        .badge-status.st-draft { background:#f1f5f9; }
        .badge-status.st-terkirim { background:#dbeafe; color:#1d4ed8; border-color:#bfdbfe; }
        .badge-status.st-disetujui { background:#fef3c7; color:#92400e; border-color:#fde68a; }
        .badge-status.st-selesai { background:#dcfce7; color:#166534; border-color:#bbf7d0; }
        .badge-status.st-dibayar { background:#0f172a; color:#fbbf24; border-color:#0f172a; }
        .badge-warn { display:inline-block; padding:2px 10px; border-radius:999px; font-size:11px; font-weight:700; background:#fff1f2; color:#be123c; border:1px solid #fecdd3; white-space:nowrap; }
        .badge-ok { display:inline-block; padding:2px 10px; border-radius:999px; font-size:11px; font-weight:700; background:#dcfce7; color:#166534; border:1px solid #bbf7d0; white-space:nowrap; }
        input.tht-invalid, select.tht-invalid { border-color:#e11d48 !important; background:#fff1f2 !important; }
        @media print {
            .rab-table thead tr { background: #ffffff !important; color: #0f172a !important; }
            .rab-table thead th { background: #ffffff !important; color: #0f172a !important; border-color: #94a3b8 !important; }
        }
"""

NAV_NEW = """                    <button type="button" onclick="switchTab('projects')" id="nav-btn-projects" class="nav-tab-btn flex items-center justify-center sm:justify-start gap-1.5 sm:gap-2 px-2.5 sm:px-4 py-2 sm:py-3 rounded-lg sm:rounded-none text-[11px] sm:text-xs font-semibold border border-slate-800 sm:border-0 sm:border-b-2 sm:border-transparent text-slate-300 sm:text-slate-400 bg-industrial-950/50 sm:bg-transparent hover:text-white hover:border-slate-600 transition-all">
                        <i class="fa-solid fa-diagram-project text-xs shrink-0"></i>
                        <span class="sm:hidden truncate">Rekap Proyek</span>
                        <span class="hidden sm:inline whitespace-nowrap">Rekap Proyek</span>
                    </button>
"""

RAB_FORM_HTML = """
                <!-- ===== FORM INPUT RAB (di bawah tabel, tidak ikut tercetak) ===== -->
                <div class="no-print mt-5 rounded-2xl border border-amber-300 bg-amber-50/60 p-4 sm:p-5 space-y-4">
                    <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
                        <div>
                            <h4 class="font-extrabold text-sm text-slate-900">Tambah Item RAB via Form Input</h4>
                            <p class="text-[11px] text-slate-500 mt-0.5">Isi uraian, volume, satuan & harga satuan awal (modal). Sel tabel di atas tetap bisa diedit langsung untuk revisi.</p>
                        </div>
                        <span class="badge-ok self-start">Tabel mulai kosong</span>
                    </div>
                    <div class="grid grid-cols-1 md:grid-cols-12 gap-3 items-end">
                        <div class="md:col-span-5">
                            <label for="rab-form-nama" class="block text-[11px] font-bold text-slate-600 mb-1">Uraian Pekerjaan / Barang</label>
                            <input type="text" id="rab-form-nama" list="tht-price-datalist" placeholder="Ketik / pilih dari database harga, mis. Kabel NYY..." class="w-full px-3 py-2 rounded-xl border border-slate-300 font-semibold text-sm text-slate-900 bg-white">
                        </div>
                        <div class="md:col-span-2">
                            <label for="rab-form-qty" class="block text-[11px] font-bold text-slate-600 mb-1">Volume</label>
                            <input type="number" id="rab-form-qty" value="1" min="0" step="any" class="w-full px-3 py-2 rounded-xl border border-slate-300 font-mono font-bold text-sm text-slate-900 bg-white">
                        </div>
                        <div class="md:col-span-2">
                            <label for="rab-form-satuan" class="block text-[11px] font-bold text-slate-600 mb-1">Satuan</label>
                            <input type="text" id="rab-form-satuan" value="Unit" placeholder="Unit/Meter/Ls..." class="w-full px-3 py-2 rounded-xl border border-slate-300 font-semibold text-sm text-slate-900 bg-white">
                        </div>
                        <div class="md:col-span-3">
                            <label for="rab-form-modal" class="block text-[11px] font-bold text-slate-600 mb-1">Harga Satuan Awal (Modal)</label>
                            <input type="number" id="rab-form-modal" value="0" min="0" step="100" class="w-full px-3 py-2 rounded-xl border border-amber-400 font-mono font-extrabold text-sm text-amber-900 bg-white">
                        </div>
                    </div>
                    <div class="flex flex-wrap items-center gap-2">
                        <button type="button" onclick="submitRabForm()" class="btn btn-sm btn-amber"><i class="fa-solid fa-plus"></i> Tambah ke Tabel RAB</button>
                        <button type="button" onclick="openPriceDbModal()" class="btn btn-sm btn-secondary"><i class="fa-solid fa-database"></i> Database Harga Satuan</button>
                        <span id="rab-form-hint" class="text-[11px] text-slate-500">Ketik uraian lalu pilih saran database untuk mengisi harga otomatis.</span>
                    </div>
                </div>
                <datalist id="tht-price-datalist"></datalist>
"""

MARGIN_CARD_HTML = """
            <!-- ===== ANALISIS MARGIN SETELAH PAJAK (Imp4, tidak tercetak) ===== -->
            <div id="rab-margin-analysis" class="bg-white rounded-2xl p-4 sm:p-5 border border-slate-200 shadow-xs no-print space-y-3">
                <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
                    <div>
                        <h3 class="font-extrabold text-sm text-slate-900">Analisis Margin Setelah Pajak</h3>
                        <p class="text-[11px] text-slate-500 mt-0.5">Harga bersih setelah PPN + PPh dipotong dari Harga Satuan RAB, dikurangi modal awal.</p>
                    </div>
                    <span id="rab-margin-badge" class="badge-ok self-start">—</span>
                </div>
                <div class="grid grid-cols-2 lg:grid-cols-4 gap-3 text-xs">
                    <div class="p-3 rounded-xl bg-slate-50 border border-slate-200"><span class="block text-slate-500 font-bold">Modal Awal</span><span id="rab-ma-modal" class="font-mono font-extrabold text-slate-900">Rp 0</span></div>
                    <div class="p-3 rounded-xl bg-slate-50 border border-slate-200"><span class="block text-slate-500 font-bold">Harga Setelah Margin</span><span id="rab-ma-after-margin" class="font-mono font-extrabold text-slate-900">Rp 0</span></div>
                    <div class="p-3 rounded-xl bg-blue-50 border border-blue-100"><span class="block text-blue-600 font-bold">PPN + PPh Terpotong</span><span id="rab-ma-tax" class="font-mono font-extrabold text-blue-700">Rp 0</span></div>
                    <div class="p-3 rounded-xl bg-emerald-50 border border-emerald-100"><span class="block text-emerald-600 font-bold">Laba Bersih Setelah Pajak</span><span id="rab-ma-net" class="font-mono font-extrabold text-emerald-700">Rp 0</span></div>
                </div>
                <div class="flex flex-wrap items-center gap-3 text-xs">
                    <span class="text-slate-600 font-bold">Batas minimum margin:</span>
                    <input type="number" id="rab-margin-min" value="10" min="0" max="100" step="1" onchange="updateMarginMin()" class="w-20 px-2 py-1.5 rounded-lg border border-slate-300 font-mono font-extrabold text-sm text-slate-900 bg-white">
                    <span class="text-slate-500">%</span>
                    <span id="rab-margin-note" class="text-slate-500">—</span>
                </div>
            </div>
"""

PROJECTS_SECTION = """
        <!-- ===================================================================== -->
        <!-- TAB: REKAP PROYEK (Imp5 — status pipeline)                           -->
        <!-- ===================================================================== -->
        <section id="view-projects" class="tab-view hidden space-y-5 sm:space-y-6">
            <div class="bg-white rounded-2xl p-4 sm:p-5 border border-slate-200 shadow-xs space-y-4 no-print">
                <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-3">
                    <div class="min-w-0">
                        <h2 class="text-base sm:text-xl font-extrabold text-slate-900">Rekap Proyek & Status Pipeline</h2>
                        <p class="text-xs text-slate-500 mt-0.5 leading-relaxed">Catatan proyek Draft → Terkirim → Disetujui → Selesai → Dibayar. Nilai proyek mengikuti Grand Total RAB saat ini.</p>
                    </div>
                    <div class="flex flex-wrap items-center gap-2 shrink-0">
                        <button type="button" onclick="exportBackupJson()" class="btn btn-sm btn-secondary whitespace-nowrap"><i class="fa-solid fa-download"></i> Backup JSON</button>
                        <label class="btn btn-sm btn-secondary whitespace-nowrap cursor-pointer"><i class="fa-solid fa-upload"></i> Restore JSON<input type="file" accept=".json,application/json" class="hidden" onchange="importBackupJson(this)"></label>
                    </div>
                </div>
                <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-5 gap-3" id="project-summary-cards"></div>
                <div class="grid grid-cols-1 md:grid-cols-12 gap-3 items-end pt-3 border-t border-slate-100">
                    <div class="md:col-span-3"><label class="block text-[11px] font-bold text-slate-600 mb-1" for="proj-klien">Klien</label><input type="text" id="proj-klien" placeholder="Nama klien / instansi" class="w-full px-3 py-2 rounded-xl border border-slate-300 font-semibold text-xs text-slate-900 bg-white"></div>
                    <div class="md:col-span-3"><label class="block text-[11px] font-bold text-slate-600 mb-1" for="proj-nama">Nama Proyek</label><input type="text" id="proj-nama" placeholder="Nama pekerjaan" class="w-full px-3 py-2 rounded-xl border border-slate-300 font-semibold text-xs text-slate-900 bg-white"></div>
                    <div class="md:col-span-2"><label class="block text-[11px] font-bold text-slate-600 mb-1" for="proj-tanggal">Tanggal</label><input type="text" id="proj-tanggal" placeholder="15 Des 2026" class="w-full px-3 py-2 rounded-xl border border-slate-300 font-semibold text-xs text-slate-900 bg-white"></div>
                    <div class="md:col-span-2"><label class="block text-[11px] font-bold text-slate-600 mb-1" for="proj-status">Status</label><select id="proj-status" class="w-full px-3 py-2 rounded-xl border border-slate-300 font-bold text-xs text-slate-800 bg-white h-[38px]"><option value="draft">Draft</option><option value="terkirim">Terkirim</option><option value="disetujui">Disetujui</option><option value="selesai">Selesai</option><option value="dibayar">Dibayar</option></select></div>
                    <div class="md:col-span-2"><button type="button" onclick="addProjectRecord()" class="btn btn-sm btn-amber w-full"><i class="fa-solid fa-plus"></i> Simpan Proyek</button></div>
                </div>
            </div>
            <div class="bg-white rounded-2xl border border-slate-200 shadow-xs overflow-hidden">
                <div class="table-responsive">
                    <table class="rab-table text-left text-xs min-w-[760px]">
                        <thead><tr class="uppercase tracking-wider"><th class="border border-slate-300 py-3 px-3">Klien</th><th class="border border-slate-300 py-3 px-3">Proyek</th><th class="border border-slate-300 py-3 px-2 text-center">Tanggal</th><th class="border border-slate-300 py-3 px-2.5 text-right">Nilai (Grand Total RAB)</th><th class="border border-slate-300 py-3 px-2 text-center">Status</th><th class="border border-slate-300 py-3 px-2 text-center">Aksi</th></tr></thead>
                        <tbody id="projects-tbody" class="divide-y divide-slate-200"></tbody>
                    </table>
                </div>
                <p id="projects-empty" class="hidden py-10 text-center text-xs text-slate-400">Belum ada proyek tercatat. Simpan proyek pertama dari form di atas.</p>
            </div>
            <div class="bg-white rounded-2xl p-4 sm:p-5 border border-slate-200 shadow-xs space-y-3 no-print">
                <h3 class="font-extrabold text-sm text-slate-900">Rekap Pajak Bulanan (dari Riwayat Kalkulator)</h3>
                <p class="text-[11px] text-slate-500">Ringkasan PPN & PPh dari riwayat perhitungan pajak tersimpan, dikelompokkan per bulan.</p>
                <div id="tax-recap-monthly" class="text-xs text-slate-600">—</div>
            </div>
        </section>
"""

# ---------- 0. vendor scripts di head ----------
rep(
    '<script src="assets/vendor/tailwind.min.js"></script>',
    '<script src="assets/vendor/tailwind.min.js"></script>\n'
    '    <script src="assets/vendor/lib/xlsx.full.min.js"></script>\n'
    '    <script src="assets/vendor/lib/jszip.min.js"></script>\n'
    '    <script src="assets/vendor/lib/pdf.min.js"></script>'
)

# ---------- 1. CSS header putih (override + print) ----------
rep('        .kop-mini-logo { height:40px; width:auto; display:block; }',
    '        .kop-mini-logo { height:40px; width:auto; display:block; }\n' + EXTRA_CSS)

# ---------- 2. nav: tambah Rekap Proyek sebelum Tools ----------
rep("""                    <button type="button" onclick="switchTab('tools')" id="nav-btn-tools\"""",
    NAV_NEW + """                    <button type="button" onclick="switchTab('tools')" id="nav-btn-tools\"""")

# ---------- 3. header tabel putih: ganti semua tr gelap di thead ----------
rep_all('class="bg-slate-900 text-white uppercase tracking-wider"', 'class="uppercase tracking-wider"', expected=2)
rep_all('bg-amber-900/60 text-amber-200', 'bg-white text-slate-900')
rep_all('border-slate-600', 'border-slate-300')
rep_all('<span class="text-[9px] font-normal text-slate-300">(Sudah Termasuk PPN & PPh)</span>',
        '<span class="text-[9px] font-normal th-sub">(Sudah Termasuk PPN & PPh)</span>')

# ---------- 4. toolbar RAB: tombol DB Harga, Load RAB, PDF, Excel ----------
rep("""                        <button type="button" onclick="openMepPresetModal()" class="btn btn-sm btn-secondary whitespace-nowrap">
                            <i class="fa-solid fa-bolt text-amber-600"></i> Template Item MEP
                        </button>""",
    """                        <button type="button" onclick="openMepPresetModal()" class="btn btn-sm btn-secondary whitespace-nowrap">
                            <i class="fa-solid fa-bolt text-amber-600"></i> Template Item MEP
                        </button>
                        <button type="button" onclick="openPriceDbModal()" class="btn btn-sm btn-secondary whitespace-nowrap">
                            <i class="fa-solid fa-database"></i> Database Harga
                        </button>
                        <button type="button" onclick="openLoadRabModal()" class="btn btn-sm btn-secondary whitespace-nowrap">
                            <i class="fa-solid fa-folder-open"></i> Load RAB dari File
                        </button>""")

rep("""                        <button type="button" onclick="exportRabToCsv()" class="btn btn-sm btn-success whitespace-nowrap">
                            <i class="fa-solid fa-file-csv"></i> Ekspor Excel (CSV)
                        </button>
                        <button type="button" onclick="window.print()" class="btn btn-sm btn-primary whitespace-nowrap">
                            <i class="fa-solid fa-print"></i> Cetak RAB / PDF
                        </button>""",
    """                        <button type="button" onclick="exportRabToCsv()" class="btn btn-sm btn-success whitespace-nowrap">
                            <i class="fa-solid fa-file-excel"></i> Ekspor Excel
                        </button>
                        <button type="button" onclick="exportRabToExcel()" class="btn btn-sm btn-success whitespace-nowrap">
                            <i class="fa-solid fa-file-excel"></i> Excel (.xlsx)
                        </button>
                        <button type="button" onclick="saveRabPdf()" class="btn btn-sm btn-primary whitespace-nowrap">
                            <i class="fa-solid fa-file-pdf"></i> Simpan PDF
                        </button>
                        <button type="button" onclick="window.print()" class="btn btn-sm btn-secondary whitespace-nowrap">
                            <i class="fa-solid fa-print"></i> Cetak RAB
                        </button>""")

# ---------- 5. tombol Load RAB di Invoice ----------
rep("""                        <button type="button" onclick="pullRabItemsToInvoice()" class="btn btn-sm btn-secondary whitespace-nowrap">
                            <i class="fa-solid fa-rotate text-blue-600"></i> Tarik Item dari RAB
                        </button>""",
    """                        <button type="button" onclick="pullRabItemsToInvoice()" class="btn btn-sm btn-secondary whitespace-nowrap">
                            <i class="fa-solid fa-rotate text-blue-600"></i> Tarik Item dari RAB
                        </button>
                        <button type="button" onclick="openLoadRabModal('invoice')" class="btn btn-sm btn-secondary whitespace-nowrap">
                            <i class="fa-solid fa-folder-open text-emerald-600"></i> Load RAB dari File
                        </button>""")

# ---------- 6. form RAB di bawah tabel (di dalam sheet, setelah table-responsive) ----------
rep("""                </div>

                <!-- Terbilang & Tanda Tangan Direktur -->""",
    """                </div>
""" + RAB_FORM_HTML + """
                <!-- Terbilang & Tanda Tangan Direktur -->""")

# ---------- 7. kartu analisa margin: sisipkan sebelum sheet ----------
rep("""            <!-- =============================================================== -->
            <!-- OFFICIAL RAB DOCUMENT SHEET WITH CORPORATE LETTERHEAD (KOP)     -->""",
    MARGIN_CARD_HTML + """
            <!-- =============================================================== -->
            <!-- OFFICIAL RAB DOCUMENT SHEET WITH CORPORATE LETTERHEAD (KOP)     -->""")

# ---------- 8. section Rekap Proyek sebelum </main> ----------
rep("""        </section>

    </main>""",
    """        </section>
""" + PROJECTS_SECTION + """
    </main>""")

# ---------- 9. state: default tabel kosong + kunci migrasi ----------
rep("""            rabItems: [
                { id: 'item-1', nama: 'IP Camera Outdoor 4MP PoE Weatherproof IP67 + Bracket', qty: 8, satuan: 'Unit', modalAwal: 1150000 },
                { id: 'item-2', nama: 'NVR 8 Channel PoE Built-in + HDD Surveillance 2TB', qty: 1, satuan: 'Set', modalAwal: 3400000 },
                { id: 'item-3', nama: 'Kabel UTP Cat6 Outdoor + Pipa Conduit High Impact & Aksesoris', qty: 250, satuan: 'Meter', modalAwal: 18500 },
                { id: 'item-4', nama: 'Box Panel Sub Distribution Panel (SDP) 3 Phase 100A Lengkap', qty: 1, satuan: 'Unit', modalAwal: 9800000 },
                { id: 'item-5', nama: 'Jasa Instalasi, Terminasi, Konfigurasi & Uji Commissioning', qty: 1, satuan: 'Ls', modalAwal: 3500000 }
            ],""",
    """            rabItems: [],""")

rep("""            checklist: defaultChecklist
        };""",
    """            checklist: defaultChecklist,
            rabDbMigratedEmpty: false,
            marginMinPct: 10,
            priceDb: null,
            projects: []
        };""")

rep("""        let appState = loadAppState();
        let lastTaxCalcSnapshot = null;""",
    """        let appState = loadAppState();
        let lastTaxCalcSnapshot = null;
        let _thtBackupTimer = null;
        let _thtStagedRabRows = [];

        // Migrasi sekali: tabel mulai kosong (data lama tetap aman via Backup JSON / arsip Electron)
        (function migrateEmptyRabTableOnce() {
            try {
                if (!appState.rabDbMigratedEmpty) {
                    if (Array.isArray(appState.rabItems) && appState.rabItems.length > 0) {
                        appState._prettyRabSampleBackup = JSON.parse(JSON.stringify(appState.rabItems));
                    }
                    appState.rabItems = [];
                    appState.rabDbMigratedEmpty = true;
                    saveAppState();
                }
            } catch (e) { /* abaikan */ }
        })();""")

rep("""        function saveAppState() {
            try {
                localStorage.setItem(STORAGE_KEY, JSON.stringify(appState));
            } catch (e) {
                console.error('Failed saving state', e);
            }
        }""",
    """        function saveAppState() {
            try {
                localStorage.setItem(STORAGE_KEY, JSON.stringify(appState));
            } catch (e) {
                console.error('Failed saving state', e);
            }
            // Cermin backup persisten di Electron (throttled)
            try {
                if (window.thtApi && window.thtApi.writeBackup) {
                    clearTimeout(_thtBackupTimer);
                    _thtBackupTimer = setTimeout(() => {
                        try { window.thtApi.writeBackup(JSON.parse(JSON.stringify(appState))); } catch (e) { /* abaikan */ }
                    }, 1200);
                }
            } catch (e) { /* abaikan */ }
        }""")

# ---------- 10. removeRabRow: izinkan kosong ----------
rep("""        function removeRabRow(id) {
            if (appState.rabItems.length <= 1) {
                showToast('Minimal harus terdapat 1 item dalam RAB', 'error');
                return;
            }""",
    """        function removeRabRow(id) {""")

# ---------- 11. renderRabTable: empty-state + margin analysis hooks ----------
rep("""            appState.rabItems.forEach((item, index) => {""",
    """            if (!appState.rabItems || appState.rabItems.length === 0) {
                tbody.innerHTML = '<tr><td colspan="8" class="py-10 px-4 text-center text-slate-400 text-xs">Tabel masih kosong. Tambahkan item lewat form di bawah, Template MEP, atau Load RAB dari file.</td></tr>';
            }

            appState.rabItems.forEach((item, index) => {""")

rep("""            // Apply internal modal column visibility state
            applyModalColumnVisibility();
        }""",
    """            // Apply internal modal column visibility state
            applyModalColumnVisibility();
            updateRabMarginAnalysis(totalModalAll, totalProfitAll, totalTaxAll, grandTotalRab);
        }

        function updateRabMarginAnalysis(totalModalAll, totalProfitAll, totalTaxAll, grandTotalRab) {
            const set = (id, v) => { const el = document.getElementById(id); if (el) el.innerText = v; };
            const profitAfterMargin = Number(totalProfitAll) || 0;
            const taxAll = Number(totalTaxAll) || 0;
            const modalAll = Number(totalModalAll) || 0;
            const afterMargin = modalAll + profitAfterMargin;
            const netProfit = afterMargin - taxAll - modalAll;
            const marginPct = modalAll > 0 ? (netProfit / modalAll) * 100 : 0;
            const minPct = Number(appState.marginMinPct != null ? appState.marginMinPct : 10) || 0;
            set('rab-ma-modal', formatRupiah(modalAll));
            set('rab-ma-after-margin', formatRupiah(afterMargin));
            set('rab-ma-tax', formatRupiah(taxAll));
            set('rab-ma-net', formatRupiah(netProfit));
            const badge = document.getElementById('rab-margin-badge');
            const note = document.getElementById('rab-margin-note');
            const minEl = document.getElementById('rab-margin-min');
            if (minEl && document.activeElement !== minEl) minEl.value = minPct;
            if (badge) {
                if (modalAll <= 0 || grandTotalRab <= 0) { badge.className = 'badge-status self-start'; badge.innerText = 'Belum ada item'; }
                else if (netProfit < 0) { badge.className = 'badge-warn self-start'; badge.innerText = 'RUGI setelah pajak'; }
                else if (marginPct < minPct) { badge.className = 'badge-warn self-start'; badge.innerText = 'Di bawah batas minimum'; }
                else { badge.className = 'badge-ok self-start'; badge.innerText = 'Margin aman'; }
            }
            if (note) {
                note.innerText = modalAll > 0
                    ? `Margin bersih setelah pajak: ${marginPct.toFixed(1)}% dari modal (batas minimum ${minPct}%).`
                    : 'Tambahkan item RAB untuk melihat analisis margin.';
            }
        }

        function updateMarginMin() {
            const v = Math.max(0, parseFloat(document.getElementById('rab-margin-min').value) || 0);
            appState.marginMinPct = v;
            saveAppState();
            renderRabTable();
        }""")

# ---------- 12. pull ke invoice: guard kosong ----------
rep("""        function pullRabItemsToInvoice() {
            ensureInvoiceData();""",
    """        function pullRabItemsToInvoice() {
            if (!appState.rabItems || appState.rabItems.length === 0) {
                showToast('Tabel RAB masih kosong. Tambah item dulu atau gunakan Load RAB dari File.', 'error');
                return;
            }
            ensureInvoiceData();""")

# ---------- 13. tax history: tambah field bulan untuk rekap ----------
rep("""            appState.taxHistory.unshift({
                id: 'hist-' + Date.now(),
                time: nowStr,""",
    """            appState.taxHistory.unshift({
                id: 'hist-' + Date.now(),
                month: new Date().toISOString().slice(0, 7),
                time: nowStr,""")

# ---------- 14. printSpecificDoc: Electron PDF satu klik bila tersedia ----------
rep("""        function printSpecificDoc(modeClass) {
            document.body.classList.add(modeClass);
            window.print();
            setTimeout(() => {
                document.body.classList.remove(modeClass);
            }, 400);
        }""",
    """        async function printSpecificDoc(modeClass) {
            document.body.classList.add(modeClass);
            try {
                if (window.thtApi && window.thtApi.printToPdf) {
                    const label = modeClass === 'print-invoice-only' ? 'Invoice' : (modeClass === 'print-faktur-only' ? 'FakturPajak' : 'Dokumen');
                    const res = await window.thtApi.printToPdf({ defaultName: label + '_CV-Tri-Hasta-Tunggalindo_' + (appState.invoiceData.noInv || '').replace(/\\//g, '-') + '.pdf' });
                    if (res && res.saved) { showToast('PDF berhasil disimpan', 'success'); return; }
                    if (res && !res.saved) { /* dibatalkan user */ return; }
                }
            } catch (e) { /* fallback ke dialog cetak browser */ }
            window.print();
            setTimeout(() => {
                document.body.classList.remove(modeClass);
            }, 400);
        }

        async function saveRabPdf() {
            document.body.classList.remove('print-invoice-only', 'print-faktur-only');
            try {
                if (window.thtApi && window.thtApi.printToPdf) {
                    const res = await window.thtApi.printToPdf({ defaultName: 'RAB_CV-Tri-Hasta-Tunggalindo_' + (appState.rabMeta.nomor || '').replace(/\\//g, '-') + '.pdf' });
                    if (res && res.saved) { showToast('PDF RAB berhasil disimpan', 'success'); return; }
                    if (res && !res.saved) return;
                }
            } catch (e) { /* fallback */ }
            window.print();
        }""")

# ---------- 15. init: render proyek + rekap + datalist ----------
rep("""            populateNegoDiscountDropdown();
            syncRabToNegotiation(false);
            calculateTerminSchedule();
            renderChecklist();
        });""",
    """            populateNegoDiscountDropdown();
            syncRabToNegotiation(false);
            calculateTerminSchedule();
            renderChecklist();
            renderProjects();
            refreshPriceDatalist();
        });""")

# ---------- 16. Blok JS besar sebelum INITIALIZATION ----------
BIG_JS = r"""
        // =====================================================================
        // IMPROVE 1: DATABASE HARGA SATUAN + TEMPLATE LISTRIK LENGKAP
        // =====================================================================
        const DEFAULT_PRICE_DB = [
            { nama: 'Kabel NYY 4x16 mm2 Supreme + Conduit PVC & Aksesoris Terpasang', satuan: 'Meter', modalAwal: 145000 },
            { nama: 'Kabel NYM 3x2,5 mm2 + Pipa Conduit PVC Terpasang', satuan: 'Meter', modalAwal: 38500 },
            { nama: 'Kabel UTP Cat6 Outdoor + Pipa Conduit Terpasang', satuan: 'Meter', modalAwal: 18500 },
            { nama: 'Kabel Serat Optik / FO Single Mode 12 Core Terpasang', satuan: 'Meter', modalAwal: 14500 },
            { nama: 'Box Panel MDP 3 Phase 250A Plat 2mm IP55 Lengkap', satuan: 'Unit', modalAwal: 18500000 },
            { nama: 'Box Panel SDP 3 Phase 100A Lengkap', satuan: 'Unit', modalAwal: 9800000 },
            { nama: 'Panel ATS-AMF 100A + Generator Set Interface', satuan: 'Unit', modalAwal: 22500000 },
            { nama: 'MCB 3 Phase 63A Schneider / Setara Terpasang', satuan: 'Unit', modalAwal: 1450000 },
            { nama: 'MCCB 3 Phase 100A + Pengkabelan Panel Terpasang', satuan: 'Unit', modalAwal: 3850000 },
            { nama: 'ELCB / RCCB 4P 63A 30mA Terpasang', satuan: 'Unit', modalAwal: 1250000 },
            { nama: 'Kontaktor 3P + Thermal Overload Relay Terpasang', satuan: 'Unit', modalAwal: 1850000 },
            { nama: 'Stop Kontak Wall Outlet 2 Gang + Box Tanam Terpasang', satuan: 'Unit', modalAwal: 85000 },
            { nama: 'Saklar Tunggal + Box Tanam Terpasang', satuan: 'Unit', modalAwal: 65000 },
            { nama: 'Lampu LED Panel 18W + Fitting Terpasang', satuan: 'Unit', modalAwal: 165000 },
            { nama: 'Lampu Downlight LED 12W Terpasang', satuan: 'Unit', modalAwal: 95000 },
            { nama: 'Lampu Jalan / PJU LED 60W + Tiang Terpasang', satuan: 'Unit', modalAwal: 2850000 },
            { nama: 'Grounding Rod Copper Clad + Bak Kontrol + Kabel BC Terpasang', satuan: 'Titik', modalAwal: 1650000 },
            { nama: 'Jasa Pengujian Tahanan Isolasi (Megger) + Laporan Uji', satuan: 'Paket', modalAwal: 3250000 },
            { nama: 'Jasa Uji Grounding + Laporan & Sertifikat', satuan: 'Paket', modalAwal: 1750000 },
            { nama: 'Tray Kabel Galvanis 100mm + Aksesoris Terpasang', satuan: 'Meter', modalAwal: 125000 },
            { nama: 'Trunking PVC 50x50mm Terpasang', satuan: 'Meter', modalAwal: 68500 },
            { nama: 'Pipa Conduit PVC AW 20mm Terpasang', satuan: 'Meter', modalAwal: 28500 },
            { nama: 'Dus Box Panel / Junction Box Terpasang', satuan: 'Unit', modalAwal: 185000 },
            { nama: 'Trafo Distribusi 250 kVA Terpasang', satuan: 'Unit', modalAwal: 87500000 },
            { nama: 'Genset Diesel 100 kVA + Panel AMF Terpasang', satuan: 'Unit', modalAwal: 145000000 },
            { nama: 'Kubikel Panel Tegangan Menengah 20kV Terpasang', satuan: 'Unit', modalAwal: 64500000 },
            { nama: 'Arrester + Fuse Cut Out 20kV Terpasang', satuan: 'Set', modalAwal: 4850000 },
            { nama: 'Jasa Instalasi Titik Listrik (Titik Lampu/Stop Kontak)', satuan: 'Titik', modalAwal: 285000 },
            { nama: 'Jasa Terminasi & Pengkabelan Panel Per Set', satuan: 'Set', modalAwal: 1500000 },
            { nama: 'Jasa Penarikan Kabel Feeder Per Meter', satuan: 'Meter', modalAwal: 35000 },
            { nama: 'IP Camera Outdoor 4MP PoE Weatherproof IP67 + Bracket', satuan: 'Unit', modalAwal: 1150000 },
            { nama: 'NVR 8 Channel PoE Built-in + HDD Surveillance 2TB', satuan: 'Set', modalAwal: 3400000 },
            { nama: 'Unit AC Cassette Inverter 3 PK R32 + Instalasi', satuan: 'Unit', modalAwal: 16200000 },
            { nama: 'AC Split Wall 1 PK Inverter R32 + Instalasi', satuan: 'Unit', modalAwal: 4850000 },
            { nama: 'Pompa Booster Centrifugal Stainless 1.5 kW + Panel Kontrol', satuan: 'Set', modalAwal: 8750000 },
            { nama: 'Jasa Instalasi, Terminasi, Konfigurasi & Uji Commissioning', satuan: 'Ls', modalAwal: 3500000 },
        ];

        function getPriceDb() {
            if (!Array.isArray(appState.priceDb) || appState.priceDb.length === 0) {
                appState.priceDb = JSON.parse(JSON.stringify(DEFAULT_PRICE_DB));
            }
            return appState.priceDb;
        }

        function refreshPriceDatalist() {
            const dl = document.getElementById('tht-price-datalist');
            if (!dl) return;
            dl.innerHTML = getPriceDb().map(p => `<option value="${escapeHtmlText(p.nama)}" data-satuan="${escapeHtmlText(p.satuan)}" data-modal="${Number(p.modalAwal) || 0}"></option>`).join('');
        }

        function savePriceDbToState(db) {
            appState.priceDb = db;
            saveAppState();
            refreshPriceDatalist();
        }

        function openPriceDbModal() {
            const db = getPriceDb();
            const rows = db.map((p, i) => `
                <div class="grid grid-cols-12 gap-2 items-center p-2 rounded-lg border border-slate-200 bg-slate-50/70">
                    <input type="text" value="${escapeHtmlText(p.nama)}" onchange="updatePriceDbRow(${i}, 'nama', this.value)" class="col-span-6 px-2 py-1.5 rounded-lg border border-slate-300 text-xs font-semibold bg-white" placeholder="Uraian">
                    <input type="text" value="${escapeHtmlText(p.satuan)}" onchange="updatePriceDbRow(${i}, 'satuan', this.value)" class="col-span-2 px-2 py-1.5 rounded-lg border border-slate-300 text-xs font-semibold bg-white text-center" placeholder="Satuan">
                    <input type="number" value="${Number(p.modalAwal) || 0}" min="0" step="100" onchange="updatePriceDbRow(${i}, 'modalAwal', Number(this.value))" class="col-span-3 px-2 py-1.5 rounded-lg border border-amber-300 text-xs font-mono font-bold bg-white text-right" placeholder="Modal">
                    <button type="button" onclick="removePriceDbRow(${i})" class="col-span-1 btn btn-xs btn-danger justify-center"><i class="fa-solid fa-trash-can"></i></button>
                </div>`).join('');
            document.getElementById('modal-title').innerText = 'Database Harga Satuan — CV. TRI HASTA TUNGGALINDO';
            document.getElementById('modal-body').innerHTML = `<div class="space-y-2">${rows || '<p class="text-xs text-slate-400 text-center py-6">Database kosong.</p>'}</div>`;
            document.getElementById('modal-footer').innerHTML = `
                <button type="button" onclick="addPriceDbRow()" class="btn btn-sm btn-amber mr-auto"><i class="fa-solid fa-plus"></i> Baris Baru</button>
                <button type="button" onclick="resetPriceDb()" class="btn btn-sm btn-secondary">Reset Default</button>
                <button type="button" onclick="closeConfirmModal()" class="btn btn-sm btn-primary">Selesai</button>`;
            document.getElementById('custom-modal').classList.remove('hidden');
        }

        function updatePriceDbRow(i, field, val) {
            const db = getPriceDb();
            if (!db[i]) return;
            db[i][field] = field === 'modalAwal' ? Math.max(0, Number(val) || 0) : val;
            savePriceDbToState(db);
        }

        function removePriceDbRow(i) {
            const db = getPriceDb().filter((_, idx) => idx !== i);
            savePriceDbToState(db);
            openPriceDbModal();
        }

        function addPriceDbRow() {
            const db = getPriceDb();
            db.push({ nama: 'Item Baru', satuan: 'Unit', modalAwal: 0 });
            savePriceDbToState(db);
            openPriceDbModal();
        }

        function resetPriceDb() {
            openConfirmModal('Reset Database Harga', '<p>Seluruh isi database harga satuan akan diganti dengan daftar default. Lanjutkan?</p>', () => {
                savePriceDbToState(JSON.parse(JSON.stringify(DEFAULT_PRICE_DB)));
                showToast('Database harga direset ke default', 'info');
            });
        }

        // Template listrik lengkap (dipakai modal Template MEP)
        const ELECTRIC_TEMPLATES = [
            { nama: 'Kabel NYY 4x16 mm2 Supreme + Conduit PVC & Aksesoris Terpasang', qty: 50, satuan: 'Meter', modalAwal: 145000 },
            { nama: 'Box Panel MDP 3 Phase 250A Plat 2mm IP55 Lengkap', qty: 1, satuan: 'Unit', modalAwal: 18500000 },
            { nama: 'Box Panel SDP 3 Phase 100A Lengkap', qty: 1, satuan: 'Unit', modalAwal: 9800000 },
            { nama: 'Panel ATS-AMF 100A + Generator Set Interface', qty: 1, satuan: 'Unit', modalAwal: 22500000 },
            { nama: 'Trafo Distribusi 250 kVA Terpasang', qty: 1, satuan: 'Unit', modalAwal: 87500000 },
            { nama: 'Genset Diesel 100 kVA + Panel AMF Terpasang', qty: 1, satuan: 'Unit', modalAwal: 145000000 },
            { nama: 'Kubikel Panel Tegangan Menengah 20kV Terpasang', qty: 1, satuan: 'Unit', modalAwal: 64500000 },
            { nama: 'MCB 3 Phase 63A Schneider / Setara Terpasang', qty: 3, satuan: 'Unit', modalAwal: 1450000 },
            { nama: 'MCCB 3 Phase 100A + Pengkabelan Panel Terpasang', qty: 1, satuan: 'Unit', modalAwal: 3850000 },
            { nama: 'ELCB / RCCB 4P 63A 30mA Terpasang', qty: 2, satuan: 'Unit', modalAwal: 1250000 },
            { nama: 'Kontaktor 3P + Thermal Overload Relay Terpasang', qty: 1, satuan: 'Unit', modalAwal: 1850000 },
            { nama: 'Stop Kontak Wall Outlet 2 Gang + Box Tanam Terpasang', qty: 20, satuan: 'Unit', modalAwal: 85000 },
            { nama: 'Saklar Tunggal + Box Tanam Terpasang', qty: 15, satuan: 'Unit', modalAwal: 65000 },
            { nama: 'Lampu LED Panel 18W + Fitting Terpasang', qty: 12, satuan: 'Unit', modalAwal: 165000 },
            { nama: 'Lampu Downlight LED 12W Terpasang', qty: 20, satuan: 'Unit', modalAwal: 95000 },
            { nama: 'Lampu Jalan / PJU LED 60W + Tiang Terpasang', qty: 4, satuan: 'Unit', modalAwal: 2850000 },
            { nama: 'Grounding Rod Copper Clad + Bak Kontrol + Kabel BC Terpasang', qty: 3, satuan: 'Titik', modalAwal: 1650000 },
            { nama: 'Jasa Pengujian Tahanan Isolasi (Megger) + Laporan Uji', qty: 1, satuan: 'Paket', modalAwal: 3250000 },
            { nama: 'Jasa Uji Grounding + Laporan & Sertifikat', qty: 1, satuan: 'Paket', modalAwal: 1750000 },
            { nama: 'Tray Kabel Galvanis 100mm + Aksesoris Terpasang', qty: 30, satuan: 'Meter', modalAwal: 125000 },
            { nama: 'Trunking PVC 50x50mm Terpasang', qty: 40, satuan: 'Meter', modalAwal: 68500 },
            { nama: 'Kabel NYM 3x2,5 mm2 + Pipa Conduit PVC Terpasang', qty: 250, satuan: 'Meter', modalAwal: 38500 },
            { nama: 'Kabel UTP Cat6 Outdoor + Pipa Conduit Terpasang', qty: 250, satuan: 'Meter', modalAwal: 18500 },
            { nama: 'Jasa Instalasi Titik Listrik (Titik Lampu/Stop Kontak)', qty: 35, satuan: 'Titik', modalAwal: 285000 },
            { nama: 'Jasa Terminasi & Pengkabelan Panel Per Set', qty: 1, satuan: 'Set', modalAwal: 1500000 },
        ];

        function openElectricTemplateModal() { openMepPresetModal('electric'); }

        // =====================================================================
        // FORM INPUT RAB (di bawah tabel) — sel tabel tetap editable
        // =====================================================================
        function lookupPriceDbByName(nama) {
            const q = String(nama || '').trim().toLowerCase();
            if (!q) return null;
            return getPriceDb().find(p => p.nama.toLowerCase() === q) || null;
        }

        function submitRabForm() {
            const namaEl = document.getElementById('rab-form-nama');
            const qtyEl = document.getElementById('rab-form-qty');
            const satuanEl = document.getElementById('rab-form-satuan');
            const modalEl = document.getElementById('rab-form-modal');
            const hint = document.getElementById('rab-form-hint');
            const nama = (namaEl.value || '').trim();
            let invalid = false;
            [namaEl, qtyEl, satuanEl, modalEl].forEach(el => el.classList.remove('tht-invalid'));
            if (!nama) { namaEl.classList.add('tht-invalid'); invalid = true; }
            const qty = parseFloat(qtyEl.value);
            if (!(qty > 0)) { qtyEl.classList.add('tht-invalid'); invalid = true; }
            if (!(satuanEl.value || '').trim()) { satuanEl.classList.add('tht-invalid'); invalid = true; }
            const modal = Math.max(0, Number(modalEl.value) || 0);
            if (!(modal > 0)) { modalEl.classList.add('tht-invalid'); invalid = true; }
            if (invalid) {
                if (hint) hint.innerText = 'Periksa kembali: uraian, volume, satuan & harga satuan awal wajib diisi.';
                showToast('Form belum lengkap — periksa kolom bertanda merah', 'error');
                return;
            }
            appState.rabItems.push({ id: 'item-' + Date.now() + '-' + Math.floor(Math.random() * 1000), nama, qty, satuan: satuanEl.value.trim(), modalAwal: modal });
            saveAppState();
            renderRabTable();
            syncRabToNegotiation(false);
            calculateTerminSchedule();
            namaEl.value = ''; qtyEl.value = 1; satuanEl.value = 'Unit'; modalEl.value = 0;
            if (hint) hint.innerText = 'Item ditambahkan. Ulangi untuk item berikutnya, atau edit langsung sel tabel.';
            showToast('Item RAB ditambahkan dari form', 'success');
            namaEl.focus();
        }

        // =====================================================================
        // IMPROVE 3: EXPORT EXCEL (.xlsx) + PDF SATU KLIK
        // =====================================================================
        function _thtFileName(base) {
            return base.replace(/[\\/:*?"<>|]/g, '-');
        }

        function _downloadBlob(blob, filename) {
            const url = URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url; a.download = filename;
            document.body.appendChild(a); a.click(); a.remove();
            setTimeout(() => URL.revokeObjectURL(url), 1000);
        }

        async function _saveViaElectronOrDownload(blob, filename, filters) {
            try {
                if (window.thtApi && window.thtApi.saveFile) {
                    const buf = Array.from(new Uint8Array(await blob.arrayBuffer()));
                    const res = await window.thtApi.saveFile({ defaultName: filename, filters, buffer: buf });
                    return !!(res && res.saved);
                }
            } catch (e) { /* fallback download browser */ }
            _downloadBlob(blob, filename);
            return true;
        }

        function _rabExportRows() {
            return appState.rabItems.map((item, idx) => {
                const calc = calculateRabUnitSellingPrice(item.modalAwal);
                return [idx + 1, item.nama, item.qty, item.satuan, Number(item.modalAwal) || 0, calc.hargaSatuanRab, (Number(item.qty) || 0) * calc.hargaSatuanRab];
            });
        }

        async function exportRabToExcel(target) {
            const isInvoice = target === 'invoice';
            ensureInvoiceData();
            let fname, sheetName, rows, footerRows;
            if (isInvoice) {
                const d = appState.invoiceData;
                const ppnRate = d.ppnRate / 100, pphRate = d.pphRate / 100;
                rows = d.items.map((item, idx) => {
                    const rawUnit = Number(item.hargaSatuan) || 0;
                    const dppUnit = (d.priceMode === 'inclusive' && ppnRate > 0) ? Math.round(rawUnit / (1 + ppnRate)) : rawUnit;
                    return [idx + 1, item.nama + ' (' + item.qty + ' ' + item.satuan + ')', item.qty, item.satuan, dppUnit, item.qty * dppUnit];
                });
                const totalDpp = rows.reduce((s, r) => s + r[5], 0);
                const totalPpn = Math.round(totalDpp * ppnRate);
                const totalPph = Math.round(totalDpp * pphRate);
                footerRows = [['', '', '', '', 'DPP', totalDpp], ['', '', '', '', 'PPN (' + d.ppnRate + '%)', totalPpn], ['', '', '', '', 'PPh (' + d.pphRate + '%)', -totalPph], ['', '', '', '', 'GRAND TOTAL', totalDpp + totalPpn - totalPph]];
                fname = 'Invoice_CV-Tri-Hasta-Tunggalindo_' + _thtFileName(d.noInv || 'Invoice') + '.xlsx';
                sheetName = 'Invoice';
            } else {
                rows = _rabExportRows();
                const grand = rows.reduce((s, r) => s + r[6], 0);
                footerRows = [['', '', '', '', '', 'TOTAL RAB', grand]];
                fname = 'RAB_CV-Tri-Hasta-Tunggalindo_' + _thtFileName(appState.rabMeta.nomor || 'RAB') + '.xlsx';
                sheetName = 'RAB';
            }
            try {
                if (typeof XLSX === 'undefined') throw new Error('XLSX tidak termuat');
                const aoa = isInvoice
                    ? [['CV. TRI HASTA TUNGGALINDO'], ['INVOICE — ' + (appState.invoiceData.noInv || '')], [], ['No', 'Deskripsi', 'Volume', 'Satuan', 'Harga Satuan (DPP)', 'Jumlah (Rp)'], ...rows, [], ...footerRows]
                    : [['CV. TRI HASTA TUNGGALINDO'], ['RENCANA ANGGARAN BIAYA (RAB) — ' + (appState.rabMeta.nomor || '')], [], ['No', 'Uraian Barang / Pekerjaan', 'Volume', 'Satuan', 'Harga Satuan Awal (Modal)', 'Harga Satuan RAB', 'Jumlah Harga RAB'], ...rows, [], ...footerRows];
                const ws = XLSX.utils.aoa_to_sheet(aoa);
                ws['!cols'] = [{ wch: 5 }, { wch: 70 }, { wch: 10 }, { wch: 10 }, { wch: 22 }, { wch: 22 }, { wch: 22 }];
                const wb = XLSX.utils.book_new();
                XLSX.utils.book_append_sheet(wb, ws, sheetName);
                const out = XLSX.write(wb, { bookType: 'xlsx', type: 'array' });
                const blob = new Blob([out], { type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' });
                const ok = await _saveViaElectronOrDownload(blob, fname, [{ name: 'Excel', extensions: ['xlsx'] }]);
                if (ok) showToast('File Excel berhasil disimpan', 'success');
            } catch (e) {
                console.error('exportRabToExcel', e);
                showToast('Gagal membuat Excel: ' + (e.message || e), 'error');
            }
        }

        // =====================================================================
        // IMPROVE 5: BACKUP / RESTORE JSON + REKAP PROYEK
        // =====================================================================
        async function exportBackupJson() {
            const payload = { app: 'kalkulator-pajak-rab-tht', version: 1, exportedAt: new Date().toISOString(), state: JSON.parse(JSON.stringify(appState)) };
            const text = JSON.stringify(payload, null, 2);
            const fname = 'Backup_KalkulatorPajakRAB_' + _thtFileName(new Date().toISOString().slice(0, 19).replace(/[:T]/g, '-')) + '.json';
            try {
                const ok = await _saveViaElectronOrDownload(new Blob([text], { type: 'application/json' }), fname, [{ name: 'JSON', extensions: ['json'] }]);
                if (ok) showToast('Backup JSON berhasil disimpan', 'success');
            } catch (e) { showToast('Gagal menyimpan backup', 'error'); }
        }

        function importBackupJson(input) {
            const file = input.files && input.files[0];
            input.value = '';
            if (!file) return;
            const reader = new FileReader();
            reader.onload = () => {
                try {
                    const parsed = JSON.parse(String(reader.result || ''));
                    const incoming = parsed && parsed.state ? parsed.state : parsed;
                    if (!incoming || typeof incoming !== 'object') throw new Error('format tidak dikenal');
                    appState = Object.assign(JSON.parse(JSON.stringify(defaultState)), incoming);
                    appState.rabDbMigratedEmpty = true;
                    saveAppState();
                    loadRabMetaToInputs(); renderRabTable(); loadInvoiceToInputs(); renderInvoiceAndFaktur();
                    renderChecklist(); renderProjects(); refreshPriceDatalist();
                    syncRabToNegotiation(false); calculateTerminSchedule(); renderTaxHistory();
                    showToast('Restore backup berhasil', 'success');
                } catch (e) { showToast('File backup tidak valid: ' + (e.message || e), 'error'); }
            };
            reader.readAsText(file);
        }

        const PROJECT_STATUSES = [
            { key: 'draft', label: 'Draft' },
            { key: 'terkirim', label: 'Terkirim' },
            { key: 'disetujui', label: 'Disetujui' },
            { key: 'selesai', label: 'Selesai' },
            { key: 'dibayar', label: 'Dibayar' },
        ];

        function _projectStatusLabel(key) {
            const s = PROJECT_STATUSES.find(x => x.key === key);
            return s ? s.label : 'Draft';
        }

        function _currentRabGrandTotal() {
            return appState.rabItems.reduce((s, item) => s + (Number(item.qty) || 0) * calculateRabUnitSellingPrice(item.modalAwal).hargaSatuanRab, 0);
        }

        function addProjectRecord() {
            if (!Array.isArray(appState.projects)) appState.projects = [];
            const klien = (document.getElementById('proj-klien').value || '').trim();
            const nama = (document.getElementById('proj-nama').value || (appState.rabMeta.proyek || '')).trim();
            if (!klien && !nama) { showToast('Isi klien atau nama proyek terlebih dahulu', 'error'); return; }
            appState.projects.unshift({
                id: 'proj-' + Date.now(),
                klien: klien || (appState.rabMeta.klien || ''),
                nama: nama || (appState.rabMeta.proyek || ''),
                tanggal: (document.getElementById('proj-tanggal').value || '').trim() || (appState.rabMeta.tanggal || ''),
                status: document.getElementById('proj-status').value || 'draft',
                nilai: _currentRabGrandTotal(),
            });
            saveAppState();
            renderProjects();
            showToast('Proyek tersimpan di rekap', 'success');
        }

        function updateProjectStatus(id, status) {
            (appState.projects || []).forEach(p => { if (p.id === id) p.status = status; });
            saveAppState();
            renderProjects();
        }

        function removeProjectRecord(id) {
            appState.projects = (appState.projects || []).filter(p => p.id !== id);
            saveAppState();
            renderProjects();
            showToast('Proyek dihapus dari rekap', 'info');
        }

        function renderProjects() {
            if (!Array.isArray(appState.projects)) appState.projects = [];
            const tbody = document.getElementById('projects-tbody');
            const empty = document.getElementById('projects-empty');
            const cards = document.getElementById('project-summary-cards');
            if (cards) {
                cards.innerHTML = PROJECT_STATUSES.map(s => {
                    const list = appState.projects.filter(p => p.status === s.key);
                    const total = list.reduce((sum, p) => sum + (Number(p.nilai) || 0), 0);
                    return `<div class="bg-slate-50 border border-slate-200 rounded-2xl p-3"><span class="badge-status st-${s.key}">${s.label}</span><div class="font-mono font-extrabold text-slate-900 mt-1.5">${formatRupiah(total)}</div><div class="text-[11px] text-slate-500">${list.length} proyek</div></div>`;
                }).join('');
            }
            if (!tbody) return;
            tbody.innerHTML = '';
            if (empty) empty.classList.toggle('hidden', appState.projects.length > 0);
            appState.projects.forEach(p => {
                const tr = document.createElement('tr');
                tr.className = 'hover:bg-slate-50/70 align-top';
                const statusOpts = PROJECT_STATUSES.map(s => `<option value="${s.key}" ${p.status === s.key ? 'selected' : ''}>${s.label}</option>`).join('');
                tr.innerHTML = `
                    <td class="border border-slate-300 py-2.5 px-3 font-semibold text-slate-900 wrap-cell">${escapeHtmlText(p.klien)}</td>
                    <td class="border border-slate-300 py-2.5 px-3 text-slate-700 wrap-cell">${escapeHtmlText(p.nama)}</td>
                    <td class="border border-slate-300 py-2.5 px-2 text-center text-slate-600 whitespace-nowrap">${escapeHtmlText(p.tanggal)}</td>
                    <td class="border border-slate-300 py-2.5 px-2.5 text-right font-mono font-bold text-slate-900 wrap-cell">${formatRupiah(p.nilai)}</td>
                    <td class="border border-slate-300 py-2.5 px-2 text-center"><span class="badge-status st-${escapeHtmlText(p.status || 'draft')} mr-1">${_projectStatusLabel(p.status)}</span><select onchange="updateProjectStatus('${p.id}', this.value)" class="text-[11px] font-bold border border-slate-300 rounded-lg px-1.5 py-1 bg-white">${statusOpts}</select></td>
                    <td class="border border-slate-300 py-2.5 px-2 text-center"><button type="button" onclick="removeProjectRecord('${p.id}')" class="btn btn-xs btn-danger"><i class="fa-solid fa-trash-can"></i></button></td>`;
                tbody.appendChild(tr);
            });
            renderTaxRecapMonthly();
        }

        function renderTaxRecapMonthly() {
            const el = document.getElementById('tax-recap-monthly');
            if (!el) return;
            const hist = appState.taxHistory || [];
            if (hist.length === 0) { el.innerHTML = '<span class="text-slate-400">Belum ada riwayat pajak.</span>'; return; }
            const byMonth = {};
            hist.forEach(h => {
                const m = h.month || '—';
                if (!byMonth[m]) byMonth[m] = { count: 0, ppn: 0, pph: 0 };
                byMonth[m].count++;
                byMonth[m].ppn += Number(h.ppn) || 0;
                byMonth[m].pph += Number(h.pph) || 0;
            });
            el.innerHTML = Object.keys(byMonth).sort().reverse().map(m =>
                `<div class="flex flex-wrap items-center justify-between gap-2 py-2 border-b border-slate-100 last:border-0"><span class="font-bold text-slate-800">${escapeHtmlText(m)} <span class="font-normal text-slate-400">(${byMonth[m].count} perhitungan)</span></span><span class="font-mono">PPN <strong class="text-blue-700">${formatRupiah(byMonth[m].ppn)}</strong> · PPh <strong class="text-rose-600">${formatRupiah(byMonth[m].pph)}</strong></span></div>`
            ).join('');
        }

        // =====================================================================
        // LOAD RAB DARI FILE (PDF / CSV / XLSX / DOCX) -> TERIMA KE RAB / INVOICE
        // =====================================================================
        function openLoadRabModal(target) {
            window._loadRabTarget = target === 'invoice' ? 'invoice' : 'rab';
            const fileInput = document.getElementById('load-rab-file');
            if (fileInput) fileInput.value = '';
            _thtStagedRabRows = [];
            renderStagedRabPreview();
            document.getElementById('modal-title').innerText = 'Load RAB dari File (PDF / CSV / Excel / DOCX)';
            document.getElementById('modal-body').innerHTML = `
                <div class="space-y-3">
                    <p class="text-xs text-slate-500 leading-relaxed">Pilih file RAB dari Drive / penyimpanan perangkat. Isi akan diparsing lalu ditampilkan untuk diperiksa. Setelah yakin, klik <strong>Terima ke RAB</strong> atau <strong>Terima ke Invoice</strong> — baris tabel tetap bisa diedit sesudahnya.</p>
                    <label class="btn btn-sm btn-amber w-full justify-center cursor-pointer"><i class="fa-solid fa-folder-open"></i> Pilih File PDF / CSV / XLSX / DOCX<input type="file" id="load-rab-file" accept=".pdf,.csv,.tsv,.txt,.xlsx,.xls,.docx" class="hidden" onchange="handleLoadRabFile(this)"></label>
                    <p id="load-rab-status" class="text-[11px] text-slate-500">Belum ada file dipilih.</p>
                    <div id="load-rab-preview" class="max-h-[42vh] overflow-y-auto"></div>
                </div>`;
            document.getElementById('modal-footer').innerHTML = `
                <span class="text-[11px] text-slate-400 mr-auto">Hasil parse wajib diperiksa sebelum diterima.</span>
                <button type="button" onclick="acceptStagedRab('rab')" class="btn btn-sm btn-secondary">Terima ke RAB</button>
                <button type="button" onclick="acceptStagedRab('invoice')" class="btn btn-sm btn-success">Terima ke Invoice</button>
                <button type="button" onclick="closeConfirmModal()" class="btn btn-sm btn-primary">Tutup</button>`;
            document.getElementById('custom-modal').classList.remove('hidden');
        }

        function renderStagedRabPreview() {
            const el = document.getElementById('load-rab-preview');
            if (!el) return;
            if (!_thtStagedRabRows.length) { el.innerHTML = ''; return; }
            const rowsHtml = _thtStagedRabRows.map((r, i) => `
                <tr class="hover:bg-slate-50">
                    <td class="border border-slate-200 px-2 py-1.5 text-center">${i + 1}</td>
                    <td class="border border-slate-200 px-2 py-1.5"><input type="text" value="${escapeHtmlText(r.nama)}" onchange="_thtStagedRabRows[${i}].nama=this.value" class="w-full bg-transparent font-semibold text-slate-900"></td>
                    <td class="border border-slate-200 px-2 py-1.5 text-center"><input type="number" value="${r.qty}" step="any" onchange="_thtStagedRabRows[${i}].qty=Number(this.value)||0" class="w-16 bg-transparent text-center font-mono font-bold"></td>
                    <td class="border border-slate-200 px-2 py-1.5 text-center"><input type="text" value="${escapeHtmlText(r.satuan)}" onchange="_thtStagedRabRows[${i}].satuan=this.value" class="w-16 bg-transparent text-center"></td>
                    <td class="border border-slate-200 px-2 py-1.5 text-right"><input type="number" value="${r.modalAwal}" step="100" onchange="_thtStagedRabRows[${i}].modalAwal=Number(this.value)||0" class="w-28 bg-transparent text-right font-mono font-bold text-amber-800"></td>
                    <td class="border border-slate-200 px-2 py-1.5 text-center"><button type="button" onclick="_thtStagedRabRows.splice(${i},1);renderStagedRabPreview();" class="btn btn-xs btn-danger"><i class="fa-solid fa-trash-can"></i></button></td>
                </tr>`).join('');
            el.innerHTML = `<div class="table-responsive rounded-lg border border-slate-200"><table class="text-xs w-full">
                <thead><tr class="bg-slate-50 uppercase tracking-wide text-slate-500"><th class="border border-slate-200 px-2 py-2 text-center">No</th><th class="border border-slate-200 px-2 py-2">Uraian</th><th class="border border-slate-200 px-2 py-2 text-center">Vol</th><th class="border border-slate-200 px-2 py-2 text-center">Satuan</th><th class="border border-slate-200 px-2 py-2 text-right">Harga Satuan Awal</th><th class="border border-slate-200 px-2 py-2 text-center">Aksi</th></tr></thead>
                <tbody>${rowsHtml}</tbody></table></div>`;
        }

        function _setLoadRabStatus(msg) {
            const el = document.getElementById('load-rab-status');
            if (el) el.innerText = msg;
        }

        function _normalizeRabNumber(v) {
            if (typeof v === 'number') return Number.isFinite(v) ? v : 0;
            let s = String(v == null ? '' : v).replace(/Rp/gi, '').trim();
            if (!s) return 0;
            s = s.replace(/\s/g, '');
            if (/^-?\d{1,3}(\.\d{3})+(,\d+)?$/.test(s)) return Number(s.replace(/\./g, '').replace(',', '.')) || 0;
            if (/^-?\d+(,\d+)?$/.test(s)) return Number(s.replace(',', '.')) || 0;
            return Number(s.replace(/[^0-9.\-]/g, '')) || 0;
        }

        function _detectDelimiter(text) {
            const lines = text.split(/\r?\n/).filter(l => l.trim() !== '').slice(0, 8);
            if (!lines.length) return ',';
            const cands = [';', '\t', ',', '|'];
            let best = ',', bestScore = -1;
            cands.forEach(d => {
                const counts = lines.map(l => l.split(d).length - 1);
                const avg = counts.reduce((a, b) => a + b, 0) / Math.max(1, counts.length);
                if (avg > bestScore) { bestScore = avg; best = d; }
            });
            return best;
        }

        function _parseDelimitedText(text, delimiter) {
            const lines = text.replace(/^\uFEFF/, '').split(/\r?\n/);
            const rows = [];
            let cur = null;
            const splitLine = (line) => {
                const cells = [];
                let cell = '', quoted = false;
                for (let i = 0; i < line.length; i++) {
                    const ch = line[i];
                    if (quoted) {
                        if (ch === '"') {
                            if (line[i + 1] === '"') { cell += '"'; i++; }
                            else quoted = false;
                        } else cell += ch;
                    } else if (ch === '"') quoted = true;
                    else if (ch === delimiter) { cells.push(cell); cell = ''; }
                    else cell += ch;
                }
                cells.push(cell);
                return cells;
            };
            lines.forEach(line => {
                if (cur) {
                    cur.raw += '\n' + line;
                    if ((line.match(/"/g) || []).length % 2 === 0) { rows.push(splitLine(cur.raw)); cur = null; }
                    return;
                }
                if (line.trim() === '') return;
                if ((line.match(/"/g) || []).length % 2 === 1) { cur = { raw: line }; return; }
                rows.push(splitLine(line));
            });
            if (cur) rows.push(splitLine(cur.raw));
            return rows.filter(r => r.some(c => String(c).trim() !== ''));
        }

        function _mapTableRowsToRab(matrix) {
            const headerKeys = ['uraian', 'deskripsi', 'nama', 'pekerjaan', 'barang', 'item', 'keterangan', 'volume', 'qty', 'satuan', 'harga', 'modal', 'satuan awal', 'harga satuan'];
            let headerIdx = -1, col = { nama: -1, qty: -1, satuan: -1, modal: -1 };
            for (let r = 0; r < Math.min(matrix.length, 10); r++) {
                const row = (matrix[r] || []).map(c => String(c || '').toLowerCase());
                const found = { nama: -1, qty: -1, satuan: -1, modal: -1 };
                row.forEach((cell, ci) => {
                    if (found.nama === -1 && /(uraian|deskripsi|pekerjaan|nama barang|keterangan)/.test(cell)) found.nama = ci;
                    if (found.qty === -1 && /(volume|\bvol\b|qty)/.test(cell)) found.qty = ci;
                    if (found.satuan === -1 && /(satuan|\bsat\b)/.test(cell)) found.satuan = ci;
                    if (found.modal === -1 && /(harga satuan awal|modal|harga awal)/.test(cell)) found.modal = ci;
                });
                const score = Object.values(found).filter(v => v >= 0).length;
                if (score >= 2 && found.nama >= 0) { headerIdx = r; col = found; break; }
            }
            const startRow = headerIdx >= 0 ? headerIdx + 1 : 0;
            const out = [];
            for (let r = startRow; r < matrix.length; r++) {
                const row = matrix[r] || [];
                let nama, qty, satuan, modal;
                if (headerIdx >= 0) {
                    nama = String(row[col.nama] || '').trim().replace(/\s+/g, ' ');
                    qty = _normalizeRabNumber(row[col.qty]);
                    satuan = String(row[col.satuan] || '').trim();
                    modal = _normalizeRabNumber(row[col.modal]);
                    if (!(modal > 0) && col.modal === -1) {
                        // fallback: kolom harga terakhir yang berisi angka > 0
                        for (let ci = row.length - 1; ci >= 0; ci--) {
                            const v = _normalizeRabNumber(row[ci]);
                            if (v > 0 && ci !== col.nama) { modal = v; break; }
                        }
                    }
                } else {
                    // tanpa header: [No, Uraian, Vol, Satuan, Harga...]
                    nama = String(row[1] || row[0] || '').trim().replace(/\s+/g, ' ');
                    qty = _normalizeRabNumber(row[2]);
                    satuan = String(row[3] || '').trim();
                    modal = 0;
                    for (let ci = row.length - 1; ci >= 2; ci--) {
                        const v = _normalizeRabNumber(row[ci]);
                        if (v > 0) { modal = v; break; }
                    }
                }
                if (!nama || nama.length < 3) continue;
                if (/^(total|subtotal|jumlah|grand total|terbilang)/i.test(nama)) continue;
                if (!(qty > 0)) qty = 1;
                if (!satuan) satuan = 'Unit';
                out.push({ nama, qty, satuan, modalAwal: Math.max(0, modal || 0) });
            }
            return out;
        }

        async function _parseXlsxArrayBuffer(buf) {
            if (typeof XLSX === 'undefined') throw new Error('Library Excel (SheetJS) tidak termuat');
            const wb = XLSX.read(buf, { type: 'array' });
            const ws = wb.Sheets[wb.SheetNames[0]];
            const matrix = XLSX.utils.sheet_to_json(ws, { header: 1, defval: '', raw: true });
            return _mapTableRowsToRab(matrix);
        }

        async function _parseDocxArrayBuffer(buf) {
            if (typeof JSZip === 'undefined') throw new Error('Library ZIP (JSZip) tidak termuat');
            const zip = await JSZip.loadAsync(buf);
            const xmlFile = zip.file('word/document.xml');
            if (!xmlFile) throw new Error('word/document.xml tidak ditemukan dalam DOCX');
            const xml = await xmlFile.async('string');
            const doc = new DOMParser().parseFromString(xml, 'application/xml');
            const tables = doc.querySelectorAll('table');
            let matrix = [];
            if (tables.length) {
                tables.forEach(tbl => {
                    tbl.querySelectorAll('tr').forEach(tr => {
                        const cells = [];
                        tr.querySelectorAll('th, td').forEach(td => {
                            const ps = Array.from(td.querySelectorAll('p')).map(x => x.textContent.trim()).filter(Boolean);
                            cells.push((ps.length ? ps.join(' ') : td.textContent).replace(/\s+/g, ' ').trim());
                        });
                        if (cells.some(c => c !== '')) matrix.push(cells);
                    });
                });
            } else {
                const lines = Array.from(doc.querySelectorAll('p')).map(x => x.textContent.replace(/\s+/g, ' ').trim()).filter(Boolean);
                matrix = lines.map(l => l.split(/\t/).map(x => x.trim()));
                if (matrix.every(r => r.length < 2)) {
                    const out = [];
                    lines.forEach(l => {
                        const m = l.match(/^(.{3,80}?)\s+(\d+(?:[.,]\d+)?)\s+([A-Za-z]{1,12})\s+(?:Rp\s*)?([\d][\d.,]*)$/);
                        if (m) out.push({ nama: m[1].trim(), qty: _normalizeRabNumber(m[2]) || 1, satuan: m[3], modalAwal: _normalizeRabNumber(m[4]) });
                    });
                    return out;
                }
            }
            return _mapTableRowsToRab(matrix);
        }

        async function _parsePdfArrayBuffer(buf) {
            if (typeof pdfjsLib === 'undefined') throw new Error('Library PDF (PDF.js) tidak termuat');
            try { pdfjsLib.GlobalWorkerOptions.workerSrc = 'assets/vendor/lib/pdf.worker.min.js'; } catch (e) { /* abaikan */ }
            const pdf = await pdfjsLib.getDocument({ data: buf }).promise;
            let allLines = [];
            for (let pno = 1; pno <= pdf.numPages; pno++) {
                const page = await pdf.getPage(pno);
                const tc = await page.getTextContent();
                const byY = {};
                (tc.items || []).forEach(it => {
                    const y = Math.round((it.transform && it.transform[5]) || 0);
                    if (!byY[y]) byY[y] = [];
                    byY[y].push({ x: (it.transform && it.transform[4]) || 0, str: it.str || '' });
                });
                Object.keys(byY).map(Number).sort((a, b) => b - a).forEach(y => {
                    const line = byY[y].sort((a, b) => a.x - b.x).map(o => o.str).join(' ').replace(/\s+/g, ' ').trim();
                    if (line) allLines.push(line);
                });
            }
            const numericRe = /(?:Rp\s*)?(-?\d{1,3}(?:\.\d{3})+(?:,\d+)?|-?\d+(?:,\d+)?)\s*$/;
            const rows = [];
            allLines.forEach(line => {
                let m = line.match(numericRe);
                if (!m) return;
                const harga = _normalizeRabNumber(m[1]);
                if (!(harga > 0)) return;
                let rest = line.slice(0, line.length - m[0].length).trim();
                let qty = 1, satuan = 'Unit';
                const qm = rest.match(/^(.*?)\s+(\d+(?:[.,]\d+)?)\s+([A-Za-z]{1,12})$/);
                if (qm && qm[1].length >= 3) { rest = qm[1].trim(); qty = _normalizeRabNumber(qm[2]) || 1; satuan = qm[3]; }
                rest = rest.replace(/^\d+\.\s*/, '').trim();
                if (rest.length < 3) return;
                if (/^(total|subtotal|jumlah|grand total|terbilang)/i.test(rest)) return;
                rows.push({ nama: rest, qty, satuan, modalAwal: harga });
            });
            return rows;
        }

        async function handleLoadRabFile(input) {
            const file = input.files && input.files[0];
            if (!file) return;
            _setLoadRabStatus('Membaca file: ' + file.name + ' …');
            try {
                const buf = await file.arrayBuffer();
                const ext = (file.name.split('.').pop() || '').toLowerCase();
                let rows = [];
                if (ext === 'xlsx' || ext === 'xls') {
                    rows = await _parseXlsxArrayBuffer(buf);
                } else if (ext === 'docx') {
                    rows = await _parseDocxArrayBuffer(buf);
                } else if (ext === 'pdf') {
                    rows = await _parsePdfArrayBuffer(buf);
                } else {
                    let text = new TextDecoder('utf-8').decode(buf);
                    if (text.includes('\uFFFD')) {
                        try { text = new TextDecoder('windows-1252').decode(buf); } catch (e) { /* pakai utf-8 */ }
                    }
                    const delim = _detectDelimiter(text);
                    rows = _mapTableRowsToRab(_parseDelimitedText(text, delim));
                }
                _thtStagedRabRows = rows;
                renderStagedRabPreview();
                _setLoadRabStatus(rows.length
                    ? ('Berhasil membaca ' + rows.length + ' baris dari ' + file.name + '. Periksa & edit di tabel pratinjau, lalu pilih Terima ke RAB / Invoice.')
                    : ('Tidak ditemukan baris RAB yang bisa dibaca dari ' + file.name + '. Pastikan file berisi tabel uraian/volume/satuan/harga.'));
                if (rows.length) showToast(rows.length + ' baris RAB terbaca — silakan periksa', 'success');
            } catch (e) {
                console.error('handleLoadRabFile', e);
                _setLoadRabStatus('Gagal membaca file: ' + (e.message || e));
                showToast('Gagal membaca file RAB', 'error');
            }
        }

        function acceptStagedRab(target) {
            const rows = (_thtStagedRabRows || []).filter(r => (r.nama || '').trim().length >= 3);
            if (!rows.length) { showToast('Belum ada baris hasil Load RAB. Pilih file dulu.', 'error'); return; }
            const dest = (target === 'invoice' || window._loadRabTarget === 'invoice') && target !== 'rab' ? 'invoice' : 'rab';
            const finalDest = target || dest;
            if (finalDest === 'invoice') {
                ensureInvoiceData();
                const ppnRate = (Number(appState.rabSettings.ppnPct) || 0) / 100;
                const pphRate = (Number(appState.rabSettings.pphPct) || 0) / 100;
                const converted = rows.map((r, idx) => {
                    const calc = calculateRabUnitSellingPrice(r.modalAwal);
                    const dppSatuan = Math.round(calc.hargaSatuanRab / (1 + ppnRate + pphRate));
                    return { id: 'inv-file-' + idx + '-' + Date.now(), nama: r.nama, qty: Number(r.qty) || 1, satuan: r.satuan || 'Unit', hargaSatuan: dppSatuan };
                });
                appState.invoiceData.items = appState.invoiceData.items.concat(converted);
                appState.invoiceData.priceMode = 'dpp';
                saveAndRenderInvoice();
                showToast(converted.length + ' baris diterima ke Invoice & Faktur Pajak', 'success');
            } else {
                rows.forEach(r => appState.rabItems.push({ id: 'item-' + Date.now() + '-' + Math.floor(Math.random() * 10000), nama: r.nama, qty: Number(r.qty) || 1, satuan: r.satuan || 'Unit', modalAwal: Math.max(0, Number(r.modalAwal) || 0) }));
                saveAppState();
                renderRabTable();
                syncRabToNegotiation(false);
                calculateTerminSchedule();
                showToast(rows.length + ' baris diterima ke Pembuat RAB', 'success');
            }
            _thtStagedRabRows = [];
            renderStagedRabPreview();
            closeConfirmModal();
        }

"""

rep("""        // =====================================================================
        // INITIALIZATION
        // =====================================================================""",
    BIG_JS + """        // =====================================================================
        // INITIALIZATION
        // =====================================================================""")

# ---------- 17. ganti presets di openMepPresetModal dengan template listrik lengkap ----------
rep("""        function openMepPresetModal() {
            const presets = [
                { nama: 'Kabel Feeder NYYHY 4x16 mm2 Supreme + Conduit PVC High Impact & Aksesoris Terpasang', qty: 50, satuan: 'Meter', modalAwal: 145000 },
                { nama: 'Box Panel MDP (Main Distribution Panel) 3 Phase 250A Plat 2mm Powder Coating IP55 Lengkap', qty: 1, satuan: 'Unit', modalAwal: 18500000 },
                { nama: 'Jasa Pengujian Tahanan Isolasi (Megger Test Kyoritsu 3005A), Grounding & Laporan Uji K3 Listrik', qty: 1, satuan: 'Paket', modalAwal: 3250000 },
                { nama: 'Unit AC Cassette Inverter 3 PK R32 + Pipa Tembaga Hoda 0.81mm, Drain & Instalasi Terpasang', qty: 2, satuan: 'Unit', modalAwal: 16200000 },
                { nama: 'Pompa Booster Centrifugal Multistage Stainless 1.5 kW + Panel Kontrol Otomatis Pressure Switch', qty: 1, satuan: 'Set', modalAwal: 8750000 }
            ];""",
    """        function openMepPresetModal(kind) {
            const presets = (typeof ELECTRIC_TEMPLATES !== 'undefined' && ELECTRIC_TEMPLATES) ? ELECTRIC_TEMPLATES : [
                { nama: 'Kabel Feeder NYYHY 4x16 mm2 Supreme + Conduit PVC High Impact & Aksesoris Terpasang', qty: 50, satuan: 'Meter', modalAwal: 145000 },
                { nama: 'Box Panel MDP (Main Distribution Panel) 3 Phase 250A Plat 2mm Powder Coating IP55 Lengkap', qty: 1, satuan: 'Unit', modalAwal: 18500000 },
                { nama: 'Jasa Pengujian Tahanan Isolasi (Megger Test Kyoritsu 3005A), Grounding & Laporan Uji K3 Listrik', qty: 1, satuan: 'Paket', modalAwal: 3250000 },
                { nama: 'Unit AC Cassette Inverter 3 PK R32 + Pipa Tembaga Hoda 0.81mm, Drain & Instalasi Terpasang', qty: 2, satuan: 'Unit', modalAwal: 16200000 },
                { nama: 'Pompa Booster Centrifugal Multistage Stainless 1.5 kW + Panel Kontrol Otomatis Pressure Switch', qty: 1, satuan: 'Set', modalAwal: 8750000 }
            ];""")

rep("""            document.getElementById('modal-title').innerText = 'Template Cepat Item Pekerjaan & Material MEP';
            document.getElementById('modal-body').innerHTML = `<div class="space-y-2.5">${listHtml}</div>`;""",
    """            document.getElementById('modal-title').innerText = 'Template Cepat Item Pekerjaan & Material MEP — Listrik Lengkap';
            document.getElementById('modal-body').innerHTML = `<div class="space-y-2.5">
                <div class="flex items-center justify-between gap-2 pb-1">
                    <p class="text-[11px] text-slate-500">${presets.length} template pekerjaan listrik tersedia. Klik Tambahkan untuk memasukkan ke RAB.</p>
                    <button type="button" onclick="addAllElectricTemplates()" class="btn btn-xs btn-amber shrink-0"><i class="fa-solid fa-layer-group"></i> Tambah Semua</button>
                </div>
                ${listHtml}</div>`;""")

rep("""        function insertMepPresetItem(idx) {""",
    """        function addAllElectricTemplates() {
            const presets = (typeof ELECTRIC_TEMPLATES !== 'undefined' && ELECTRIC_TEMPLATES) || window._mepPresetsCache || [];
            if (!presets.length) { showToast('Template belum tersedia', 'error'); return; }
            presets.forEach(p => appState.rabItems.push({ id: 'item-' + Date.now() + '-' + Math.floor(Math.random() * 100000), nama: p.nama, qty: p.qty, satuan: p.satuan, modalAwal: p.modalAwal }));
            saveAppState();
            renderRabTable();
            syncRabToNegotiation(false);
            calculateTerminSchedule();
            showToast(presets.length + ' template listrik ditambahkan ke RAB', 'success');
            closeConfirmModal();
        }

        function insertMepPresetItem(idx) {""")

# ---------- 18. form blur: saran database mengisi harga/satuan ----------
rep("""        function submitRabForm() {""",
    """        function _rabFormSuggestFromDb() {
            const namaEl = document.getElementById('rab-form-nama');
            if (!namaEl) return;
            const hit = lookupPriceDbByName(namaEl.value);
            if (hit) {
                document.getElementById('rab-form-satuan').value = hit.satuan || 'Unit';
                document.getElementById('rab-form-modal').value = Number(hit.modalAwal) || 0;
                const hint = document.getElementById('rab-form-hint');
                if (hint) hint.innerText = 'Saran database dipakai: ' + hit.nama + ' — harga satuan awal ' + formatRupiah(hit.modalAwal) + '.';
            }
        }

        function submitRabForm() {""")

rep("""            namaEl.focus();
        }""",
    """            namaEl.focus();
        }

        document.addEventListener('change', function (e) {
            if (e.target && e.target.id === 'rab-form-nama') _rabFormSuggestFromDb();
        });""")

out = txt.replace('\n', eol)
p.write_bytes(out.encode('utf-8'))
print('patched OK bytes:', len(out.encode('utf-8')), 'eol:', repr(eol))
