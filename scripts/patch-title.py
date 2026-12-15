import pathlib
p = pathlib.Path(r'C:\Users\ANGGA\Downloads\Kalkulator-Pajak-RAB-THT\www\index.html')
orig = p.read_bytes().decode('utf-8')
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

# Semua kepala kartu tab: judul penuh di atas, tombol di bawah (tidak numpuk kiri)
rep_all('<div class="flex flex-col lg:flex-row lg:items-center justify-between gap-3">',
        '<div class="flex flex-col gap-3">', expected=3)

# Judul RAB lebih besar & terbaca
rep('<h2 class="text-base sm:text-xl font-extrabold text-slate-900">Pembuat Rencana Anggaran Biaya (RAB)</h2>',
    '<h2 class="text-lg sm:text-xl font-extrabold text-slate-900">Pembuat Rencana Anggaran Biaya (RAB)</h2>')

# Toolbar RAB selebar penuh di bawah judul
rep('<div class="tht-toolbar shrink-0">\n                        <button type="button" onclick="addNewRabRow()"',
    '<div class="tht-toolbar w-full">\n                        <button type="button" onclick="addNewRabRow()"')

# Grid parameter: 2 kolom di HP -> 4 kolom di desktop (2 tempat: RAB & Invoice)
rep_all('<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 pt-3 border-t border-slate-100 bg-slate-50/70 p-3.5 rounded-xl items-end">',
        '<div class="tht-param-grid grid grid-cols-2 lg:grid-cols-4 gap-3 pt-3 border-t border-slate-100 bg-slate-50/70 p-3.5 rounded-xl items-end">', expected=2)

# CSS sel parameter tidak overflow
rep('        /* Input tidak zoom otomatis di iOS/Android */',
    '        .tht-param-grid > * { min-width: 0; }\n        /* Input tidak zoom otomatis di iOS/Android */')

p.write_bytes(txt.encode('utf-8'))
print('patched OK bytes:', len(txt.encode('utf-8')))
