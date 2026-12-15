#!/usr/bin/env python
"""Patch www/index.html: official kop, local vendor assets, favicon, placeholders.

Invariants: assert count==1 for every anchor; preserve LF-only endings.
"""
import re, sys

P = r"C:\Users\ANGGA\Downloads\Kalkulator-Pajak-RAB-THT\www\index.html"
raw = open(P, encoding="utf-8", newline="").read()
txt = raw.replace("\r\n", "\n")
assert "\r" not in txt, "unexpected CR in LF-normalized source"

def rep(old, new, label):
    global txt
    n = txt.count(old)
    assert n == 1, f"{label}: anchor count={n} (expected 1)"
    txt = txt.replace(old, new, 1)

# ---------------------------------------------------------------- head assets
rep("""    <title>Perencanaan & RAB ERP - CV. TRI HASTA TUNGGALINDO</title>
    <!-- Tailwind CSS -->
    <script src="https://cdn.tailwindcss.com"></script>
    <!-- Google Fonts: Inter & JetBrains Mono -->
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet">
    <!-- Font Awesome Icons -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">""",
"""    <title>Kalkulator Pajak & RAB - CV. TRI HASTA TUNGGALINDO</title>
    <meta name="theme-color" content="#0f172a">
    <link rel="icon" type="image/png" sizes="32x32" href="assets/icons/icon-32.png">
    <link rel="apple-touch-icon" sizes="180x180" href="assets/icons/icon-180.png">
    <!-- Tailwind CSS (vendored offline) -->
    <script src="assets/vendor/tailwind.min.js"></script>
    <!-- Fonts: Inter & JetBrains Mono (vendored offline) -->
    <link href="assets/vendor/fonts/fonts.css" rel="stylesheet">
    <!-- Font Awesome Icons (vendored offline) -->
    <link rel="stylesheet" href="assets/vendor/fontawesome/css/all.min.css">""",
"head-assets")

# ---------------------------------------------------------------- kop CSS (append before </style> of first style block)
KOP_CSS = """
        /* ===== KOP RESMI CV. TRI HASTA TUNGGALINDO (dari kit kop-perusahaan) ===== */
        .kop-official { border-bottom:3px double #0066FF; padding-bottom:10px; }
        .kop-official-row { display:flex; align-items:stretch; gap:12px; }
        .kop-official-logo { width:116px; flex-shrink:0; }
        .kop-official-logo img { width:100%; height:auto; display:block; }
        .kop-official-text { display:flex; flex-direction:column; justify-content:space-between; min-width:0; }
        .kop-official-name { font-size:17pt; font-weight:800; color:#F23805; letter-spacing:.4px; line-height:1.12; }
        .kop-official-tag { font-size:9.5pt; font-weight:800; color:#0066FF; letter-spacing:.2px; }
        .kop-official-addr { font-size:9.5pt; color:#475569; line-height:1.45; }
        .kop-official-addr b { color:#1B365D; }
        @media (max-width: 639px) {
            .kop-official-row { flex-direction:column; align-items:center; text-align:center; }
            .kop-official-logo { width:88px; }
            .kop-official-text { align-items:center; }
            .kop-official-name { font-size:13pt; }
            .kop-official-tag { font-size:7.5pt; }
            .kop-official-addr { font-size:8.5pt; }
            .kop-official-tag, .kop-official-addr { overflow-wrap:anywhere; }
        }
        .kop-mini-logo { height:40px; width:auto; display:block; }
"""
# first </style> occurrence closes the main style block
idx = txt.index("</style>")
txt = txt[:idx] + KOP_CSS.lstrip("\n") + txt[idx:]

# ---------------------------------------------------------------- header badge -> real logo
rep("""                <div class="w-9 h-9 sm:w-10 sm:h-10 rounded-xl bg-gradient-to-br from-amber-400 via-amber-500 to-orange-600 flex items-center justify-center text-industrial-950 font-extrabold text-xs sm:text-sm shadow-lg shadow-amber-500/20 shrink-0">
                    THT
                </div>""",
"""                <div class="w-9 h-9 sm:w-10 sm:h-10 rounded-xl bg-white flex items-center justify-center shadow-lg shadow-amber-500/20 shrink-0 overflow-hidden p-1">
                    <img src="assets/logo-tri-hasta.png" alt="Logo CV. TRI HASTA TUNGGALINDO" class="w-full h-full object-contain">
                </div>""",
"header-badge")

rep("""                        <span class="px-1.5 sm:px-2 py-0.5 rounded text-[9px] sm:text-[10px] font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30 shrink-0">
                            MEP & PENGADAAN
                        </span>""",
"""                        <span class="px-1.5 sm:px-2 py-0.5 rounded text-[9px] sm:text-[10px] font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30 shrink-0">
                            KONTRAKTOR MEP & AUTOMATION
                        </span>""",
"header-badge-tag")

# ---------------------------------------------------------------- RAB kop block
RAB_KOP_OLD = """                <!-- KOP SURAT RESMI CV. TRI HASTA TUNGGALINDO -->
                <div class="border-b-4 border-double border-slate-900 pb-4 sm:pb-5 flex flex-col sm:flex-row items-center sm:items-start gap-4 sm:gap-5">
                    <!-- Custom Corporate SVG Logo -->
                    <div class="w-16 h-16 sm:w-20 sm:h-20 shrink-0 flex items-center justify-center">
                        <svg viewBox="0 0 100 100" class="w-full h-full">
                            <rect x="4" y="4" width="92" height="92" rx="18" fill="#0f172a"/>
                            <polygon points="50,16 82,35 82,65 50,84 18,65 18,35" fill="none" stroke="#f59e0b" stroke-width="5"/>
                            <text x="50" y="57" text-anchor="middle" fill="#ffffff" font-family="Inter, sans-serif" font-weight="800" font-size="24">THT</text>
                        </svg>
                    </div>

                    <div class="flex-1 text-center sm:text-left space-y-1 min-w-0">
                        <h2 class="text-lg sm:text-2xl font-extrabold tracking-wide text-slate-950 uppercase">CV. TRI HASTA TUNGGALINDO</h2>
                        <p class="text-[11px] sm:text-sm font-bold text-amber-700 uppercase tracking-wider">Mechanical, Electrical, Plumbing (MEP) & Pengadaan Barang / Jasa</p>
                        <p class="text-[11px] sm:text-xs text-slate-600">Jl. Raya Denpasar - Gilimanuk No. 88, Negara, Kabupaten Jembrana, Bali 82218</p>
                        <p class="text-[11px] sm:text-xs text-slate-600">Telp / WA: (0365) 4501289 | Email: trihastatunggalindo@gmail.com | NPWP: 94.821.456.2-908.000</p>
                    </div>
                </div>"""
RAB_KOP_NEW = """                <!-- KOP SURAT RESMI CV. TRI HASTA TUNGGALINDO -->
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
                </div>"""
rep(RAB_KOP_OLD, RAB_KOP_NEW, "rab-kop")

# ---------------------------------------------------------------- Invoice kop block
INV_KOP_OLD = """                        <!-- KOP SURAT INVOICE -->
                        <div class="border-b-4 border-double border-slate-900 pb-4 flex flex-col sm:flex-row items-center sm:items-start justify-between gap-4">
                            <div class="flex flex-col sm:flex-row items-center sm:items-start gap-3.5 text-center sm:text-left min-w-0">
                                <div class="w-14 h-14 sm:w-16 sm:h-16 shrink-0 flex items-center justify-center">
                                    <svg viewBox="0 0 100 100" class="w-full h-full">
                                        <rect x="4" y="4" width="92" height="92" rx="18" fill="#0f172a"/>
                                        <polygon points="50,16 82,35 82,65 50,84 18,65 18,35" fill="none" stroke="#f59e0b" stroke-width="5"/>
                                        <text x="50" y="57" text-anchor="middle" fill="#ffffff" font-family="Inter, sans-serif" font-weight="800" font-size="24">THT</text>
                                    </svg>
                                </div>
                                <div class="space-y-0.5 min-w-0">
                                    <h2 class="text-base sm:text-lg font-extrabold tracking-wide text-slate-950 uppercase">CV. TRI HASTA TUNGGALINDO</h2>
                                    <p class="text-[11px] font-bold text-amber-700 uppercase">Mechanical, Electrical, Plumbing (MEP) & Pengadaan</p>
                                    <p class="text-[11px] text-slate-600">Jl. Raya Denpasar - Gilimanuk No. 88, Negara, Jembrana, Bali</p>
                                    <p class="text-[11px] text-slate-600">Telp: (0365) 4501289 | NPWP: 94.821.456.2-908.000</p>
                                </div>
                            </div>
                            <div class="text-center sm:text-right shrink-0 w-full sm:w-auto pt-2 sm:pt-0 border-t sm:border-t-0 border-slate-200">
                                <span class="px-3 py-1 rounded-lg bg-slate-900 text-amber-400 font-extrabold text-xs sm:text-sm tracking-widest uppercase inline-block">INVOICE</span>
                                <p class="text-xs font-mono font-bold text-slate-800 mt-2">No: <input type="text" id="inv-no" value="028/INV-THT/XII/2026" onchange="saveAndRenderInvoice()" class="font-mono font-bold text-slate-900 border-b border-slate-300 w-40 sm:w-44 text-center sm:text-right bg-transparent"></p>
                                <p class="text-xs text-slate-600 mt-1">Tgl: <input type="text" id="inv-tgl" value="15 Desember 2026" onchange="saveAndRenderInvoice()" class="text-slate-800 border-b border-slate-300 w-36 text-center sm:text-right bg-transparent"></p>
                            </div>
                        </div>"""
INV_KOP_NEW = """                        <!-- KOP SURAT INVOICE -->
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
                        </div>"""
rep(INV_KOP_OLD, INV_KOP_NEW, "inv-kop")

# Invoice kop right block was inside old flex container; the new .kop-official wrapper now spans it.

# ---------------------------------------------------------------- Faktur Pajak PKP block
rep("""                        <div class="border border-slate-800 p-3 space-y-1 text-[11px] sm:text-xs">
                            <p class="font-bold underline uppercase text-[10px] sm:text-[11px]">Pengusaha Kena Pajak (Penjual BKP / Pemberi JKP):</p>
                            <p>Nama : <strong>CV. TRI HASTA TUNGGALINDO</strong></p>
                            <p class="wrap-cell">Alamat : Jl. Raya Denpasar - Gilimanuk No. 88, Negara, Jembrana, Bali</p>
                            <p>NPWP : <strong>94.821.456.2-908.000</strong></p>
                        </div>""",
"""                        <div class="border border-slate-800 p-3 space-y-1 text-[11px] sm:text-xs">
                            <p class="font-bold underline uppercase text-[10px] sm:text-[11px]">Pengusaha Kena Pajak (Penjual BKP / Pemberi JKP):</p>
                            <p>Nama : <strong>CV. TRI HASTA TUNGGALINDO</strong></p>
                            <p class="wrap-cell">Alamat : Jl. Danau Toba No. 29, Desa Lelateng, Kec. Negara, Kab. Jembrana, Bali 82214</p>
                            <p>NPWP : <strong id="fp-penjual-npwp">94.821.456.2-908.000</strong></p>
                        </div>""",
"faktur-pkp")

# ---------------------------------------------------------------- placeholders (sample fake data -> editable placeholders)
rep("""<input type="text" id="inv-rekening" value="Bank BPD Bali - 018.01.05.00492-1 a.n. CV. TRI HASTA TUNGGALINDO\"""",
"""<input type="text" id="inv-rekening" value="" placeholder="Bank ... - No. ... a.n. CV. TRI HASTA TUNGGALINDO\"""",
"inv-rekening-markup")

rep("""                rekening: 'Bank BPD Bali - 018.01.05.00492-1 a.n. CV. TRI HASTA TUNGGALINDO',""",
"""                rekening: '',""",
"inv-rekening-default")

rep("""<p>NPWP : <strong id="fp-penjual-npwp">94.821.456.2-908.000</strong></p>""",
"""<p>NPWP : <input type="text" id="fp-penjual-npwp-input" value="" placeholder="Isi NPWP CV. TRI HASTA TUNGGALINDO" onchange="syncSellerNpwp(this.value)" class="font-sans font-bold text-slate-900 border-b border-slate-400 bg-transparent w-48"></p><p class="hidden">NPWP : <strong id="fp-penjual-npwp"></strong></p>""",
"fp-npwp-input")

# seller NPWP sync helper + default state (stored in invoiceData.sellerNpwp)
rep("""            invoiceData: {""",
"""            sellerNpwp: '',
            invoiceData: {""",
"seller-npwp-default")

rep("""        function ensureInvoiceData() {""",
"""        function syncSellerNpwp(val) {
            appState.sellerNpwp = val;
            const disp = document.getElementById('fp-penjual-npwp');
            if (disp) disp.innerText = val || '-';
            saveAppState();
        }

        function ensureInvoiceData() {""",
"sync-seller-npwp-fn")

# seller NPWP load at init: populate input + display from stored state
rep("""            loadInvoiceToInputs();
            renderInvoiceAndFaktur();""",
"""            loadInvoiceToInputs();
            renderInvoiceAndFaktur();
            (function(){
                const inp = document.getElementById('fp-penjual-npwp-input');
                const disp = document.getElementById('fp-penjual-npwp');
                const v = appState.sellerNpwp || '';
                if (inp) inp.value = v;
                if (disp) disp.innerText = v || '-';
            })();""",
"seller-npwp-init")

# load/save guard: invoiceData may lack sellerNpwp in old saved states; harmless.

# ---------------------------------------------------------------- write back LF
open(P, "w", encoding="utf-8", newline="").write(txt)
assert open(P, encoding="utf-8", newline="").read().count("\r\n") == 0
print("patched OK, bytes:", len(txt.encode("utf-8")))
