# -*- coding: utf-8 -*-
"""v1.5.0 — kelompokkan menu ke dropdown di status bar.

Nav lama: 7 tombol tab datar. Baru: 5 grup dropdown (Pajak, RAB & Proyek,
Dokumen, Keuangan, Karyawan) yang masing-masing memuat fitur terkait.
"""
import re
import sys

P = 'www/index.html'
raw = open(P, encoding='utf-8', newline='').read()
txt = raw.replace('\r\n', '\n')
assert '\r' not in txt, 'file bukan LF murni'


def rep(old, new, label):
    global txt
    n = txt.count(old)
    assert n == 1, ('anchor %s count=%d' % (label, n))
    txt = txt.replace(old, new, 1)


# ------------------------------------------------------------------ 1. CSS
CSS = """        /* ===== Status bar: grup menu dropdown (v1.5.0) ===== */
        .nav-group { position: relative; flex: 0 0 auto; }
        .nav-group-btn { display: inline-flex; align-items: center; gap: .45rem; padding: .5rem .8rem; border-radius: .6rem; font-size: 11.5px; font-weight: 700; color: #cbd5e1; background: rgba(2, 6, 23, .35); border: 1px solid #1e293b; cursor: pointer; white-space: nowrap; transition: background .15s ease, color .15s ease, border-color .15s ease; }
        .nav-group-btn:hover { color: #fff; border-color: #475569; background: #1e293b; }
        .nav-group-btn > i:first-child { font-size: 11px; }
        .nav-caret { font-size: 8px; opacity: .55; transition: transform .15s ease; }
        .nav-group.is-open .nav-caret { transform: rotate(180deg); }
        .nav-group.is-active > .nav-group-btn { color: #fbbf24; border-color: rgba(245, 158, 11, .45); background: rgba(245, 158, 11, .12); }
        .nav-group.is-open > .nav-group-btn { color: #fff; border-color: #64748b; background: #1e293b; }
        .nav-menu { position: absolute; top: calc(100% + 6px); left: 0; z-index: 60; display: none; min-width: 268px; max-width: min(86vw, 330px); padding: .3rem; background: #0b1220; border: 1px solid #1e293b; border-radius: .8rem; box-shadow: 0 20px 44px rgba(0, 0, 0, .6); }
        .nav-group.is-open .nav-menu { display: block; }
        .nav-item { display: flex; align-items: flex-start; gap: .55rem; width: 100%; padding: .5rem .55rem; border: 0; border-radius: .55rem; background: transparent; color: #cbd5e1; text-align: left; cursor: pointer; }
        .nav-item:hover { background: #1e293b; color: #fff; }
        .nav-item i { font-size: 11px; margin-top: .28rem; color: #64748b; }
        .nav-item span { display: block; min-width: 0; }
        .nav-item strong { display: block; font-size: 12px; font-weight: 700; line-height: 1.35; }
        .nav-item small { display: block; font-size: 10px; font-weight: 500; color: #64748b; line-height: 1.3; margin-top: 1px; }
        .nav-item.is-active { background: rgba(245, 158, 11, .14); color: #fbbf24; }
        .nav-item.is-active i, .nav-item.is-active small { color: rgba(251, 191, 36, .85); }
        @media (max-width: 640px) {
            .tht-nav-scroll { flex-wrap: wrap; overflow: visible; row-gap: .4rem; }
            .nav-group { display: contents; }
            .nav-menu { position: static; flex: 1 1 100%; width: 100%; max-width: none; min-width: 0; margin-top: .1rem; }
        }
"""
rep('        .tht-nav-scroll { overflow-x: auto;',
    CSS + '        .tht-nav-scroll { overflow-x: auto;',
    'css-insert')

# --------------------------------------------------------------- 2. MARKUP
START = ('                <div class="tht-nav-scroll flex items-center gap-1.5 sm:gap-1 w-full sm:w-auto">')
END = '                <!-- Right Live Status Indicator on Desktop -->'
i = txt.index(START)
j = txt.index(END, i)
assert j > i

GROUPS = [
    ('pajak', 'Pajak', 'fa-calculator', [
        ('tax', '', 'fa-calculator', 'Kalkulator PPN + PPh', 'Hitung pajak 2 arah dari nilai'),
        ('business', 'sec-pajak', 'fa-calculator', 'Rekap Pajak Bulanan', 'PPN, PPh & hasil akhir per bulan'),
    ]),
    ('pekerjaan', 'RAB & Proyek', 'fa-file-invoice-dollar', [
        ('rab', '', 'fa-file-invoice-dollar', 'Pembuat RAB (Kop CV)', 'RAB otomatis + kop resmi'),
        ('projects', '', 'fa-diagram-project', 'Rekap Proyek', 'Pipeline Draft sampai Dibayar'),
        ('tools', '', 'fa-briefcase', 'Negosiasi, Termin & Checklist', 'Simulasi profit, termin & administrasi'),
    ]),
    ('dokumen', 'Dokumen', 'fa-file-contract', [
        ('invoice', '', 'fa-receipt', 'Invoice & Faktur Pajak', 'Tagihan & e-Faktur'),
        ('business', 'sec-dokumen', 'fa-file-contract', 'Penawaran & BAST', 'Surat penawaran otomatis dari RAB'),
    ]),
    ('keuangan', 'Keuangan', 'fa-hand-holding-dollar', [
        ('business', 'sec-bayar', 'fa-hand-holding-dollar', 'Pembayaran & Piutang', 'Uang masuk per proyek'),
        ('business', 'sec-hok', 'fa-helmet-safety', 'HOK Tukang / Helper', 'Hari kerja & upah harian'),
        ('business', 'sec-stok', 'fa-boxes-stacked', 'Stok Material', 'Stok + harga beli terakhir'),
        ('business', 'sec-foto', 'fa-camera', 'Foto Progres', 'Dokumentasi lapangan'),
        ('business', 'sec-backup', 'fa-database', 'Mirror & Backup', 'Cadangan otomatis database'),
    ]),
    ('karyawan', 'Karyawan', 'fa-users-gear', [
        ('employees', 'sec-emp', 'fa-users-gear', 'Data Karyawan', 'Tambah, edit & status karyawan'),
        ('employees', 'sec-absensi', 'fa-calendar-check', 'Absensi', 'Input manual & import JSON/CSV'),
        ('employees', 'sec-slip', 'fa-money-check-dollar', 'Slip Gaji', 'Komponen gaji, potongan & PPh 21'),
    ]),
]


def group_html(gkey, glabel, gicon, items):
    out = ['                <div class="nav-group" data-group="%s">' % gkey]
    out.append('                    <button type="button" class="nav-group-btn" id="nav-group-%s" aria-haspopup="true" aria-expanded="false" onclick="toggleNavGroup(\'%s\', event)">' % (gkey, gkey))
    out.append('                        <i class="fa-solid %s"></i>' % gicon)
    out.append('                        <span>%s</span>' % glabel)
    out.append('                        <i class="fa-solid fa-chevron-down nav-caret"></i>')
    out.append('                    </button>')
    out.append('                    <div class="nav-menu" id="nav-menu-%s" role="menu">' % gkey)
    for tab, sec, ic, title, sub in items:
        out.append('                        <button type="button" class="nav-item" role="menuitem" data-tab="%s" data-section="%s" onclick="navGo(\'%s\', \'%s\')">' % (tab, sec, tab, sec))
        out.append('                            <i class="fa-solid %s"></i>' % ic)
        out.append('                            <span><strong>%s</strong><small>%s</small></span>' % (title, sub))
        out.append('                        </button>')
    out.append('                    </div>')
    out.append('                </div>')
    return '\n'.join(out)


nav_new = START[:-1] + ' id="tht-nav-groups">\n' + '\n'.join(group_html(*g) for g in GROUPS) + '\n                </div>\n\n'
txt = txt[:i] + nav_new + txt[j:]

# ------------------------------------ 3. ID seksi (deep-link dari dropdown)
def add_id_after(marker, new_id, label):
    """Sisipkan id ke div pembungkus pertama setelah komentar/marker."""
    global txt
    pos = txt.index(marker)
    d = txt.index('<div class="bg-white', pos)
    assert 'id=' not in txt[d:d + 120], label + ': div sudah punya id'
    txt = txt[:d + 4] + ' id="%s"' % new_id + txt[d + 4:]


for cid, sid in [('<!-- 1. REKAP PEMBAYARAN & PIUTANG -->', 'sec-bayar'),
                 ('<!-- 2. HOK TUKANG/HELPER PER PROYEK -->', 'sec-hok'),
                 ('<!-- 3. STOK MATERIAL + HARGA BELI TERAKHIR -->', 'sec-stok'),
                 ('<!-- 4. FOTO DOKUMENTASI PROGRES -->', 'sec-foto'),
                 ('<!-- 5. REKAP PAJAK BULANAN (DETAIL) -->', 'sec-pajak'),
                 ('<!-- 6. DOKUMEN PENAWARAN & BAST -->', 'sec-dokumen'),
                 ('<!-- 7. MIRROR DATABASE + BACKUP OTOMATIS -->', 'sec-backup')]:
    add_id_after(cid, sid, cid)

for h3, sid in [('Data Karyawan</h3>', 'sec-emp'),
                ('Absensi Karyawan</h3>', 'sec-absensi'),
                ('Slip Gaji</h3>', 'sec-slip')]:
    pos = txt.index(h3)
    d = txt.rindex('<div class="bg-white', 0, pos)
    assert 'id=' not in txt[d:d + 120], h3 + ': div sudah punya id'
    txt = txt[:d + 4] + ' id="%s"' % sid + txt[d + 4:]

# ------------------------------------------------------------ 4. switchTab
OLD_NAV = """            const inactiveTabClass = 'nav-tab-btn flex items-center justify-center sm:justify-start gap-1.5 sm:gap-2 px-2.5 sm:px-4 py-2 sm:py-3 rounded-lg sm:rounded-none text-[11px] sm:text-xs font-semibold border border-slate-800 sm:border-0 sm:border-b-2 sm:border-transparent text-slate-300 sm:text-slate-400 bg-industrial-950/50 sm:bg-transparent hover:text-white hover:border-slate-300 transition-all';
            const activeTabClass = 'nav-tab-btn flex items-center justify-center sm:justify-start gap-1.5 sm:gap-2 px-2.5 sm:px-4 py-2 sm:py-3 rounded-lg sm:rounded-none text-[11px] sm:text-xs font-bold border border-amber-500/40 sm:border-0 sm:border-b-2 sm:border-amber-500 text-amber-400 bg-amber-500/15 sm:bg-amber-500/5 transition-all';

            document.querySelectorAll('.nav-tab-btn').forEach(btn => {
                btn.className = inactiveTabClass;
            });
            document.getElementById(`nav-btn-${tabId}`).className = activeTabClass;
"""
NEW_NAV = """            syncNavActive(tabId, sectionId || '');
"""
rep(OLD_NAV, NEW_NAV, 'switchtab-navblock')

rep("""        function switchTab(tabId) {
            document.querySelectorAll('.tab-view').forEach(el => el.classList.add('hidden'));""",
    """        function switchTab(tabId, sectionId) {
            closeNavMenus();
            document.querySelectorAll('.tab-view').forEach(el => el.classList.add('hidden'));""",
    'switchtab-sig')

# tambahkan scroll ke seksi setelah hook terakhir switchTab
rep("""            if (tabId === 'employees') {
                renderEmployeesAll();
            }
        }""",
    """            if (tabId === 'employees') {
                renderEmployeesAll();
            }
            if (sectionId) {
                setTimeout(function () {
                    const target = document.getElementById(sectionId);
                    if (target) target.scrollIntoView({ behavior: 'smooth', block: 'start' });
                }, 90);
            }
        }""",
    'switchtab-scroll')

# ------------------------------------------------- 5. helper nav (JS baru)
NAV_JS = """
        // =====================================================================
        // NAVIGASI GRUP (v1.5.0) — status bar hanya berisi kelompok fitur
        // =====================================================================
        function closeNavMenus(exceptGroup) {
            document.querySelectorAll('.nav-group').forEach(function (grp) {
                if (exceptGroup && grp.dataset.group === exceptGroup) return;
                grp.classList.remove('is-open');
                const btn = grp.querySelector('.nav-group-btn');
                if (btn) btn.setAttribute('aria-expanded', 'false');
            });
        }

        function toggleNavGroup(groupKey, ev) {
            if (ev && ev.stopPropagation) ev.stopPropagation();
            const grp = document.querySelector('.nav-group[data-group="' + groupKey + '"]');
            if (!grp) return;
            const willOpen = !grp.classList.contains('is-open');
            closeNavMenus();
            if (willOpen) {
                grp.classList.add('is-open');
                const btn = grp.querySelector('.nav-group-btn');
                if (btn) btn.setAttribute('aria-expanded', 'true');
            }
        }

        function navGo(tabId, sectionId) {
            closeNavMenus();
            switchTab(tabId, sectionId || '');
        }

        function syncNavActive(tabId, sectionId) {
            document.querySelectorAll('.nav-group').forEach(function (grp) { grp.classList.remove('is-active'); });
            document.querySelectorAll('.nav-item').forEach(function (it) { it.classList.remove('is-active'); });

            const items = document.querySelectorAll('.nav-item[data-tab="' + tabId + '"]');
            let target = null;
            items.forEach(function (it) {
                if (!target && (it.dataset.section || '') === (sectionId || '')) target = it;
            });
            if (!target && items.length) target = items[0];
            if (!target) return;
            target.classList.add('is-active');
            const grp = target.closest('.nav-group');
            if (grp) grp.classList.add('is-active');
        }

        document.addEventListener('click', function (e) {
            if (!e.target.closest || !e.target.closest('.nav-group')) closeNavMenus();
        });
        document.addEventListener('keydown', function (e) {
            if (e.key === 'Escape') closeNavMenus();
        });

"""
rep('        function switchTab(tabId, sectionId) {', NAV_JS + '        function switchTab(tabId, sectionId) {', 'nav-js')

# ---------------------------------------------------------- 6. init aktif
rep("""            showInvoiceDoc(appState.uiDokumen === 'faktur' ? 'faktur' : 'invoice');
        });""",
    """            showInvoiceDoc(appState.uiDokumen === 'faktur' ? 'faktur' : 'invoice');
            syncNavActive('tax', '');
        });""",
    'init-nav')

# ---------------------------------------------------------------- 7. tulis
assert 'id="tht-nav-groups"' in txt
assert txt.count('nav-tab-btn') == 2, txt.count('nav-tab-btn')  # sisa 2 aturan CSS lama
assert txt.count('<div class="nav-group"') == 5
out = txt.replace('\n', '\r\n') if '\r\n' in raw else txt
open(P, 'w', encoding='utf-8', newline='').write(out)
print('patched nav v1.5.0 OK bytes:', len(out), '| crlf:', out.count('\r\n'), '| groups:', txt.count('<div class="nav-group"'))
