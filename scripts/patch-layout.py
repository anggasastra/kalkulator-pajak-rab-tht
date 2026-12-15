import pathlib
p = pathlib.Path(r'C:\Users\ANGGA\Downloads\Kalkulator-Pajak-RAB-THT\www\index.html')
orig = p.read_bytes().decode('utf-8')
eol = '\r\n' if '\r\n' in orig else '\n'
txt = orig.replace('\r\n', '\n')

def rep(old, new, cnt=1):
    global txt
    n = txt.count(old)
    assert n == cnt, f'anchor count {n} != {cnt}: {old[:140]!r}'
    txt = txt.replace(old, new, cnt)

def rep_all(old, new, expected=None):
    global txt
    n = txt.count(old)
    if expected is not None:
        assert n == expected, f'anchor-all count {n} != {expected}: {old[:140]!r}'
    assert n >= 1, f'missing: {old[:140]!r}'
    txt = txt.replace(old, new)

BIG_CSS = """
        /* ===== LAYOUT POLISH v1.1.0: konsisten & responsif semua device ===== */
        html { -webkit-text-size-adjust: 100%; }
        body { overflow-x: hidden; }
        main { width: 100%; }

        /* Nav: scroll horizontal 1 baris di < lg (bukan grid 2x2 pecah).
           Selector berbasis .nav-tab-btn agar tetap aman setelah switchTab menulis ulang className. */
        .tht-nav-scroll { overflow-x: auto; overflow-y: hidden; scrollbar-width: none; -webkit-overflow-scrolling: touch; }
        .tht-nav-scroll::-webkit-scrollbar { display: none; }
        .tht-nav-scroll .nav-tab-btn { flex: 0 0 auto; white-space: nowrap; }
        @media (min-width: 1024px) { .tht-nav-scroll { overflow: visible; } }

        /* Kartu ringkasan: selalu 2 kolom di HP, 4 di desktop */
        .tht-stat-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0.75rem; }
        @media (min-width: 1024px) { .tht-stat-grid { grid-template-columns: repeat(4, minmax(0, 1fr)); } }
        .tht-stat-grid > * { min-width: 0; }

        /* Toolbar: wrap rapi, tombol tidak terpotong */
        .tht-toolbar { display: flex; flex-wrap: wrap; gap: 0.5rem; align-items: center; }
        .tht-toolbar .btn { flex: 0 1 auto; }
        @media (max-width: 639px) {
            .tht-toolbar .btn { flex: 1 1 calc(50% - 0.25rem); }
        }

        /* Tabel: min-width agar scroll horizontal, bukan gepeng */
        .tht-table-scroll { overflow-x: auto; -webkit-overflow-scrolling: touch; border-radius: 0.75rem; }
        .tht-table-scroll table { min-width: 720px; }
        .tht-table-scroll table.tht-table-wide { min-width: 900px; }
        @media print { .tht-table-scroll { overflow: visible; } .tht-table-scroll table { min-width: 0; } }

        /* Form grid: 1 kolom HP kecil, 2 kolom tablet, 12 kolom desktop */
        .tht-form-grid { display: grid; grid-template-columns: minmax(0, 1fr); gap: 0.75rem; }
        @media (min-width: 640px) { .tht-form-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
        @media (min-width: 1024px) {
            .tht-form-grid.cols-12 { grid-template-columns: repeat(12, minmax(0, 1fr)); }
            .tht-form-grid.cols-12 > .span-5 { grid-column: span 5 / span 5; }
            .tht-form-grid.cols-12 > .span-4 { grid-column: span 4 / span 4; }
            .tht-form-grid.cols-12 > .span-3 { grid-column: span 3 / span 3; }
            .tht-form-grid.cols-12 > .span-2 { grid-column: span 2 / span 2; }
        }
        .tht-form-grid > * { min-width: 0; }

        /* Modal DB harga: stack di HP */
        .tht-db-row { display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 0.5rem; align-items: center; }
        .tht-db-row .db-sat { grid-column: 1 / -1; }
        @media (min-width: 640px) {
            .tht-db-row { grid-template-columns: minmax(0, 1fr) 5.5rem 8.5rem 2.25rem; }
            .tht-db-row .db-sat { grid-column: auto; }
        }

        /* Input tidak zoom otomatis di iOS/Android */
        input, select, textarea { max-width: 100%; }
        @media (max-width: 767px) {
            input:not([type=checkbox]):not([type=radio]), select, textarea { font-size: 16px !important; }
        }
"""

# ---------- viewport: tambah viewport-fit (sudah ada meta viewport di head) ----------
rep('<meta name="viewport" content="width=device-width, initial-scale=1.0">',
    '<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">')

# ---------- CSS layout (setelah .kop-mini-logo) ----------
rep('        .kop-mini-logo { height:40px; width:auto; display:block; }',
    '        .kop-mini-logo { height:40px; width:auto; display:block; }\n' + BIG_CSS)

# ---------- NAV: wrapper scroll horizontal (CSS menangani tombolnya) ----------
rep("""            <div class="max-w-7xl mx-auto px-2.5 sm:px-6 lg:px-8 py-1.5 sm:py-0 sm:flex sm:items-center sm:justify-between gap-2">
                <div class="grid grid-cols-2 sm:flex sm:items-center gap-1.5 sm:gap-1 w-full sm:w-auto">""",
    """            <div class="max-w-7xl mx-auto px-2.5 sm:px-6 lg:px-8 py-1.5 sm:py-0 sm:flex sm:items-center sm:justify-between gap-2">
                <div class="tht-nav-scroll flex items-center gap-1.5 sm:gap-1 w-full sm:w-auto">""")

# label nav: satu label utuh semua ukuran (hindari pergantian teks yang bikin lebar lompat)
NAV_MAP = [
    ("Kalkulator Pajak", "Kalkulator PPN + PPh"),
    ("Pembuat RAB", "Pembuat RAB (Kop CV)"),
    ("Invoice & Faktur", "Invoice & Faktur Pajak"),
    ("Rekap Proyek", "Rekap Proyek"),
    ("Nego & Termin", "Negosiasi, Termin & Checklist"),
]
for short, long_ in NAV_MAP:
    rep(f'<span class="sm:hidden truncate">{short}</span>\n                        <span class="hidden sm:inline whitespace-nowrap">{long_}</span>',
        f'<span class="truncate">{long_}</span>')

# ---------- kartu ringkasan RAB ----------
rep('class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 sm:gap-4 no-print"',
    'class="tht-stat-grid no-print"')

# ---------- toolbar (RAB, Invoice, Pajak) ----------
rep_all('class="flex flex-wrap items-center gap-2 shrink-0"', 'class="tht-toolbar shrink-0"', expected=1)
rep_all('class="flex flex-wrap items-center gap-2"', 'class="tht-toolbar"', expected=1)

# ---------- tabel utama RAB + Invoice ----------
rep('<div class="table-responsive rounded-lg border border-slate-300">\n                    <table class="rab-table text-left text-xs">',
    '<div class="tht-table-scroll rounded-lg border border-slate-300">\n                    <table class="rab-table text-left text-xs tht-table-wide">')
rep('<div class="table-responsive rounded-lg border border-slate-300">\n                            <table class="rab-table text-left text-xs">',
    '<div class="tht-table-scroll rounded-lg border border-slate-300">\n                            <table class="rab-table text-left text-xs tht-table-wide">')
rep_all('<table class="rab-table text-left text-xs min-w-[760px]">', '<table class="rab-table text-left text-xs">', expected=1)
rep('<div class="hidden md:block table-responsive">', '<div class="hidden md:block tht-table-scroll">')

# ---------- form RAB di bawah tabel ----------
rep('<div class="grid grid-cols-1 md:grid-cols-12 gap-3 items-end">',
    '<div class="tht-form-grid cols-12 items-end">')
rep('<div class="md:col-span-5">', '<div class="span-5">')
rep('<div class="md:col-span-2">\n                            <label for="rab-form-qty"',
    '<div class="span-2">\n                            <label for="rab-form-qty"')
rep('<div class="md:col-span-2">\n                            <label for="rab-form-satuan"',
    '<div class="span-2">\n                            <label for="rab-form-satuan"')
rep('<div class="md:col-span-3">\n                            <label for="rab-form-modal"', '<div class="span-3">\n                            <label for="rab-form-modal"')

# ---------- modal DB harga ----------
rep('<div class="grid grid-cols-12 gap-2 items-center p-2 rounded-lg border border-slate-200 bg-slate-50/70">',
    '<div class="tht-db-row p-2 rounded-lg border border-slate-200 bg-slate-50/70">')
rep('class="col-span-6 px-2 py-1.5 rounded-lg border border-slate-300 text-xs font-semibold bg-white" placeholder="Uraian"',
    'class="px-2 py-1.5 rounded-lg border border-slate-300 text-xs font-semibold bg-white min-w-0" placeholder="Uraian"')
rep('class="col-span-2 px-2 py-1.5 rounded-lg border border-slate-300 text-xs font-semibold bg-white text-center" placeholder="Satuan"',
    'class="db-sat px-2 py-1.5 rounded-lg border border-slate-300 text-xs font-semibold bg-white text-center" placeholder="Satuan"')
rep('class="col-span-3 px-2 py-1.5 rounded-lg border border-amber-300 text-xs font-mono font-bold bg-white text-right" placeholder="Modal"',
    'class="px-2 py-1.5 rounded-lg border border-amber-300 text-xs font-mono font-bold bg-white text-right min-w-0" placeholder="Modal"')
rep('class="col-span-1 btn btn-xs btn-danger justify-center"',
    'class="btn btn-xs btn-danger justify-center"')

out = txt.replace('\n', eol)
p.write_bytes(out.encode('utf-8'))
print('patched OK bytes:', len(out.encode('utf-8')), 'eol:', repr(eol))
