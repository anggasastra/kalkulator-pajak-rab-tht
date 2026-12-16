# Patch v1.4.0 - export Excel kop+tabel rapi, PDF proporsional, modul Karyawan
# LF-only, assert anchor count, jangan jalankan ulang setelah sukses.
import pathlib, sys
P = pathlib.Path(r"C:\Users\ANGGA\Downloads\Kalkulator-Pajak-RAB-THT\www\index.html")
t = P.read_text(encoding="utf-8")
assert "\r" not in t, "file sudah CRLF?"

def rep(old, new, label):
    global t
    n = t.count(old)
    assert n == 1, f"{label}: anchor count={n} (harus 1) :: {old[:70]!r}"
    t = t.replace(old, new, 1)
    print("OK", label)

def rep_all(old, new, label, expect):
    global t
    n = t.count(old)
    assert n == expect, f"{label}: count={n} expect={expect}"
    t = t.replace(old, new)
    print("OK", label, n)

# ================= CSS print proporsional + @page =================
rep("""        /* Print Media Styles: Hides internal modal/cost columns & UI chrome, outputs clean A4 RAB with Kop Surat */
        @media print {""",
"""        /* Print Media Styles: Hides internal modal/cost columns & UI chrome, outputs clean A4 RAB with Kop Surat */
        @page { size: A4 portrait; margin: 12mm 14mm; }
        @media print {""", "css @page A4")

rep("""            .rab-table {
                min-width: 100% !important;
                width: 100% !important;
                table-layout: fixed !important;
            }""",
"""            .rab-table {
                min-width: 100% !important;
                width: 100% !important;
                table-layout: fixed !important;
                font-size: 10pt !important;
                line-height: 1.35 !important;
            }
            /* v1.4.0: PDF proporsional - font dokumen ~10-11pt (sebelumnya Tailwind text-* membesar di kertas) */
            #rab-document-sheet, #invoice-document-sheet, #faktur-pajak-sheet, .doc-sheet { font-size: 10.5pt !important; line-height: 1.4 !important; }
            #rab-document-sheet .rab-table th, #rab-document-sheet .rab-table td,
            #invoice-document-sheet .rab-table th, #invoice-document-sheet .rab-table td,
            #faktur-pajak-sheet .rab-table th, #faktur-pajak-sheet .rab-table td { font-size: 10pt !important; padding: 4px 6px !important; }
            .doc-sheet th, .doc-sheet td { font-size: 10pt !important; padding: 4px 6px !important; }
            .doc-sheet p, .doc-sheet li { font-size: 10.5pt !important; }
            .kop-official-name { font-size: 15pt !important; }
            .kop-official-tag, .kop-official-addr { font-size: 9pt !important; }""", "css print proporsional")

rep("""        .doc-sheet { color: #0f172a; font-size: 11pt; line-height: 1.55; }""",
"""        .doc-sheet { color: #0f172a; font-size: 10.5pt; line-height: 1.45; }""", "css doc-sheet 10.5pt")

rep("""            body.print-penawaran-only #penawaran-sheet, body.print-bast-only #bast-sheet { display: block !important; }""",
"""            body.print-penawaran-only #penawaran-sheet, body.print-bast-only #bast-sheet { display: block !important; }
            /* v1.4.0: slip gaji cetak terisolasi */
            body.print-slip-only main > * { display: none !important; }
            body.print-slip-only #slip-print-sheet { display: block !important; }
            body.print-slip-only #slip-print-sheet { box-shadow: none !important; border: none !important; padding: 0 !important; margin: 0 !important; width: 100% !important; }""", "css print slip")

# ================= Nav + view Karyawan =================
rep("""                    <button type="button" onclick="switchTab('tools')" id="nav-btn-tools\"""",
"""                    <button type="button" onclick="switchTab('employees')" id="nav-btn-employees" class="nav-tab-btn flex items-center justify-center sm:justify-start gap-1.5 sm:gap-2 px-2.5 sm:px-4 py-2 sm:py-3 rounded-lg sm:rounded-none text-[11px] sm:text-xs font-semibold border border-slate-800 sm:border-0 sm:border-b-2 sm:border-transparent text-slate-300 sm:text-slate-400 bg-industrial-950/50 sm:bg-transparent hover:text-white hover:border-slate-300 transition-all">
                        <i class="fa-solid fa-users-gear text-xs shrink-0"></i>
                        <span class="truncate">Karyawan & Absensi</span>
                    </button>
                    <button type="button" onclick="switchTab('tools')" id="nav-btn-tools\"""", "nav karyawan")

rep("""        <!-- ===== LEMBAR CETAK v1.3.0: PENAWARAN / BAST / FOTO (terpisah dari section agar print bersih) ===== -->""",
"""        <!-- ================= TAB: KARYAWAN (CRUD + ABSENSI + SLIP GAJI) v1.4.0 ================= -->
        <section id="view-employees" class="tab-view space-y-5 sm:space-y-6 hidden">
            <div class="bg-white rounded-2xl p-4 sm:p-5 border border-slate-200 shadow-xs space-y-4">
                <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
                    <div>
                        <h3 class="font-extrabold text-sm text-slate-900"><i class="fa-solid fa-users-gear text-indigo-600"></i> Data Karyawan</h3>
                        <p class="text-[11px] text-slate-500 mt-0.5">CRUD karyawan: tambah, edit, nonaktifkan, cari & filter. Data tersimpan otomatis bersama backup.</p>
                    </div>
                    <div class="flex flex-wrap items-center gap-2 shrink-0">
                        <input type="text" id="emp-search" placeholder="Cari nama/jabatan..." oninput="renderEmployees()" class="w-44 px-3 py-2 rounded-xl border border-slate-300 text-xs font-semibold bg-white">
                        <select id="emp-filter-status" onchange="renderEmployees()" class="px-2.5 py-2 rounded-xl border border-slate-300 font-bold text-xs bg-white h-[38px]"><option value="">Semua status</option><option value="Aktif">Aktif</option><option value="Nonaktif">Nonaktif</option></select>
                        <button type="button" onclick="openEmployeeForm()" class="btn btn-sm btn-primary whitespace-nowrap"><i class="fa-solid fa-user-plus"></i> Tambah Karyawan</button>
                    </div>
                </div>
                <div class="grid grid-cols-2 lg:grid-cols-4 gap-3 text-xs">
                    <div class="p-3 rounded-xl bg-slate-50 border border-slate-200"><span class="block text-slate-500 font-bold">Total Karyawan</span><span id="emp-sum-total" class="font-mono font-extrabold text-slate-900">0</span></div>
                    <div class="p-3 rounded-xl bg-emerald-50 border border-emerald-100"><span class="block text-emerald-600 font-bold">Aktif</span><span id="emp-sum-active" class="font-mono font-extrabold text-emerald-700">0</span></div>
                    <div class="p-3 rounded-xl bg-blue-50 border border-blue-100"><span class="block text-blue-600 font-bold">Tukang / Helper</span><span id="emp-sum-field" class="font-mono font-extrabold text-blue-700">0</span></div>
                    <div class="p-3 rounded-xl bg-rose-50 border border-rose-100"><span class="block text-rose-600 font-bold">Nonaktif</span><span id="emp-sum-inactive" class="font-mono font-extrabold text-rose-700">0</span></div>
                </div>
                <div class="biz-scroll-x rounded-xl border border-slate-200">
                    <table class="rab-table text-left text-xs w-full">
                        <thead><tr class="uppercase tracking-wider"><th class="border-b border-slate-200 py-2.5 px-3">Nama</th><th class="border-b border-slate-200 py-2.5 px-3">Jabatan</th><th class="border-b border-slate-200 py-2.5 px-3">No. HP</th><th class="border-b border-slate-200 py-2.5 px-3 text-right">Gaji Pokok</th><th class="border-b border-slate-200 py-2.5 px-3 text-right">Upah/Hari</th><th class="border-b border-slate-200 py-2.5 px-3 text-center">Status</th><th class="border-b border-slate-200 py-2.5 px-3 text-center">Aksi</th></tr></thead>
                        <tbody id="emp-tbody" class="divide-y divide-slate-100"></tbody>
                    </table>
                </div>
                <p id="emp-empty" class="hidden text-center text-xs text-slate-400 py-4">Belum ada karyawan. Klik Tambah Karyawan.</p>
            </div>

            <div class="bg-white rounded-2xl p-4 sm:p-5 border border-slate-200 shadow-xs space-y-4">
                <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
                    <div>
                        <h3 class="font-extrabold text-sm text-slate-900"><i class="fa-solid fa-calendar-check text-emerald-600"></i> Absensi Karyawan</h3>
                        <p class="text-[11px] text-slate-500 mt-0.5">Input manual, atau import JSON/CSV hasil export aplikasi khusus karyawan (dibuat berikutnya). Kunci pencocokan: NIK atau nama persis.</p>
                    </div>
                    <div class="flex flex-wrap items-center gap-2 shrink-0">
                        <input type="text" id="abs-month" placeholder="YYYY-MM" oninput="renderAttendance()" class="w-28 px-3 py-2 rounded-xl border border-slate-300 text-xs font-mono font-bold bg-white">
                        <label class="btn btn-sm btn-secondary cursor-pointer whitespace-nowrap"><i class="fa-solid fa-file-import"></i> Import Absensi<input type="file" id="abs-import-input" accept=".json,.csv,application/json,text/csv" class="hidden" onchange="handleAttendanceImport(this)"></label>
                        <button type="button" onclick="exportAttendanceExcel()" class="btn btn-sm btn-success whitespace-nowrap"><i class="fa-solid fa-file-excel"></i> Excel Absensi</button>
                    </div>
                </div>
                <div class="grid grid-cols-1 md:grid-cols-12 gap-3 items-end">
                    <div class="md:col-span-3"><label class="block text-[11px] font-bold text-slate-600 mb-1" for="abs-emp-select">Karyawan</label><select id="abs-emp-select" class="w-full px-3 py-2 rounded-xl border border-slate-300 font-bold text-xs text-slate-800 bg-white h-[38px]"></select></div>
                    <div class="md:col-span-2"><label class="block text-[11px] font-bold text-slate-600 mb-1" for="abs-tanggal">Tanggal (YYYY-MM-DD)</label><input type="text" id="abs-tanggal" placeholder="2026-12-16" class="w-full px-3 py-2 rounded-xl border border-slate-300 text-xs font-mono font-bold bg-white"></div>
                    <div class="md:col-span-2"><label class="block text-[11px] font-bold text-slate-600 mb-1" for="abs-status">Status</label><select id="abs-status" class="w-full px-3 py-2 rounded-xl border border-slate-300 font-bold text-xs text-slate-800 bg-white h-[38px]"><option>Hadir</option><option>Izin</option><option>Sakit</option><option>Alfa</option><option>Libur</option><option>Cuti</option><option>Dinas Luar</option></select></div>
                    <div class="md:col-span-2"><label class="block text-[11px] font-bold text-slate-600 mb-1" for="abs-masuk">Jam Masuk (HH:MM)</label><input type="text" id="abs-masuk" placeholder="08:00" class="w-full px-3 py-2 rounded-xl border border-slate-300 text-xs font-mono font-bold bg-white"></div>
                    <div class="md:col-span-2"><label class="block text-[11px] font-bold text-slate-600 mb-1" for="abs-pulang">Jam Pulang (HH:MM)</label><input type="text" id="abs-pulang" placeholder="17:00" class="w-full px-3 py-2 rounded-xl border border-slate-300 text-xs font-mono font-bold bg-white"></div>
                    <div class="md:col-span-1"><button type="button" onclick="addAttendanceRecord()" class="btn btn-sm btn-primary w-full"><i class="fa-solid fa-plus"></i> Absen</button></div>
                </div>
                <div class="grid grid-cols-2 lg:grid-cols-4 gap-3 text-xs">
                    <div class="p-3 rounded-xl bg-slate-50 border border-slate-200"><span class="block text-slate-500 font-bold">Hadir (Bulan Ini)</span><span id="abs-sum-hadir" class="font-mono font-extrabold text-slate-900">0</span></div>
                    <div class="p-3 rounded-xl bg-blue-50 border border-blue-100"><span class="block text-blue-600 font-bold">Izin / Sakit / Cuti</span><span id="abs-sum-izin" class="font-mono font-extrabold text-blue-700">0</span></div>
                    <div class="p-3 rounded-xl bg-rose-50 border border-rose-100"><span class="block text-rose-600 font-bold">Alfa</span><span id="abs-sum-alfa" class="font-mono font-extrabold text-rose-700">0</span></div>
                    <div class="p-3 rounded-xl bg-emerald-50 border border-emerald-100"><span class="block text-emerald-600 font-bold">Terlambat (Masuk &gt; 08:00)</span><span id="abs-sum-late" class="font-mono font-extrabold text-emerald-700">0</span></div>
                </div>
                <div id="abs-summary" class="space-y-1.5 text-xs"></div>
                <div class="biz-scroll-x rounded-xl border border-slate-200">
                    <table class="rab-table text-left text-xs w-full">
                        <thead><tr class="uppercase tracking-wider"><th class="border-b border-slate-200 py-2.5 px-3">Tanggal</th><th class="border-b border-slate-200 py-2.5 px-3">Karyawan</th><th class="border-b border-slate-200 py-2.5 px-3 text-center">Status</th><th class="border-b border-slate-200 py-2.5 px-3 text-center">Masuk</th><th class="border-b border-slate-200 py-2.5 px-3 text-center">Pulang</th><th class="border-b border-slate-200 py-2.5 px-3">Sumber</th><th class="border-b border-slate-200 py-2.5 px-3 text-center">Aksi</th></tr></thead>
                        <tbody id="abs-tbody" class="divide-y divide-slate-100"></tbody>
                    </table>
                </div>
                <p id="abs-empty" class="hidden text-center text-xs text-slate-400 py-4">Belum ada absensi pada bulan terpilih.</p>
            </div>

            <div class="bg-white rounded-2xl p-4 sm:p-5 border border-slate-200 shadow-xs space-y-4">
                <div>
                    <h3 class="font-extrabold text-sm text-slate-900"><i class="fa-solid fa-money-check-dollar text-amber-600"></i> Slip Gaji</h3>
                    <p class="text-[11px] text-slate-500 mt-0.5">Gaji pokok + tunjangan &minus; potongan (termasuk kasbon &amp; PPh 21 sederhana). HOK otomatis masuk bila karyawan terkait.</p>
                </div>
                <div class="grid grid-cols-1 md:grid-cols-12 gap-3 items-end">
                    <div class="md:col-span-3"><label class="block text-[11px] font-bold text-slate-600 mb-1" for="slip-emp-select">Karyawan</label><select id="slip-emp-select" onchange="prefillSlipFromEmployee()" class="w-full px-3 py-2 rounded-xl border border-slate-300 font-bold text-xs text-slate-800 bg-white h-[38px]"></select></div>
                    <div class="md:col-span-2"><label class="block text-[11px] font-bold text-slate-600 mb-1" for="slip-periode">Periode (YYYY-MM)</label><input type="text" id="slip-periode" placeholder="2026-12" class="w-full px-3 py-2 rounded-xl border border-slate-300 text-xs font-mono font-bold bg-white"></div>
                    <div class="md:col-span-2"><label class="block text-[11px] font-bold text-slate-600 mb-1" for="slip-tanggal">Tanggal Slip</label><input type="text" id="slip-tanggal" placeholder="31 Desember 2026" class="w-full px-3 py-2 rounded-xl border border-slate-300 font-semibold text-xs text-slate-900 bg-white"></div>
                    <div class="md:col-span-2"><label class="block text-[11px] font-bold text-slate-600 mb-1" for="slip-gaji">Gaji Pokok (Rp)</label><input type="number" id="slip-gaji" min="0" step="1000" placeholder="0" class="w-full px-3 py-2 rounded-xl border border-amber-300 font-mono font-bold text-xs text-slate-900 bg-white"></div>
                    <div class="md:col-span-2"><label class="block text-[11px] font-bold text-slate-600 mb-1" for="slip-tunjangan">Tunjangan (Rp)</label><input type="number" id="slip-tunjangan" min="0" step="1000" placeholder="0" class="w-full px-3 py-2 rounded-xl border border-slate-300 font-mono font-bold text-xs text-slate-900 bg-white"></div>
                    <div class="md:col-span-1"><button type="button" onclick="renderPayslip()" class="btn btn-sm btn-secondary w-full"><i class="fa-solid fa-eye"></i> Hitung</button></div>
                </div>
                <div class="grid grid-cols-1 md:grid-cols-12 gap-3 items-end">
                    <div class="md:col-span-2"><label class="block text-[11px] font-bold text-slate-600 mb-1" for="slip-potongan">Potongan Lain (Rp)</label><input type="number" id="slip-potongan" min="0" step="1000" placeholder="0" class="w-full px-3 py-2 rounded-xl border border-slate-300 font-mono font-bold text-xs text-slate-900 bg-white"></div>
                    <div class="md:col-span-2"><label class="block text-[11px] font-bold text-slate-600 mb-1" for="slip-kasbon">Kasbon (Rp)</label><input type="number" id="slip-kasbon" min="0" step="1000" placeholder="0" class="w-full px-3 py-2 rounded-xl border border-rose-300 font-mono font-bold text-xs text-slate-900 bg-white"></div>
                    <div class="md:col-span-2"><label class="block text-[11px] font-bold text-slate-600 mb-1" for="slip-pph21">PPh 21 (Rp)</label><input type="number" id="slip-pph21" min="0" step="1000" placeholder="0" class="w-full px-3 py-2 rounded-xl border border-rose-300 font-mono font-bold text-xs text-slate-900 bg-white"></div>
                    <div class="md:col-span-2"><label class="block text-[11px] font-bold text-slate-600 mb-1" for="slip-ket">Keterangan</label><input type="text" id="slip-ket" placeholder="Kasbon Des, dll." class="w-full px-3 py-2 rounded-xl border border-slate-300 font-semibold text-xs text-slate-900 bg-white"></div>
                    <div class="md:col-span-4 flex flex-wrap gap-2">
                        <button type="button" onclick="savePayslip()" class="btn btn-sm btn-primary"><i class="fa-solid fa-floppy-disk"></i> Simpan Slip</button>
                        <button type="button" onclick="printPayslipPdf()" class="btn btn-sm btn-secondary"><i class="fa-solid fa-file-pdf"></i> PDF Slip</button>
                        <button type="button" onclick="exportPayslipExcel()" class="btn btn-sm btn-success"><i class="fa-solid fa-file-excel"></i> Excel Slip</button>
                    </div>
                </div>
                <div id="slip-preview" class="rounded-xl border border-slate-200 bg-slate-50/60 p-4 text-center text-xs text-slate-400">Pilih karyawan lalu klik Hitung untuk pratinjau slip gaji.</div>
                <div class="biz-scroll-x rounded-xl border border-slate-200">
                    <table class="rab-table text-left text-xs w-full">
                        <thead><tr class="uppercase tracking-wider"><th class="border-b border-slate-200 py-2.5 px-3">Periode</th><th class="border-b border-slate-200 py-2.5 px-3">Karyawan</th><th class="border-b border-slate-200 py-2.5 px-3 text-right">Gaji</th><th class="border-b border-slate-200 py-2.5 px-3 text-right">HOK</th><th class="border-b border-slate-200 py-2.5 px-3 text-right">Potongan</th><th class="border-b border-slate-200 py-2.5 px-3 text-right">Diterima</th><th class="border-b border-slate-200 py-2.5 px-3 text-center">Aksi</th></tr></thead>
                        <tbody id="slip-tbody" class="divide-y divide-slate-100"></tbody>
                    </table>
                </div>
                <p id="slip-empty" class="hidden text-center text-xs text-slate-400 py-4">Belum ada slip gaji tersimpan.</p>
            </div>
        </section>

""" + """        <!-- ===== LEMBAR CETAK v1.3.0: PENAWARAN / BAST / FOTO (terpisah dari section agar print bersih) ===== -->""", "section karyawan")

rep("""        <div id="foto-print-sheet" class="hidden">""",
"""        <!-- Lembar cetak Slip Gaji v1.4.0 -->
        <div id="slip-print-sheet" class="doc-sheet hidden bg-white rounded-2xl border border-slate-300 shadow-md p-4 sm:p-8">
            <div class="kop-official mb-3">
                    <div class="kop-official-row">
                        <div class="kop-official-logo"><img class="kop-logo-img" src="assets/logo-tri-hasta.png" alt="Logo perusahaan"></div>
                        <div class="kop-official-text">
                            <div class="kop-official-name kop-nama">CV. TRI HASTA TUNGGALINDO</div>
                            <div class="kop-official-tag kop-tagline">KONTRAKTOR MEP, PERDAGANGAN UMUM, INSTALATIR LISTRIK & AUTOMATION</div>
                            <div class="kop-official-addr kop-addr-1">Jl. Danau Toba No. 29, Desa Lelateng, Kec. Negara, Kab. Jembrana, Bali 82214</div>
                            <div class="kop-official-addr kop-addr-2">Telp/WA 0812-3645-4525 / +62 818-0558-0462 &bull; Email cv.trihastatunggalindo@gmail.com</div>
                        </div>
                    </div>
                </div>
            <div class="text-center my-4">
                <h3 class="text-base sm:text-lg font-extrabold uppercase underline tracking-wide">SLIP GAJI KARYAWAN</h3>
                <p class="text-xs mt-1">Periode: <span id="slip-out-periode" class="font-bold">-</span> &bull; Tanggal: <span id="slip-out-tanggal" class="font-bold">-</span></p>
            </div>
            <table class="text-sm mt-2" style="border:0">
                <tr><td style="border:0;width:130px" class="font-bold">Nama Karyawan</td><td style="border:0">: <span id="slip-out-nama" class="font-bold">-</span></td></tr>
                <tr><td style="border:0" class="font-bold">Jabatan</td><td style="border:0">: <span id="slip-out-jabatan">-</span></td></tr>
                <tr><td style="border:0" class="font-bold">NIK</td><td style="border:0">: <span id="slip-out-nik">-</span></td></tr>
            </table>
            <table class="text-xs mt-3">
                <thead><tr><th style="width:36px">No</th><th>Komponen</th><th style="width:180px">Jumlah (Rp)</th></tr></thead>
                <tbody id="slip-out-tbody"></tbody>
                <tfoot><tr><td colspan="2" class="font-extrabold text-right">GAJI DITERIMA (BERSIH)</td><td id="slip-out-net" class="font-extrabold text-right">Rp 0</td></tr></tfoot>
            </table>
            <p class="text-sm mt-3"><strong>Terbilang:</strong> <em id="slip-out-terbilang" class="font-bold">Nol Rupiah</em></p>
            <p class="text-sm mt-2"><strong>Keterangan:</strong> <span id="slip-out-ket">-</span></p>
            <div class="mt-8 text-center" style="width:300px;margin-left:auto">
                <p class="text-sm">Dibayarkan oleh,</p>
                <p class="font-extrabold mt-0.5 kop-nama">CV. TRI HASTA TUNGGALINDO</p>
                <div class="doc-sign-slot"><img class="sign-img doc-sign-rab hidden" alt="Tanda tangan"></div>
                <p id="slip-out-ttd" class="font-extrabold underline">Direktur Utama</p>
            </div>
        </div>

        <div id="foto-print-sheet" class="hidden">""", "slip print sheet")

# ================= switchTab + print exclusions =================
rep("""            if (tabId === 'business') {
                renderBusinessAll();
            }""",
"""            if (tabId === 'business') {
                renderBusinessAll();
            }
            if (tabId === 'employees') {
                renderEmployeesAll();
            }""", "switchTab employees")

rep_all("""body.print-penawaran-only #view-projects, body.print-penawaran-only #view-business,""",
        """body.print-penawaran-only #view-projects, body.print-penawaran-only #view-business, body.print-penawaran-only #view-employees,""",
        "print hide employees penawaran", 1)
rep_all("""body.print-bast-only #view-projects, body.print-bast-only #view-business,""",
        """body.print-bast-only #view-projects, body.print-bast-only #view-business, body.print-bast-only #view-employees,""",
        "print hide employees bast", 1)
rep_all("""body.print-penawaran-only #bast-sheet, body.print-penawaran-only #foto-print-sheet""",
        """body.print-penawaran-only #bast-sheet, body.print-penawaran-only #foto-print-sheet, body.print-penawaran-only #slip-print-sheet""",
        "print hide slip penawaran", 1)
rep_all("""body.print-bast-only #penawaran-sheet, body.print-bast-only #foto-print-sheet""",
        """body.print-bast-only #penawaran-sheet, body.print-bast-only #foto-print-sheet, body.print-bast-only #slip-print-sheet""",
        "print hide slip bast", 1)

# ================= State default karyawan/absensi/slip =================
rep("""            businessDocs: {""",
"""            employees: [],
            attendance: [],
            payslips: [],
            businessDocs: {""", "defaultState karyawan")

rep("""            if (!Array.isArray(appState.rabDrafts)) appState.rabDrafts = [];""",
"""            if (!Array.isArray(appState.rabDrafts)) appState.rabDrafts = [];
            if (!Array.isArray(appState.employees)) appState.employees = [];
            if (!Array.isArray(appState.attendance)) appState.attendance = [];
            if (!Array.isArray(appState.payslips)) appState.payslips = [];""", "_ensureBusinessState karyawan")

# ================= HOK: datalist nama karyawan =================
rep("""            <div class="md:col-span-2"><label class="block text-[11px] font-bold text-slate-600 mb-1" for="hok-nama">Nama Pekerja</label><input type="text" id="hok-nama" placeholder="Nama tukang/helper" class="w-full px-3 py-2 rounded-xl border border-slate-300 font-semibold text-xs text-slate-900 bg-white"></div>""",
"""            <div class="md:col-span-2"><label class="block text-[11px] font-bold text-slate-600 mb-1" for="hok-nama">Nama Pekerja</label><input type="text" id="hok-nama" list="hok-employee-datalist" placeholder="Nama tukang/helper" class="w-full px-3 py-2 rounded-xl border border-slate-300 font-semibold text-xs text-slate-900 bg-white"><datalist id="hok-employee-datalist"></datalist></div>""", "hok datalist karyawan")

# ================= renderBusinessAll + init =================
rep("""        function renderBusinessAll() {
            _ensureBusinessState();
            _bizFillProjectSelects();
            renderPayments();
            renderHok();""",
"""        function renderBusinessAll() {
            _ensureBusinessState();
            _fillHokEmployeeDatalist();
            _bizFillProjectSelects();
            renderPayments();
            renderHok();""", "renderBusinessAll datalist")

rep("""            _ensureBusinessState();
            renderRabDrafts();""",
"""            _ensureBusinessState();
            _ensureEmployeesState();
            renderRabDrafts();""", "init employees")
rep("""            renderBusinessDocs();
            renderBackupSettings();""",
"""            renderBusinessDocs();
            renderEmployeesAll();
            renderBackupSettings();""", "init render employees")

# ================= Versi v1.4.0 =================
rep_all("v1.3.0", "v1.4.0", "label versi v1.4.0", 6)

# ================= Excel: helper builder kop + tabel rapi (SheetJS CE: cols/merges saja) =================
rep("""        function _rabExportRows() {""",
"""        // v1.4.0: builder Excel dengan kop resmi + tabel rapi.
        // SheetJS CE (0.20.1) mendukung !cols & !merges (terbukti terbawa ke file);
        // styling per-sel (.s) & freeze TIDAK didukung CE - tidak dipakai.
        function _kopLinesForExcel() {
            const k = Object.assign({}, (typeof KOP_DEFAULT !== 'undefined' ? KOP_DEFAULT : {}), appState.kop || {});
            const lines = [];
            if (String(k.nama || '').trim()) lines.push(String(k.nama).trim().toUpperCase());
            if (String(k.tagline || '').trim()) lines.push(String(k.tagline).trim());
            if (String(k.alamat || '').trim()) lines.push(String(k.alamat).trim());
            if (String(k.kontak || '').trim()) lines.push(String(k.kontak).trim());
            if (!lines.length) lines.push('CV. TRI HASTA TUNGGALINDO');
            return lines;
        }
        function _excelKopAoa(ncol) {
            const out = [];
            _kopLinesForExcel().forEach(line => {
                const row = new Array(ncol).fill('');
                row[0] = line;
                out.push(row);
            });
            const sep = new Array(ncol).fill('');
            sep[0] = '─'.repeat(90);
            out.push(sep);
            return out;
        }
        function _thtFinishSheet(aoa, ncol, opts) {
            opts = opts || {};
            const ws = XLSX.utils.aoa_to_sheet(aoa);
            ws['!cols'] = (opts.cols || []).map(w => ({ wch: w }));
            const merges = [];
            for (let r = 0; r < _kopLinesForExcel().length + 1; r++) merges.push({ s: { r: r, c: 0 }, e: { r: r, c: ncol - 1 } });
            if (opts.titleRow != null && opts.titleRow >= 0) merges.push({ s: { r: opts.titleRow, c: 0 }, e: { r: opts.titleRow, c: ncol - 1 } });
            if (opts.mergeRows) opts.mergeRows.forEach(r => merges.push({ s: { r: r, c: 0 }, e: { r: r, c: ncol - 1 } }));
            if (opts.mergeCells) opts.mergeCells.forEach(m => merges.push({ s: { r: m[0], c: m[1] }, e: { r: m[2], c: m[3] } }));
            if (merges.length) ws['!merges'] = merges;
            if (opts.rowHeights) ws['!rows'] = opts.rowHeights;
            return ws;
        }
        async function _thtWriteExcel(ws, sheetName, fname, okMsg) {
            const wb = XLSX.utils.book_new();
            XLSX.utils.book_append_sheet(wb, ws, sheetName);
            const out = XLSX.write(wb, { bookType: 'xlsx', type: 'array' });
            const blob = new Blob([out], { type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' });
            const ok = await _saveViaElectronOrDownload(blob, fname, [{ name: 'Excel', extensions: ['xlsx'] }]);
            if (ok) showToast(okMsg || 'File Excel berhasil disimpan', 'success');
            return ok;
        }

        function _rabExportRows() {""", "excel helper builder")

# ---- exportRabToExcel: kop lengkap + meta + terbilang + cols/merges ----
rep("""                const aoa = isInvoice
                    ? [[kopNamaDokumen()], ['INVOICE — ' + (appState.invoiceData.noInv || '')], [], ['No', 'Deskripsi', 'Volume', 'Satuan', 'Harga Satuan (DPP)', 'Jumlah (Rp)'], ...rows, [], ...footerRows]
                    : [[kopNamaDokumen()], ['RENCANA ANGGARAN BIAYA (RAB) — ' + (appState.rabMeta.nomor || '')], [], ['No', 'Uraian Barang / Pekerjaan', 'Volume', 'Satuan', 'Harga Satuan RAB', 'Jumlah Harga RAB'], ...rows, [], ...footerRows];
                const ws = XLSX.utils.aoa_to_sheet(aoa);
                ws['!cols'] = [{ wch: 5 }, { wch: 70 }, { wch: 10 }, { wch: 10 }, { wch: 22 }, { wch: 22 }];
                const wb = XLSX.utils.book_new();
                XLSX.utils.book_append_sheet(wb, ws, sheetName);
                const out = XLSX.write(wb, { bookType: 'xlsx', type: 'array' });
                const blob = new Blob([out], { type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' });
                const ok = await _saveViaElectronOrDownload(blob, fname, [{ name: 'Excel', extensions: ['xlsx'] }]);
                if (ok) showToast('File Excel berhasil disimpan', 'success');""",
"""                const NC = 6;
                const grandX = rows.reduce((s, r) => s + (Number(r[5]) || 0), 0);
                const metaRows = isInvoice
                    ? [['No. Invoice', appState.invoiceData.noInv || ''], ['Tanggal', appState.invoiceData.tglInv || ''], ['Kepada', appState.invoiceData.klienNama || ''], ['Pekerjaan / Acuan', appState.invoiceData.refSpk || '']]
                    : [['Proyek', appState.rabMeta.proyek || ''], ['Klien', appState.rabMeta.klien || ''], ['Lokasi', appState.rabMeta.lokasi || ''], ['Tanggal', appState.rabMeta.tanggal || '']];
                const titleRow = _kopLinesForExcel().length + 1;
                const aoa = isInvoice
                    ? [..._excelKopAoa(NC), ['INVOICE — ' + (appState.invoiceData.noInv || '')], ...metaRows, [], ['No', 'Deskripsi', 'Volume', 'Satuan', 'Harga Satuan (DPP)', 'Jumlah (Rp)'], ...rows, [], ...footerRows, ['Terbilang:', (terbilangIndonesia(Math.round(grandX)).trim() || 'Nol') + ' Rupiah']]
                    : [..._excelKopAoa(NC), ['RENCANA ANGGARAN BIAYA (RAB) — ' + (appState.rabMeta.nomor || '')], ...metaRows, [], ['No', 'Uraian Barang / Pekerjaan', 'Volume', 'Satuan', 'Harga Satuan RAB', 'Jumlah Harga RAB'], ...rows, [], ...footerRows, ['Terbilang:', (terbilangIndonesia(Math.round(grandX)).trim() || 'Nol') + ' Rupiah']];
                const ws = _thtFinishSheet(aoa, NC, { cols: [5, 62, 11, 11, 21, 21], titleRow: titleRow });
                const ok = await _thtWriteExcel(ws, sheetName, fname, 'File Excel berhasil disimpan');""", "exportRabToExcel kop rapi")

# ---- exportBusinessDocExcel: kop lengkap ----
rep("""                if (isBast) {
                    const b = appState.businessDocs.bast || {};
                    aoa = [[kopNamaDokumen()], ['BERITA ACARA SERAH TERIMA PEKERJAAN — ' + (b.nomor || '')], [], ['Tanggal', b.tanggal || ''], ['Pekerjaan', appState.rabMeta.proyek || ''], ['Klien', appState.rabMeta.klien || ''], ['Lokasi', appState.rabMeta.lokasi || ''], ['Penerima', b.penerimaNama || ''], ['Jabatan', b.penerimaJabatan || ''], [], ['No', 'Uraian Pekerjaan yang Diserahkan', 'Volume', 'Satuan', 'Kondisi'], ...rows.map(r => [r.no, r.nama, r.qty, r.satuan, 'Baik, berfungsi']), [], ['Catatan', b.catatan || '']];""",
"""                if (isBast) {
                    const b = appState.businessDocs.bast || {};
                    aoa = [..._excelKopAoa(5), ['BERITA ACARA SERAH TERIMA PEKERJAAN — ' + (b.nomor || '')], [], ['Tanggal', b.tanggal || ''], ['Pekerjaan', appState.rabMeta.proyek || ''], ['Klien', appState.rabMeta.klien || ''], ['Lokasi', appState.rabMeta.lokasi || ''], ['Penerima', b.penerimaNama || ''], ['Jabatan', b.penerimaJabatan || ''], [], ['No', 'Uraian Pekerjaan yang Diserahkan', 'Volume', 'Satuan', 'Kondisi'], ...rows.map(r => [r.no, r.nama, r.qty, r.satuan, 'Baik, berfungsi']), [], ['Catatan', b.catatan || '']];""", "excel BAST kop")
rep("""                    aoa = [[kopNamaDokumen()], ['SURAT PENAWARAN — ' + (p.nomor || '')], [], ['Tanggal', (p.tempat || 'Negara') + ', ' + (p.tanggal || '')], ['Klien', appState.rabMeta.klien || ''], ['Pekerjaan', appState.rabMeta.proyek || ''], ['Nomor RAB', appState.rabMeta.nomor || ''], [], ['No', 'Uraian Barang / Pekerjaan', 'Volume', 'Satuan', 'Harga Satuan (Rp)', 'Jumlah (Rp)'], ...rows.map(r => [r.no, r.nama, r.qty, r.satuan, r.hargaSatuan, r.jumlah]), [], ['', '', '', '', 'TOTAL PENAWARAN', grand], ['', '', '', '', 'Terbilang', (terbilangIndonesia(Math.round(grand)).trim() || 'Nol') + ' Rupiah']];""",
"""                    aoa = [..._excelKopAoa(6), ['SURAT PENAWARAN — ' + (p.nomor || '')], [], ['Tanggal', (p.tempat || 'Negara') + ', ' + (p.tanggal || '')], ['Klien', appState.rabMeta.klien || ''], ['Pekerjaan', appState.rabMeta.proyek || ''], ['Nomor RAB', appState.rabMeta.nomor || ''], [], ['No', 'Uraian Barang / Pekerjaan', 'Volume', 'Satuan', 'Harga Satuan (Rp)', 'Jumlah (Rp)'], ...rows.map(r => [r.no, r.nama, r.qty, r.satuan, r.hargaSatuan, r.jumlah]), [], ['', '', '', '', 'TOTAL PENAWARAN', grand], ['', '', '', '', 'Terbilang', (terbilangIndonesia(Math.round(grand)).trim() || 'Nol') + ' Rupiah']];""", "excel Penawaran kop")
rep("""                const ws = XLSX.utils.aoa_to_sheet(aoa);
                ws['!cols'] = [{ wch: 5 }, { wch: 70 }, { wch: 12 }, { wch: 12 }, { wch: 22 }, { wch: 22 }];
                const wb = XLSX.utils.book_new();
                XLSX.utils.book_append_sheet(wb, ws, isBast ? 'BAST' : 'Penawaran');
                const out = XLSX.write(wb, { bookType: 'xlsx', type: 'array' });
                const ok = await _saveViaElectronOrDownload(new Blob([out], { type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' }), fname, [{ name: 'Excel', extensions: ['xlsx'] }]);""",
"""                const ws = _thtFinishSheet(aoa, isBast ? 5 : 6, { cols: isBast ? [5, 62, 11, 11, 20] : [5, 62, 11, 11, 21, 21], titleRow: _kopLinesForExcel().length + 1 });
                const ok = await _thtWriteExcel(ws, isBast ? 'BAST' : 'Penawaran', fname, 'Excel ' + (isBast ? 'BAST' : 'Penawaran') + ' berhasil disimpan');""", "excel biz finish sheet")

# ---- exportTaxRecapExcel: kop lengkap ----
rep("""                const aoa = [[kopNamaDokumen()], ['REKAP PAJAK BULANAN — ' + month], [], ['No', 'Sumber', 'DPP (Rp)', 'PPN (Rp)', 'PPh (Rp)', 'Hasil Akhir (Rp)'], ...rows, [], ['', 'TOTAL', total.dpp, total.ppn, total.pph, total.result]];
                const ws = XLSX.utils.aoa_to_sheet(aoa);
                ws['!cols'] = [{ wch: 5 }, { wch: 70 }, { wch: 18 }, { wch: 18 }, { wch: 18 }, { wch: 20 }];
                const wb = XLSX.utils.book_new();
                XLSX.utils.book_append_sheet(wb, ws, 'Pajak ' + month);
                const out = XLSX.write(wb, { bookType: 'xlsx', type: 'array' });
                const fname = 'RekapPajak_' + month + '.xlsx';
                const ok = await _saveViaElectronOrDownload(new Blob([out], { type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' }), fname, [{ name: 'Excel', extensions: ['xlsx'] }]);""",
"""                const aoa = [..._excelKopAoa(6), ['REKAP PAJAK BULANAN — ' + month], [], ['No', 'Sumber', 'DPP (Rp)', 'PPN (Rp)', 'PPh (Rp)', 'Hasil Akhir (Rp)'], ...rows, [], ['', 'TOTAL', total.dpp, total.ppn, total.pph, total.result]];
                const ws = _thtFinishSheet(aoa, 6, { cols: [5, 62, 18, 18, 18, 20], titleRow: _kopLinesForExcel().length + 1 });
                const fname = 'RekapPajak_' + month + '.xlsx';
                const ok = await _thtWriteExcel(ws, 'Pajak ' + month, fname, 'Excel rekap pajak berhasil disimpan');""", "excel pajak kop")

# ================= Modul Karyawan (JS) =================
JS_EMP = """
        // ================= KARYAWAN & ABSENSI & SLIP GAJI v1.4.0 =================
        // Absensi siap integrasi aplikasi khusus karyawan (dibuat berikutnya):
        // import file JSON/CSV dengan kolom tanggal|nama|nik|status|masuk|pulang|keterangan.
        function _ensureEmployeesState() {
            _ensureBusinessState();
            if (!Array.isArray(appState.employees)) appState.employees = [];
            if (!Array.isArray(appState.attendance)) appState.attendance = [];
            if (!Array.isArray(appState.payslips)) appState.payslips = [];
        }
        function _empVal(id) { const el = document.getElementById(id); return el ? String(el.value == null ? '' : el.value).trim() : ''; }
        function _empNum(id) { const el = document.getElementById(id); const n = el ? parseFloat(el.value) : 0; return isFinite(n) ? n : 0; }
        function _empMonthNow() { const d = new Date(); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0'); }
        function _empMonthOf(tanggal) { return String(tanggal || '').slice(0, 7); }
        function _empFindByNik(nik) {
            const n = String(nik || '').trim().toLowerCase();
            if (!n) return null;
            return (appState.employees || []).find(e => String(e.nik || '').trim().toLowerCase() === n) || null;
        }
        function _empFindByName(nama) {
            const n = String(nama || '').trim().toLowerCase();
            if (!n) return null;
            return (appState.employees || []).find(e => String(e.nama || '').trim().toLowerCase() === n) || null;
        }
        function _empResolve(nik, nama) { return _empFindByNik(nik) || _empFindByName(nama); }
        function _fillHokEmployeeDatalist() {
            _ensureEmployeesState();
            const dl = document.getElementById('hok-employee-datalist');
            if (dl) dl.innerHTML = (appState.employees || []).filter(e => e.status !== 'Nonaktif').map(e => `<option value="${escapeHtmlText(e.nama || '')}"></option>`).join('');
        }
        function _empFillSelects() {
            _ensureEmployeesState();
            const opts = (appState.employees || []).map(e => `<option value="${escapeHtmlText(e.id || '')}">${escapeHtmlText(e.nama || '')}${e.jabatan ? ' — ' + escapeHtmlText(e.jabatan) : ''}</option>`).join('');
            ['abs-emp-select', 'slip-emp-select'].forEach(id => {
                const el = document.getElementById(id);
                if (el) { const cur = el.value; el.innerHTML = opts || '<option value="">(Belum ada karyawan)</option>'; if (cur) el.value = cur; }
            });
            _fillHokEmployeeDatalist();
        }
        function _empById(id) { return (appState.employees || []).find(e => e.id === id) || null; }

        function openEmployeeForm(empId) {
            _ensureEmployeesState();
            const e = empId ? _empById(empId) : null;
            const isNew = !e;
            const cur = e || {};
            const val = (k, d) => escapeHtmlText(cur[k] != null ? String(cur[k]) : (d || ''));
            document.getElementById('modal-title').innerText = isNew ? 'Tambah Karyawan' : 'Edit Karyawan';
            document.getElementById('modal-body').innerHTML = `
                <input type="hidden" id="emp-in-id" value="${escapeHtmlText(cur.id || '')}">
                <div class="space-y-3 text-xs">
                    <div><label class="block font-bold text-slate-600 mb-1">Nama Lengkap *</label>
                    <input type="text" id="emp-in-nama" value="${val('nama')}" placeholder="Nama karyawan" class="w-full px-2.5 py-2 rounded-lg border border-slate-300 font-semibold bg-white"></div>
                    <div class="grid grid-cols-2 gap-3">
                        <div><label class="block font-bold text-slate-600 mb-1">NIK / NIP</label>
                        <input type="text" id="emp-in-nik" value="${val('nik')}" placeholder="Nomor identitas" class="w-full px-2.5 py-2 rounded-lg border border-slate-300 font-semibold bg-white"></div>
                        <div><label class="block font-bold text-slate-600 mb-1">Jabatan</label>
                        <select id="emp-in-jabatan" class="w-full px-2.5 py-2 rounded-lg border border-slate-300 font-bold bg-white h-[38px]">
                            ${['Tukang', 'Helper', 'Mandor', 'Teknisi', 'Admin', 'Staff', 'Lainnya'].map(j => `<option ${String(cur.jabatan || '') === j ? 'selected' : ''}>${j}</option>`).join('')}
                        </select></div>
                    </div>
                    <div class="grid grid-cols-2 gap-3">
                        <div><label class="block font-bold text-slate-600 mb-1">No. HP / WA</label>
                        <input type="text" id="emp-in-hp" value="${val('hp')}" placeholder="08xx" class="w-full px-2.5 py-2 rounded-lg border border-slate-300 font-semibold bg-white"></div>
                        <div><label class="block font-bold text-slate-600 mb-1">Status</label>
                        <select id="emp-in-status" class="w-full px-2.5 py-2 rounded-lg border border-slate-300 font-bold bg-white h-[38px]">
                            <option ${String(cur.status || 'Aktif') === 'Aktif' ? 'selected' : ''}>Aktif</option>
                            <option ${String(cur.status || '') === 'Nonaktif' ? 'selected' : ''}>Nonaktif</option>
                        </select></div>
                    </div>
                    <div class="grid grid-cols-2 gap-3">
                        <div><label class="block font-bold text-slate-600 mb-1">Gaji Pokok Bulanan (Rp)</label>
                        <input type="number" id="emp-in-gaji" min="0" step="1000" value="${cur.gajiPokok != null ? cur.gajiPokok : ''}" placeholder="0" class="w-full px-2.5 py-2 rounded-lg border border-slate-300 font-mono font-bold bg-white"></div>
                        <div><label class="block font-bold text-slate-600 mb-1">Upah per Hari (Rp)</label>
                        <input type="number" id="emp-in-upah" min="0" step="1000" value="${cur.upahPerHari != null ? cur.upahPerHari : ''}" placeholder="150000" class="w-full px-2.5 py-2 rounded-lg border border-slate-300 font-mono font-bold bg-white"></div>
                    </div>
                    <div><label class="block font-bold text-slate-600 mb-1">Alamat</label>
                    <textarea id="emp-in-alamat" rows="2" class="w-full px-2.5 py-2 rounded-lg border border-slate-300 font-semibold bg-white">${val('alamat')}</textarea></div>
                    <div><label class="block font-bold text-slate-600 mb-1">Catatan</label>
                    <input type="text" id="emp-in-catatan" value="${val('catatan')}" placeholder="Catatan internal" class="w-full px-2.5 py-2 rounded-lg border border-slate-300 font-semibold bg-white"></div>
                </div>`;
            document.getElementById('modal-footer').innerHTML = `
                <button type="button" onclick="closeConfirmModal()" class="btn btn-sm btn-secondary mr-auto">Batal</button>
                <button type="button" onclick="saveEmployeeFromModal()" class="btn btn-sm btn-primary"><i class="fa-solid fa-floppy-disk"></i> Simpan Karyawan</button>`;
            document.getElementById('custom-modal').classList.remove('hidden');
        }
        function saveEmployeeFromModal() {
            _ensureEmployeesState();
            const id = _empVal('emp-in-id');
            const nama = _empVal('emp-in-nama');
            if (!nama) { showToast('Nama karyawan wajib diisi', 'error'); return; }
            const rec = {
                id: id || ('emp-' + Date.now()),
                nama: nama,
                nik: _empVal('emp-in-nik'),
                jabatan: _empVal('emp-in-jabatan') || 'Lainnya',
                hp: _empVal('emp-in-hp'),
                alamat: _empVal('emp-in-alamat'),
                gajiPokok: Math.max(0, _empNum('emp-in-gaji')),
                upahPerHari: Math.max(0, _empNum('emp-in-upah')),
                status: _empVal('emp-in-status') || 'Aktif',
                catatan: _empVal('emp-in-catatan'),
                updatedAt: new Date().toISOString()
            };
            if (id) {
                const i = appState.employees.findIndex(x => x.id === id);
                if (i >= 0) appState.employees[i] = Object.assign({}, appState.employees[i], rec);
            } else {
                rec.createdAt = new Date().toISOString();
                appState.employees.unshift(rec);
            }
            saveAppState();
            closeConfirmModal();
            renderEmployeesAll();
            showToast('Karyawan ' + nama + ' ' + (id ? 'diperbarui' : 'ditambahkan'), 'success');
        }
        function toggleEmployeeStatus(id) {
            _ensureEmployeesState();
            const e = _empById(id);
            if (!e) return;
            e.status = e.status === 'Nonaktif' ? 'Aktif' : 'Nonaktif';
            e.updatedAt = new Date().toISOString();
            saveAppState();
            renderEmployeesAll();
            showToast(e.nama + ' → ' + e.status, 'info');
        }
        function removeEmployee(id) {
            _ensureEmployeesState();
            const e = _empById(id);
            if (!e) return;
            openConfirmModal('Hapus Karyawan', '<p>Karyawan <strong>' + escapeHtmlText(e.nama) + '</strong> akan dihapus dari data. Absensi & slip lama tetap tersimpan (atas nama teks). Lanjutkan?</p>', () => {
                appState.employees = (appState.employees || []).filter(x => x.id !== id);
                saveAppState();
                renderEmployeesAll();
                showToast('Karyawan dihapus', 'info');
            });
        }
        function renderEmployees() {
            _ensureEmployeesState();
            const tbody = document.getElementById('emp-tbody');
            if (!tbody) return;
            const q = _empVal('emp-search').toLowerCase();
            const st = _empVal('emp-filter-status');
            const list = (appState.employees || []).filter(e => {
                if (st && String(e.status || 'Aktif') !== st) return false;
                if (q && !(String(e.nama || '') + ' ' + String(e.jabatan || '') + ' ' + String(e.nik || '')).toLowerCase().includes(q)) return false;
                return true;
            });
            const all = appState.employees || [];
            const setNum = (id_, v) => { const el = document.getElementById(id_); if (el) el.innerText = v; };
            setNum('emp-sum-total', String(all.length));
            setNum('emp-sum-active', String(all.filter(e => e.status !== 'Nonaktif').length));
            setNum('emp-sum-inactive', String(all.filter(e => e.status === 'Nonaktif').length));
            setNum('emp-sum-field', String(all.filter(e => e.jabatan === 'Tukang' || e.jabatan === 'Helper').length));
            tbody.innerHTML = list.map(e => `<tr class="hover:bg-slate-50">
                <td class="py-2.5 px-3"><span class="font-bold text-slate-900">${escapeHtmlText(e.nama || '')}</span>${e.nik ? '<br><span class="text-slate-400 font-mono text-[11px]">NIK ' + escapeHtmlText(e.nik) + '</span>' : ''}${e.alamat ? '<br><span class="text-slate-400 text-[11px]">' + escapeHtmlText(e.alamat) + '</span>' : ''}</td>
                <td class="py-2.5 px-3 text-slate-700">${escapeHtmlText(e.jabatan || '')}</td>
                <td class="py-2.5 px-3 whitespace-nowrap text-slate-700">${escapeHtmlText(e.hp || '-')}</td>
                <td class="py-2.5 px-3 text-right font-mono text-slate-700 whitespace-nowrap">${formatRupiah(e.gajiPokok || 0)}</td>
                <td class="py-2.5 px-3 text-right font-mono text-slate-700 whitespace-nowrap">${formatRupiah(e.upahPerHari || 0)}</td>
                <td class="py-2.5 px-3 text-center"><span class="px-2 py-0.5 rounded-full text-[11px] font-bold ${e.status === 'Nonaktif' ? 'bg-rose-100 text-rose-700' : 'bg-emerald-100 text-emerald-700'}">${escapeHtmlText(e.status || 'Aktif')}</span></td>
                <td class="py-2.5 px-3 text-center whitespace-nowrap">
                    <button type="button" onclick="openEmployeeForm('${e.id}')" title="Edit" class="btn btn-xs btn-secondary"><i class="fa-solid fa-pen"></i></button>
                    <button type="button" onclick="toggleEmployeeStatus('${e.id}')" title="Aktif/Nonaktif" class="btn btn-xs btn-secondary"><i class="fa-solid fa-power-off"></i></button>
                    <button type="button" onclick="removeEmployee('${e.id}')" title="Hapus" class="btn btn-xs btn-danger"><i class="fa-solid fa-trash-can"></i></button>
                </td>
            </tr>`).join('');
            const empty = document.getElementById('emp-empty');
            if (empty) empty.classList.toggle('hidden', list.length > 0);
        }

        // ---------- Absensi ----------
        function _absNormalizeStatus(s) {
            const v = String(s || '').trim().toLowerCase();
            if (['hadir', 'masuk', 'present', 'h'].includes(v)) return 'Hadir';
            if (['izin', 'i'].includes(v)) return 'Izin';
            if (['sakit', 's'].includes(v)) return 'Sakit';
            if (['alfa', 'a', 'tanpa keterangan'].includes(v)) return 'Alfa';
            if (['libur', 'l', 'off'].includes(v)) return 'Libur';
            if (['cuti', 'c'].includes(v)) return 'Cuti';
            if (['dinas luar', 'dinas', 'dl'].includes(v)) return 'Dinas Luar';
            return String(s || 'Hadir').trim() || 'Hadir';
        }
        function _absKey(empId, tanggal) { return String(empId || '') + '|' + String(tanggal || ''); }
        function addAttendanceRecord() {
            _ensureEmployeesState();
            const empId = _empVal('abs-emp-select');
            const emp = _empById(empId);
            if (!emp) { showToast('Pilih karyawan dulu (tambah data karyawan bila kosong)', 'error'); return; }
            const tanggal = _empVal('abs-tanggal');
            if (!/^\\d{4}-\\d{2}-\\d{2}$/.test(tanggal)) { showToast('Tanggal harus format YYYY-MM-DD', 'error'); return; }
            const status = _empVal('abs-status') || 'Hadir';
            const masuk = _empVal('abs-masuk');
            const pulang = _empVal('abs-pulang');
            const existing = (appState.attendance || []).find(a => a.employeeId === emp.id && a.tanggal === tanggal);
            if (existing) {
                existing.status = status; existing.masuk = masuk; existing.pulang = pulang;
                existing.sumber = 'manual'; existing.nama = emp.nama;
                saveAppState(); renderAttendance();
                showToast('Absensi ' + emp.nama + ' ' + tanggal + ' diperbarui', 'success');
                return;
            }
            appState.attendance.unshift({ id: 'abs-' + Date.now(), employeeId: emp.id, nama: emp.nama, nik: emp.nik || '', tanggal: tanggal, status: status, masuk: masuk, pulang: pulang, keterangan: '', sumber: 'manual' });
            saveAppState(); renderAttendance();
            showToast('Absensi ' + emp.nama + ' tercatat', 'success');
        }
        function removeAttendanceRecord(id) {
            openConfirmModal('Hapus Absensi', '<p>Catatan absensi ini akan dihapus. Lanjutkan?</p>', () => {
                appState.attendance = (appState.attendance || []).filter(a => a.id !== id);
                saveAppState(); renderAttendance();
                showToast('Absensi dihapus', 'info');
            });
        }
        function _absMonthFiltered() {
            _ensureEmployeesState();
            const month = _empVal('abs-month') || _empMonthNow();
            return (appState.attendance || []).filter(a => _empMonthOf(a.tanggal) === month);
        }
        function renderAttendance() {
            _ensureEmployeesState();
            const tbody = document.getElementById('abs-tbody');
            if (!tbody) return;
            const monthEl = document.getElementById('abs-month');
            if (monthEl && !monthEl.value) monthEl.value = _empMonthNow();
            const list = _absMonthFiltered().slice().sort((a, b) => String(b.tanggal).localeCompare(String(a.tanggal)) || String(a.nama).localeCompare(String(b.nama)));
            const hadir = list.filter(a => a.status === 'Hadir').length;
            const izin = list.filter(a => ['Izin', 'Sakit', 'Cuti'].includes(a.status)).length;
            const alfa = list.filter(a => a.status === 'Alfa').length;
            const late = list.filter(a => a.masuk && a.masuk > '08:00').length;
            const setNum = (id_, v) => { const el = document.getElementById(id_); if (el) el.innerText = v; };
            setNum('abs-sum-hadir', String(hadir));
            setNum('abs-sum-izin', String(izin));
            setNum('abs-sum-alfa', String(alfa));
            setNum('abs-sum-late', String(late));
            const byName = {};
            list.forEach(a => {
                const k = a.employeeId || String(a.nama || '').toLowerCase();
                if (!byName[k]) byName[k] = { nama: a.nama || '/', hadir: 0, izin: 0, alfa: 0, late: 0 };
                if (a.status === 'Hadir') byName[k].hadir++;
                if (['Izin', 'Sakit', 'Cuti'].includes(a.status)) byName[k].izin++;
                if (a.status === 'Alfa') byName[k].alfa++;
                if (a.masuk && a.masuk > '08:00') byName[k].late++;
            });
            const sumEl = document.getElementById('abs-summary');
            if (sumEl) {
                sumEl.innerHTML = Object.keys(byName).sort().map(k => {
                    const g = byName[k];
                    return `<div class="flex flex-wrap items-center justify-between gap-2 p-2.5 rounded-lg border border-slate-200 bg-slate-50/70"><span class="font-bold text-slate-800">${escapeHtmlText(g.nama)}</span><span class="font-mono">Hadir <strong>${g.hadir}</strong> · Izin/Sakit/Cuti <strong class="text-blue-700">${g.izin}</strong> · Alfa <strong class="text-rose-600">${g.alfa}</strong> · Telat <strong class="text-amber-700">${g.late}</strong></span></div>`;
                }).join('') || '<p class="text-slate-400">Belum ada ringkasan per karyawan.</p>';
            }
            const statusCls = st => st === 'Hadir' ? 'bg-emerald-100 text-emerald-700' : (st === 'Alfa' ? 'bg-rose-100 text-rose-700' : (['Izin', 'Sakit', 'Cuti'].includes(st) ? 'bg-blue-100 text-blue-700' : 'bg-slate-100 text-slate-600'));
            tbody.innerHTML = list.map(a => `<tr class="hover:bg-slate-50">
                <td class="py-2.5 px-3 whitespace-nowrap text-slate-600 font-mono">${escapeHtmlText(a.tanggal || '')}</td>
                <td class="py-2.5 px-3"><span class="font-bold text-slate-900">${escapeHtmlText(a.nama || '')}</span>${a.keterangan ? '<br><span class="text-slate-400 text-[11px]">' + escapeHtmlText(a.keterangan) + '</span>' : ''}</td>
                <td class="py-2.5 px-3 text-center"><span class="px-2 py-0.5 rounded-full text-[11px] font-bold ${statusCls(a.status)}">${escapeHtmlText(a.status || '')}</span></td>
                <td class="py-2.5 px-3 text-center font-mono text-slate-700">${escapeHtmlText(a.masuk || '-')}</td>
                <td class="py-2.5 px-3 text-center font-mono text-slate-700">${escapeHtmlText(a.pulang || '-')}</td>
                <td class="py-2.5 px-3 text-slate-500">${escapeHtmlText(a.sumber || 'manual')}</td>
                <td class="py-2.5 px-3 text-center"><button type="button" onclick="removeAttendanceRecord('${a.id}')" class="btn btn-xs btn-danger"><i class="fa-solid fa-trash-can"></i></button></td>
            </tr>`).join('');
            const empty = document.getElementById('abs-empty');
            if (empty) empty.classList.toggle('hidden', list.length > 0);
        }
        function _parseCsvText(text) {
            const rows = [];
            let row = [], cur = '', inQ = false;
            const s = String(text || '');
            for (let i = 0; i < s.length; i++) {
                const ch = s[i];
                if (inQ) {
                    if (ch === '"') { if (s[i + 1] === '"') { cur += '"'; i++; } else inQ = false; }
                    else cur += ch;
                } else if (ch === '"') inQ = true;
                else if (ch === ',') { row.push(cur); cur = ''; }
                else if (ch === '\\n') { row.push(cur); rows.push(row); row = []; cur = ''; }
                else if (ch !== '\\r') cur += ch;
            }
            if (cur.length || row.length) { row.push(cur); rows.push(row); }
            return rows.filter(r => r.some(c => String(c).trim() !== ''));
        }
        async function handleAttendanceImport(input) {
            _ensureEmployeesState();
            const file = input && input.files && input.files[0];
            input.value = '';
            if (!file) return;
            try {
                const text = await file.text();
                let records = [];
                const isJson = /\\.json$/i.test(file.name) || text.trim().startsWith('{') || text.trim().startsWith('[');
                if (isJson) {
                    const data = JSON.parse(text);
                    const arr = Array.isArray(data) ? data : (data.attendance || data.absensi || data.data || []);
                    if (!arr.length) throw new Error('JSON tidak berisi array absensi (attendance/absensi/data)');
                    records = arr.map(r => ({
                        tanggal: String(r.tanggal || r.date || '').trim(),
                        nama: String(r.nama || r.name || r.karyawan || '').trim(),
                        nik: String(r.nik || r.NIK || r.nip || '').trim(),
                        status: _absNormalizeStatus(r.status || 'Hadir'),
                        masuk: String(r.masuk || r.jamMasuk || r.clockIn || r.checkIn || '').trim(),
                        pulang: String(r.pulang || r.jamPulang || r.clockOut || r.checkOut || '').trim(),
                        keterangan: String(r.keterangan || r.ket || r.note || '').trim()
                    }));
                } else {
                    const rows = _parseCsvText(text.replace(/^\\uFEFF/, ''));
                    if (!rows.length) throw new Error('CSV kosong');
                    const head = rows[0].map(h => String(h).trim().toLowerCase());
                    const idx = name => head.findIndex(h => h === name);
                    const iTgl = idx('tanggal') >= 0 ? idx('tanggal') : idx('date');
                    const iNama = idx('nama') >= 0 ? idx('nama') : (idx('name') >= 0 ? idx('name') : idx('karyawan'));
                    const iNik = Math.max(idx('nik'), idx('nip'));
                    const iStatus = idx('status');
                    const iMasuk = Math.max(idx('masuk'), idx('jammmasuk'), idx('clockin'));
                    const iPulang = Math.max(idx('pulang'), idx('jampulang'), idx('clockout'));
                    const iKet = Math.max(idx('keterangan'), idx('ket'));
                    if (iTgl < 0 || (iNama < 0 && iNik < 0)) throw new Error('Header CSV minimal: tanggal,nama/nik,status,masuk,pulang');
                    records = rows.slice(1).map(r => ({
                        tanggal: String(r[iTgl] || '').trim(),
                        nama: iNama >= 0 ? String(r[iNama] || '').trim() : '',
                        nik: iNik >= 0 ? String(r[iNik] || '').trim() : '',
                        status: _absNormalizeStatus(iStatus >= 0 ? r[iStatus] : 'Hadir'),
                        masuk: iMasuk >= 0 ? String(r[iMasuk] || '').trim() : '',
                        pulang: iPulang >= 0 ? String(r[iPulang] || '').trim() : '',
                        keterangan: iKet >= 0 ? String(r[iKet] || '').trim() : ''
                    }));
                }
                let added = 0, updated = 0, skipped = 0, unknownNames = [];
                const byKey = new Map((appState.attendance || []).map(a => [_absKey(a.employeeId || ('nama:' + String(a.nama || '').toLowerCase()), a.tanggal), a]));
                records.forEach((r, ii) => {
                    if (!/^\\d{4}-\\d{2}-\\d{2}$/.test(r.tanggal) || (!r.nama && !r.nik)) { skipped++; return; }
                    const emp = _empResolve(r.nik, r.nama);
                    const empId = emp ? emp.id : '';
                    const displayName = emp ? emp.nama : r.nama;
                    if (!emp && displayName && !unknownNames.includes(displayName)) unknownNames.push(displayName);
                    const key = _absKey(empId || ('nama:' + String(displayName || '').toLowerCase()), r.tanggal);
                    const existing = byKey.get(key);
                    if (existing) {
                        existing.status = r.status; existing.masuk = r.masuk; existing.pulang = r.pulang; existing.keterangan = r.keterangan; existing.sumber = 'import:' + file.name;
                        updated++;
                    } else {
                        const rec = { id: 'abs-' + Date.now() + '-' + ii, employeeId: empId, nama: displayName, nik: r.nik || (emp ? emp.nik : ''), tanggal: r.tanggal, status: r.status, masuk: r.masuk, pulang: r.pulang, keterangan: r.keterangan, sumber: 'import:' + file.name };
                        appState.attendance.unshift(rec);
                        byKey.set(key, rec);
                        added++;
                    }
                });
                saveAppState();
                _empFillSelects();
                renderAttendance();
                renderPayslips();
                let msg = 'Import absensi: ' + added + ' baru, ' + updated + ' diperbarui' + (skipped ? ', ' + skipped + ' dilewati' : '');
                if (unknownNames.length) msg += '. Nama belum ada di data karyawan: ' + unknownNames.join(', ');
                showToast(msg, unknownNames.length ? 'info' : 'success');
            } catch (e) {
                console.error('handleAttendanceImport', e);
                showToast('Import absensi gagal: ' + (e.message || e), 'error');
            }
        }
        async function exportAttendanceExcel() {
            _ensureEmployeesState();
            const month = _empVal('abs-month') || _empMonthNow();
            const list = _absMonthFiltered().slice().sort((a, b) => String(a.tanggal).localeCompare(String(b.tanggal)) || String(a.nama).localeCompare(String(b.nama)));
            if (!list.length) { showToast('Tidak ada absensi pada ' + month, 'error'); return; }
            try {
                if (typeof XLSX === 'undefined') throw new Error('XLSX tidak termuat');
                const aoa = [..._excelKopAoa(7), ['REKAP ABSENSI KARYAWAN — ' + month], [], ['Tanggal', 'Nama Karyawan', 'NIK', 'Status', 'Jam Masuk', 'Jam Pulang', 'Keterangan'], ...list.map(a => [a.tanggal || '', a.nama || '', a.nik || '', a.status || '', a.masuk || '', a.pulang || '', a.keterangan || ''])];
                const ws = _thtFinishSheet(aoa, 7, { cols: [12, 30, 18, 13, 12, 12, 36], titleRow: _kopLinesForExcel().length + 1 });
                await _thtWriteExcel(ws, 'Absensi ' + month, 'Absensi_' + month + '.xlsx', 'Excel absensi ' + month + ' berhasil disimpan');
            } catch (e) {
                console.error('exportAttendanceExcel', e);
                showToast('Gagal membuat Excel absensi: ' + (e.message || e), 'error');
            }
        }

        // ---------- Slip Gaji ----------
        function prefillSlipFromEmployee() {
            _ensureEmployeesState();
            const emp = _empById(_empVal('slip-emp-select'));
            if (!emp) return;
            const g = document.getElementById('slip-gaji'); if (g) g.value = emp.gajiPokok || 0;
            renderPayslip();
        }
        function _slipHokTotal(emp, periode) {
            _ensureBusinessState();
            if (!emp || !periode) return 0;
            const nama = String(emp.nama || '').trim().toLowerCase();
            let total = 0;
            (appState.hokRecords || []).forEach(h => {
                const samaNama = String(h.nama || '').trim().toLowerCase() === nama;
                const samaEmp = h.employeeId && emp.id && h.employeeId === emp.id;
                if ((samaNama || samaEmp) && _empMonthOf(h.tanggal) === periode) total += Number(h.total) || 0;
            });
            return total;
        }
        function _slipComputeFromInputs() {
            _ensureEmployeesState();
            const emp = _empById(_empVal('slip-emp-select'));
            const periode = _empVal('slip-periode') || _empMonthNow();
            const gaji = Math.max(0, _empNum('slip-gaji') || (emp ? emp.gajiPokok || 0 : 0));
            const tunj = Math.max(0, _empNum('slip-tunjangan'));
            const hok = _slipHokTotal(emp, periode);
            const pot = Math.max(0, _empNum('slip-potongan'));
            const kasbon = Math.max(0, _empNum('slip-kasbon'));
            const pph21 = Math.max(0, _empNum('slip-pph21'));
            const gross = gaji + tunj + hok;
            const net = Math.max(0, gross - pot - kasbon - pph21);
            return { emp: emp, periode: periode, tanggal: _empVal('slip-tanggal') || (appState.rabMeta.tanggal || ''), gaji: gaji, tunjangan: tunj, hok: hok, potongan: pot, kasbon: kasbon, pph21: pph21, gross: gross, net: net, keterangan: _empVal('slip-ket') };
        }
        function _slipComponents(c) {
            const rows = [['Gaji Pokok', c.gaji], ['Tunjangan', c.tunjangan], ['Upah HOK (' + c.periode + ')', c.hok]];
            const potRows = [['Potongan Lain', c.potongan], ['Kasbon', c.kasbon], ['PPh 21', c.pph21]];
            return { rows: rows, potRows: potRows };
        }
        function renderPayslip() {
            _ensureEmployeesState();
            const prev = document.getElementById('slip-preview');
            const c = _slipComputeFromInputs();
            if (!prev) return;
            if (!c.emp) { prev.innerHTML = '<span class="text-slate-400">Pilih karyawan dulu untuk menghitung slip.</span>'; return; }
            const { rows, potRows } = _slipComponents(c);
            const lines = rows.concat(potRows.map(r => [r[0], -Math.abs(Number(r[1]) || 0)]));
            prev.innerHTML = `<div class="text-left space-y-1">
                <p class="font-extrabold text-slate-900 text-sm">${escapeHtmlText(c.emp.nama || '')} <span class="font-normal text-slate-500">· ${escapeHtmlText(c.emp.jabatan || '')} · Periode ${escapeHtmlText(c.periode)}</span></p>
                ${lines.map(r => `<div class="flex justify-between gap-3"><span class="text-slate-600">${escapeHtmlText(r[0])}</span><span class="font-mono font-bold ${r[1] < 0 ? 'text-rose-700' : 'text-slate-800'}">${r[1] < 0 ? '−' : ''}${formatRupiah(Math.abs(r[1]))}</span></div>`).join('')}
                <div class="flex justify-between gap-3 border-t border-slate-300 pt-2 mt-2"><span class="font-extrabold text-slate-900">Gaji Diterima (Bersih)</span><span class="font-mono font-extrabold text-amber-800">${formatRupiah(c.net)}</span></div>
                <p class="text-[11px] text-slate-500">Terbilang: <em class="font-bold not-italic">${escapeHtmlText((terbilangIndonesia(Math.round(c.net)).trim() || 'Nol') + ' Rupiah')}</em></p>
            </div>`;
            _renderSlipPrintSheet(c);
        }
        function _renderSlipPrintSheet(c) {
            const setT = (id_, v) => { const el = document.getElementById(id_); if (el) el.innerText = v == null || v === '' ? '-' : v; };
            c = c || _slipComputeFromInputs();
            setT('slip-out-periode', c.periode);
            setT('slip-out-tanggal', c.tanggal);
            setT('slip-out-nama', c.emp ? c.emp.nama : '');
            setT('slip-out-jabatan', c.emp ? c.emp.jabatan : '');
            setT('slip-out-nik', c.emp ? c.emp.nik : '');
            setT('slip-out-ket', c.keterangan || '-');
            setT('slip-out-ttd', String(appState.rabMeta.direktur || 'Direktur Utama').trim() || 'Direktur Utama');
            const { rows, potRows } = _slipComponents(c);
            const all = rows.concat(potRows.map(r => [r[0], -Math.abs(Number(r[1]) || 0)]));
            const tb = document.getElementById('slip-out-tbody');
            if (tb) tb.innerHTML = all.map((r, i) => `<tr><td class="text-center">${i + 1}</td><td>${escapeHtmlText(r[0])}</td><td class="text-right">${r[1] < 0 ? '−' : ''}${formatRupiah(Math.abs(r[1]))}</td></tr>`).join('');
            setT('slip-out-net', formatRupiah(c.net));
            setT('slip-out-terbilang', (terbilangIndonesia(Math.round(c.net)).trim() || 'Nol') + ' Rupiah');
            applyKop();
            if (typeof applySignImages === 'function') applySignImages();
        }
        function savePayslip() {
            _ensureEmployeesState();
            const c = _slipComputeFromInputs();
            if (!c.emp) { showToast('Pilih karyawan dulu', 'error'); return; }
            const rec = {
                id: 'slip-' + Date.now(),
                employeeId: c.emp.id, nama: c.emp.nama, nik: c.emp.nik || '', jabatan: c.emp.jabatan || '',
                periode: c.periode, tanggal: c.tanggal,
                gajiPokok: c.gaji, tunjangan: c.tunjangan, hok: c.hok,
                potongan: c.potongan, kasbon: c.kasbon, pph21: c.pph21,
                gross: c.gross, net: c.net, keterangan: c.keterangan,
                createdAt: new Date().toISOString()
            };
            const ex = (appState.payslips || []).findIndex(s => s.employeeId === rec.employeeId && s.periode === rec.periode);
            if (ex >= 0) { rec.id = appState.payslips[ex].id; appState.payslips[ex] = rec; }
            else appState.payslips.unshift(rec);
            saveAppState();
            renderPayslips();
            renderPayslip();
            showToast('Slip gaji ' + rec.nama + ' periode ' + rec.periode + ' tersimpan: ' + formatRupiah(rec.net), 'success');
        }
        function removePayslip(id) {
            openConfirmModal('Hapus Slip Gaji', '<p>Slip gaji ini akan dihapus. Lanjutkan?</p>', () => {
                appState.payslips = (appState.payslips || []).filter(s => s.id !== id);
                saveAppState(); renderPayslips();
                showToast('Slip dihapus', 'info');
            });
        }
        function renderPayslips() {
            _ensureEmployeesState();
            const tbody = document.getElementById('slip-tbody');
            if (!tbody) return;
            const list = (appState.payslips || []).slice().sort((a, b) => String(b.periode).localeCompare(String(a.periode)) || String(a.nama).localeCompare(String(b.nama || '')));
            tbody.innerHTML = list.map(s => `<tr class="hover:bg-slate-50">
                <td class="py-2.5 px-3 font-mono text-slate-700">${escapeHtmlText(s.periode || '')}</td>
                <td class="py-2.5 px-3"><span class="font-bold text-slate-900">${escapeHtmlText(s.nama || '')}</span><br><span class="text-slate-400 text-[11px]">${escapeHtmlText(s.jabatan || '')}</span></td>
                <td class="py-2.5 px-3 text-right font-mono text-slate-700 whitespace-nowrap">${formatRupiah(s.gross || 0)}</td>
                <td class="py-2.5 px-3 text-right font-mono text-slate-700 whitespace-nowrap">${formatRupiah(s.hok || 0)}</td>
                <td class="py-2.5 px-3 text-right font-mono text-rose-700 whitespace-nowrap">−${formatRupiah((Number(s.potongan) || 0) + (Number(s.kasbon) || 0) + (Number(s.pph21) || 0))}</td>
                <td class="py-2.5 px-3 text-right font-mono font-bold text-amber-800 whitespace-nowrap">${formatRupiah(s.net || 0)}</td>
                <td class="py-2.5 px-3 text-center whitespace-nowrap">
                    <button type="button" onclick="loadPayslipToForm('${s.id}')" title="Muat ke form" class="btn btn-xs btn-secondary"><i class="fa-solid fa-pen"></i></button>
                    <button type="button" onclick="removePayslip('${s.id}')" title="Hapus" class="btn btn-xs btn-danger"><i class="fa-solid fa-trash-can"></i></button>
                </td>
            </tr>`).join('');
            const empty = document.getElementById('slip-empty');
            if (empty) empty.classList.toggle('hidden', list.length > 0);
        }
        function loadPayslipToForm(id) {
            _ensureEmployeesState();
            const s = (appState.payslips || []).find(x => x.id === id);
            if (!s) return;
            const setV = (id_, v) => { const el = document.getElementById(id_); if (el) el.value = v == null ? '' : v; };
            setV('slip-emp-select', s.employeeId); setV('slip-periode', s.periode); setV('slip-tanggal', s.tanggal);
            setV('slip-gaji', s.gajiPokok); setV('slip-tunjangan', s.tunjangan); setV('slip-potongan', s.potongan); setV('slip-kasbon', s.kasbon); setV('slip-pph21', s.pph21); setV('slip-ket', s.keterangan);
            renderPayslip();
            showToast('Slip ' + s.nama + ' dimuat ke form', 'info');
        }
        async function printPayslipPdf() {
            _ensureEmployeesState();
            const c = _slipComputeFromInputs();
            if (!c.emp) { showToast('Pilih karyawan dulu', 'error'); return; }
            _renderSlipPrintSheet(c);
            const sheet = document.getElementById('slip-print-sheet');
            if (sheet) sheet.classList.remove('hidden');
            document.body.classList.add('print-slip-only');
            const nomor = c.periode + '-' + String(c.emp.nama || 'slip').replace(/[\\s/]+/g, '-');
            document.title = 'SlipGaji_' + _thtFileName(nomor);
            try {
                if (window.thtApi && window.thtApi.printToPdf) {
                    const res = await window.thtApi.printToPdf({ defaultName: 'SlipGaji_' + nomor + '.pdf' });
                    if (res && res.saved) { showToast('PDF slip gaji berhasil disimpan', 'success'); return; }
                    if (res && !res.saved) return;
                }
            } catch (e) { /* fallback */ }
            window.print();
            setTimeout(() => { document.body.classList.remove('print-slip-only'); }, 400);
        }
        async function exportPayslipExcel() {
            _ensureEmployeesState();
            const c = _slipComputeFromInputs();
            if (!c.emp) { showToast('Pilih karyawan dulu', 'error'); return; }
            try {
                if (typeof XLSX === 'undefined') throw new Error('XLSX tidak termuat');
                const { rows, potRows } = _slipComponents(c);
                const pot = potRows.map(r => [r[0], -Math.abs(Number(r[1]) || 0)]);
                const aoa = [
                    ..._excelKopAoa(3),
                    ['SLIP GAJI KARYAWAN — Periode ' + c.periode],
                    [],
                    ['Nama Karyawan', c.emp.nama || ''],
                    ['Jabatan', c.emp.jabatan || ''],
                    ['NIK', c.emp.nik || ''],
                    ['Periode', c.periode],
                    ['Tanggal', c.tanggal || ''],
                    [],
                    ['No', 'Komponen', 'Jumlah (Rp)'],
                    ...rows.map((r, i) => [i + 1, r[0], r[1]]),
                    ...pot.map((r, i) => [rows.length + i + 1, r[0], r[1]]),
                    ['', 'GAJI DITERIMA (BERSIH)', c.net],
                    [],
                    ['Terbilang:', (terbilangIndonesia(Math.round(c.net)).trim() || 'Nol') + ' Rupiah'],
                    ['Keterangan:', c.keterangan || '-']
                ];
                const ws = _thtFinishSheet(aoa, 3, { cols: [6, 34, 22], titleRow: _kopLinesForExcel().length + 1 });
                await _thtWriteExcel(ws, 'Slip Gaji', 'SlipGaji_' + c.periode + '_' + _thtFileName(c.emp.nama || 'karyawan') + '.xlsx', 'Excel slip gaji berhasil disimpan');
            } catch (e) {
                console.error('exportPayslipExcel', e);
                showToast('Gagal membuat Excel slip gaji: ' + (e.message || e), 'error');
            }
        }
        function renderEmployeesAll() {
            _ensureEmployeesState();
            _empFillSelects();
            renderEmployees();
            renderAttendance();
            renderPayslips();
            const per = document.getElementById('slip-periode');
            if (per && !per.value) per.value = _empMonthNow();
            const absM = document.getElementById('abs-month');
            if (absM && !absM.value) absM.value = _empMonthNow();
            const absT = document.getElementById('abs-tanggal');
            if (absT && !absT.value) { const d = new Date(); absT.value = d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }
            renderPayslip();
            _fillHokEmployeeDatalist();
        }

"""

rep("""        function renderBusinessAll() {""", JS_EMP + """        function renderBusinessAll() {""", "JS modul karyawan")

# ================= HOK: tautkan employeeId bila nama cocok =================
rep("""            appState.hokRecords.unshift({
                id: 'hok-' + Date.now(),
                proyekId: r.proyekId,
                proyek: r.proyek,
                nama: nama,""",
"""            const _hokEmp = (typeof _empFindByName === 'function') ? _empFindByName(nama) : null;
            appState.hokRecords.unshift({
                id: 'hok-' + Date.now(),
                employeeId: _hokEmp ? _hokEmp.id : '',
                proyekId: r.proyekId,
                proyek: r.proyek,
                nama: nama,""", "HOK employeeId")

P.write_text(t, encoding="utf-8", newline="\n")
print("patched v1.4.0 OK bytes:", len(t.encode("utf-8")), "crlf:", t.count("\r"))
