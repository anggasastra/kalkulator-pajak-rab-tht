# Patch v1.3.0 stage 2: implementasi JS fitur bisnis + IPC mirror Electron.
# LF-only, assert anchor count == 1. Jangan jalankan ulang setelah sukses (anchor berubah).
def read(p):
    return open(p, encoding='utf-8', newline='').read().replace('\r\n', '\n')

def write(p, txt):
    open(p, 'w', encoding='utf-8', newline='').write(txt.replace('\n', '\r\n'))

P = 'www/index.html'
txt = read(P)

def rep(old, new, label):
    global txt
    c = txt.count(old)
    assert c == 1, (label, c)
    txt = txt.replace(old, new, 1)

JS_BIZ = r'''        // =====================================================================
        // FITUR BISNIS v1.3.0 (Simpan RAB, Pembayaran, HOK, Stok, Foto, Dokumen, Backup)
        // =====================================================================
        function _bizVal(id) { const el = document.getElementById(id); return el ? el.value : ''; }
        function _bizNum(id) { const el = document.getElementById(id); return el ? (parseFloat(el.value) || 0) : 0; }
        function _todayIdStr() { return new Date().toISOString().slice(0, 10); }
        function _phpMonthFromDateInput(v) {
            const m = String(v || '').match(/(\d{4})-(\d{1,2})/);
            if (!m) return '';
            return m[1] + '-' + String(Math.max(1, Math.min(12, parseInt(m[2], 10) || 1))).padStart(2, '0');
        }
        function _ensureBusinessState() {
            const d = defaultState;
            if (!Array.isArray(appState.payments)) appState.payments = [];
            if (!Array.isArray(appState.hokRecords)) appState.hokRecords = [];
            if (!Array.isArray(appState.stockItems)) appState.stockItems = [];
            if (!Array.isArray(appState.stockMovements)) appState.stockMovements = [];
            if (!Array.isArray(appState.progressPhotos)) appState.progressPhotos = [];
            if (!Array.isArray(appState.rabDrafts)) appState.rabDrafts = [];
            if (!appState.businessDocs || typeof appState.businessDocs !== 'object') appState.businessDocs = JSON.parse(JSON.stringify(d.businessDocs));
            ['penawaran', 'bast'].forEach(k => {
                if (!appState.businessDocs[k] || typeof appState.businessDocs[k] !== 'object') appState.businessDocs[k] = JSON.parse(JSON.stringify(d.businessDocs[k]));
            });
            if (!appState.backupSettings || typeof appState.backupSettings !== 'object') appState.backupSettings = Object.assign({}, d.backupSettings);
        }
        function _bizProjectOptions(selectedId) {
            const projs = Array.isArray(appState.projects) ? appState.projects : [];
            return [{ id: '', nama: '(Proyek manual)', klien: '' }].concat(projs).map(p => {
                const label = escapeHtmlText(p.nama || p.klien || 'Proyek');
                return `<option value="${escapeHtmlText(p.id || '')}" ${selectedId && p.id === selectedId ? 'selected' : ''}>${label}${p.klien ? ' — ' + escapeHtmlText(p.klien) : ''}</option>`;
            }).join('');
        }
        function _bizFillProjectSelects() {
            ['pay-proyek-select', 'hok-proyek-select', 'foto-proyek-select'].forEach(id => {
                const el = document.getElementById(id);
                if (el) { const cur = el.value; el.innerHTML = _bizProjectOptions(cur); el.value = cur; }
            });
            const dl = document.getElementById('stok-datalist');
            if (dl) dl.innerHTML = (appState.stockItems || []).map(s => `<option value="${escapeHtmlText(s.nama)}"></option>`).join('');
        }
        function _bizResolveProject(selectId, manualId, opts) {
            opts = opts || {};
            const sel = document.getElementById(selectId);
            const manual = document.getElementById(manualId);
            const pid = sel ? sel.value : '';
            const manualNama = manual ? manual.value.trim() : '';
            const proj = (appState.projects || []).find(p => p.id === pid);
            if (proj) return { proyekId: proj.id, proyek: proj.nama || proj.klien || manualNama, klien: proj.klien || '' };
            return { proyekId: '', proyek: manualNama || (appState.rabMeta.proyek || ''), klien: '' };
        }

        // ---------- Simpan RAB (draft) + update database harga ----------
        function _thtUpdatePriceDbFromCurrentRab() {
            const db = JSON.parse(JSON.stringify(getPriceDb()));
            const byName = new Map(db.map((p, i) => [String(p.nama || '').trim().toLowerCase(), i]));
            let changed = 0;
            (appState.rabItems || []).forEach(item => {
                const nama = String(item.nama || '').trim();
                if (!nama) return;
                const modal = Math.max(0, Number(item.modalAwal) || 0);
                const key = nama.toLowerCase();
                if (byName.has(key)) {
                    const i = byName.get(key);
                    if (Number(db[i].modalAwal) !== modal || String(db[i].satuan || '') !== String(item.satuan || '')) {
                        db[i].modalAwal = modal;
                        if (item.satuan) db[i].satuan = item.satuan;
                        changed++;
                    }
                } else {
                    db.push({ nama: nama, satuan: item.satuan || 'Unit', modalAwal: modal });
                    byName.set(key, db.length - 1);
                    changed++;
                }
            });
            if (changed > 0) {
                appState.priceDb = db;
                refreshPriceDatalist();
            }
            return changed;
        }
        function saveCurrentRabDraft(opts) {
            opts = opts || {};
            _ensureBusinessState();
            const changed = _thtUpdatePriceDbFromCurrentRab();
            const nomor = String((appState.rabMeta && appState.rabMeta.nomor) || '').trim();
            const snapshot = {
                id: 'rab-draft-' + Date.now(),
                savedAt: new Date().toISOString(),
                nomor: nomor,
                meta: JSON.parse(JSON.stringify(appState.rabMeta || {})),
                settings: JSON.parse(JSON.stringify(appState.rabSettings || {})),
                items: JSON.parse(JSON.stringify(appState.rabItems || [])),
                grandTotal: _currentRabGrandTotal()
            };
            const idx = appState.rabDrafts.findIndex(d => nomor && d.nomor === nomor);
            if (idx >= 0) appState.rabDrafts[idx] = snapshot; else appState.rabDrafts.unshift(snapshot);
            if (appState.rabDrafts.length > 50) appState.rabDrafts.length = 50;
            saveAppState();
            renderRabDrafts();
            if (!opts.silent) {
                showToast('RAB tersimpan sebagai draft' + (nomor ? ' (' + nomor + ')' : '') + (changed ? ' · ' + changed + ' harga di database diperbarui' : ''), 'success');
            }
            return snapshot;
        }
        function saveRabDraftBtn() { saveCurrentRabDraft({ silent: false }); }
        function renderRabDrafts() {
            const el = document.getElementById('rab-drafts-list');
            if (!el) return;
            _ensureBusinessState();
            if (!appState.rabDrafts.length) {
                el.innerHTML = '<p class="text-slate-400">Belum ada draft RAB tersimpan.</p>';
                return;
            }
            el.innerHTML = appState.rabDrafts.map(d => {
                const when = (() => { try { return new Date(d.savedAt).toLocaleString('id-ID'); } catch (e) { return d.savedAt || ''; } })();
                const m = d.meta || {};
                return `<div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 p-3 rounded-xl border border-slate-200 bg-slate-50/70">
                    <div class="min-w-0">
                        <p class="font-bold text-slate-900 truncate">${escapeHtmlText(d.nomor || '(tanpa nomor)')} <span class="font-normal text-slate-500">· ${escapeHtmlText(when)}</span></p>
                        <p class="text-slate-600 truncate">${escapeHtmlText(m.proyek || '')} — ${escapeHtmlText(m.klien || '')}</p>
                        <p class="text-[11px] text-slate-500">${(d.items || []).length} item · <span class="font-mono font-bold text-slate-800">${formatRupiah(d.grandTotal || 0)}</span></p>
                    </div>
                    <div class="flex gap-1.5 shrink-0 no-print">
                        <button type="button" onclick="loadRabDraft('${d.id}')" class="btn btn-xs btn-primary"><i class="fa-solid fa-upload"></i> Muat</button>
                        <button type="button" onclick="removeRabDraft('${d.id}')" class="btn btn-xs btn-danger"><i class="fa-solid fa-trash-can"></i></button>
                    </div>
                </div>`;
            }).join('');
        }
        function loadRabDraft(id) {
            const d = (appState.rabDrafts || []).find(x => x.id === id);
            if (!d) return;
            openConfirmModal('Muat Draft RAB', `<p>RAB saat ini akan diganti dengan draft <strong>${escapeHtmlText(d.nomor || '')}</strong> (${formatRupiah(d.grandTotal || 0)}). Lanjutkan?</p>`, () => {
                appState.rabMeta = JSON.parse(JSON.stringify(d.meta || appState.rabMeta));
                appState.rabSettings = JSON.parse(JSON.stringify(d.settings || appState.rabSettings));
                appState.rabItems = JSON.parse(JSON.stringify(d.items || []));
                saveAppState();
                loadRabMetaToInputs();
                renderRabTable();
                syncRabToNegotiation(false);
                calculateTerminSchedule();
                showToast('Draft RAB dimuat: ' + (d.nomor || ''), 'success');
            });
        }
        function removeRabDraft(id) {
            openConfirmModal('Hapus Draft RAB', '<p>Draft RAB ini akan dihapus dari daftar tersimpan. Lanjutkan?</p>', () => {
                appState.rabDrafts = (appState.rabDrafts || []).filter(x => x.id !== id);
                saveAppState();
                renderRabDrafts();
                showToast('Draft RAB dihapus', 'info');
            });
        }
        function printRabWithSave() {
            saveCurrentRabDraft({ silent: true });
            document.body.classList.remove('print-penawaran-only', 'print-bast-only', 'print-foto-only');
            window.print();
        }

        // ---------- Rekap pembayaran & piutang ----------
        function addPaymentRecord() {
            _ensureBusinessState();
            const jumlah = Math.max(0, _bizNum('pay-jumlah'));
            if (!(jumlah > 0)) { showToast('Jumlah pembayaran harus lebih dari Rp 0', 'error'); return; }
            const r = _bizResolveProject('pay-proyek-select', 'pay-proyek-manual');
            const klien = _bizVal('pay-klien').trim() || r.klien;
            const rec = {
                id: 'pay-' + Date.now(),
                proyekId: r.proyekId,
                proyek: r.proyek,
                klien: klien,
                tanggal: _bizVal('pay-tanggal').trim() || (appState.rabMeta.tanggal || ''),
                jumlah: jumlah,
                metode: _bizVal('pay-metode') || 'Transfer',
                keterangan: _bizVal('pay-ket').trim()
            };
            appState.payments.unshift(rec);
            saveAppState();
            renderPayments();
            const j = document.getElementById('pay-jumlah'); if (j) j.value = '';
            const kt = document.getElementById('pay-ket'); if (kt) kt.value = '';
            showToast('Pembayaran ' + formatRupiah(jumlah) + ' tercatat untuk ' + rec.proyek, 'success');
        }
        function removePaymentRecord(id) {
            openConfirmModal('Hapus Pembayaran', '<p>Catatan pembayaran ini akan dihapus. Lanjutkan?</p>', () => {
                appState.payments = (appState.payments || []).filter(p => p.id !== id);
                saveAppState();
                renderPayments();
                showToast('Pembayaran dihapus', 'info');
            });
        }
        function _bizProjectPaidMap() {
            const map = {};
            (appState.payments || []).forEach(p => {
                const key = p.proyekId || String(p.proyek || '').trim().toLowerCase();
                if (!map[key]) map[key] = 0;
                map[key] += Number(p.jumlah) || 0;
            });
            return map;
        }
        function renderPayments() {
            _ensureBusinessState();
            const tbody = document.getElementById('pay-tbody');
            if (!tbody) return;
            const q = String(_bizVal('pay-search') || '').trim().toLowerCase();
            const list = (appState.payments || []).filter(p => !q || String(p.proyek || '').toLowerCase().includes(q) || String(p.klien || '').toLowerCase().includes(q));
            const paidMap = _bizProjectPaidMap();
            const projs = Array.isArray(appState.projects) ? appState.projects : [];
            let totalNilai = 0;
            projs.forEach(p => { totalNilai += Number(p.nilai) || 0; });
            const totalBayar = (appState.payments || []).reduce((s, p) => s + (Number(p.jumlah) || 0), 0);
            const setNum = (id, v) => { const el = document.getElementById(id); if (el) el.innerText = v; };
            setNum('pay-sum-nilai', formatRupiah(totalNilai));
            setNum('pay-sum-bayar', formatRupiah(totalBayar));
            setNum('pay-sum-sisa', formatRupiah(Math.max(0, totalNilai - totalBayar)));
            setNum('pay-sum-count', String((appState.payments || []).length));
            const byProj = document.getElementById('pay-by-project');
            if (byProj) {
                const keys = {};
                (appState.payments || []).forEach(p => { const k = p.proyekId || String(p.proyek || '').trim().toLowerCase(); if (!keys[k]) keys[k] = p; });
                const parts = [];
                projs.forEach(p => {
                    const paid = paidMap[p.id] || 0;
                    const sisa = Math.max(0, (Number(p.nilai) || 0) - paid);
                    parts.push(`<div class="flex flex-wrap items-center justify-between gap-2 p-2.5 rounded-lg border border-slate-200 bg-slate-50/70"><span class="font-bold text-slate-800">${escapeHtmlText(p.nama || p.klien || 'Proyek')} <span class="font-normal text-slate-400">${escapeHtmlText(p.klien || '')}</span></span><span class="font-mono">Terbayar <strong class="text-emerald-700">${formatRupiah(paid)}</strong> · Sisa <strong class="text-rose-600">${formatRupiah(sisa)}</strong> dari ${formatRupiah(p.nilai || 0)}</span></div>`);
                });
                Object.keys(keys).forEach(k => {
                    if (projs.some(p => p.id === k)) return;
                    const p = keys[k];
                    parts.push(`<div class="flex flex-wrap items-center justify-between gap-2 p-2.5 rounded-lg border border-slate-200 bg-slate-50/70"><span class="font-bold text-slate-800">${escapeHtmlText(p.proyek || 'Proyek')} <span class="font-normal text-slate-400">${escapeHtmlText(p.klien || '')}</span></span><span class="font-mono">Terbayar <strong class="text-emerald-700">${formatRupiah(paidMap[k] || 0)}</strong> (proyek manual)</span></div>`);
                });
                byProj.innerHTML = parts.join('') || '<p class="text-slate-400">Belum ada proyek/pembayaran untuk dihitung piutangnya.</p>';
            }
            tbody.innerHTML = list.map(p => `<tr class="hover:bg-slate-50">
                <td class="py-2.5 px-3 whitespace-nowrap text-slate-600">${escapeHtmlText(p.tanggal || '')}</td>
                <td class="py-2.5 px-3"><span class="font-bold text-slate-900">${escapeHtmlText(p.proyek || '')}</span><br><span class="text-slate-500">${escapeHtmlText(p.klien || '')}</span></td>
                <td class="py-2.5 px-3 text-right font-mono font-bold text-emerald-700 whitespace-nowrap">${formatRupiah(p.jumlah || 0)}</td>
                <td class="py-2.5 px-3 text-slate-600">${escapeHtmlText(p.metode || '')}${p.keterangan ? ' — ' + escapeHtmlText(p.keterangan) : ''}</td>
                <td class="py-2.5 px-3 text-center"><button type="button" onclick="removePaymentRecord('${p.id}')" class="btn btn-xs btn-danger"><i class="fa-solid fa-trash-can"></i></button></td>
            </tr>`).join('');
            const empty = document.getElementById('pay-empty');
            if (empty) empty.classList.toggle('hidden', list.length > 0);
        }

        // ---------- HOK per proyek ----------
        function addHokRecord() {
            _ensureBusinessState();
            const nama = _bizVal('hok-nama').trim();
            if (!nama) { showToast('Isi nama pekerja terlebih dahulu', 'error'); return; }
            const r = _bizResolveProject('hok-proyek-select', '');
            const hari = Math.max(0, _bizNum('hok-hari'));
            const upah = Math.max(0, _bizNum('hok-upah'));
            if (!(hari > 0)) { showToast('HOK (hari) harus lebih dari 0', 'error'); return; }
            appState.hokRecords.unshift({
                id: 'hok-' + Date.now(),
                proyekId: r.proyekId,
                proyek: r.proyek,
                nama: nama,
                peran: _bizVal('hok-peran') || 'Tukang',
                tanggal: _bizVal('hok-tanggal').trim() || (appState.rabMeta.tanggal || ''),
                hari: hari,
                upahPerHari: upah,
                total: hari * upah
            });
            saveAppState();
            renderHok();
            showToast('HOK ' + nama + ' tercatat: ' + hari + ' hari × ' + formatRupiah(upah), 'success');
        }
        function removeHokRecord(id) {
            openConfirmModal('Hapus HOK', '<p>Catatan HOK ini akan dihapus. Lanjutkan?</p>', () => {
                appState.hokRecords = (appState.hokRecords || []).filter(h => h.id !== id);
                saveAppState();
                renderHok();
                showToast('HOK dihapus', 'info');
            });
        }
        function renderHok() {
            _ensureBusinessState();
            const tbody = document.getElementById('hok-tbody');
            if (!tbody) return;
            const list = appState.hokRecords || [];
            const totalHari = list.reduce((s, h) => s + (Number(h.hari) || 0), 0);
            const totalUpah = list.reduce((s, h) => s + (Number(h.total) || 0), 0);
            const tukang = list.filter(h => h.peran === 'Tukang').reduce((s, h) => s + (Number(h.total) || 0), 0);
            const helper = list.filter(h => h.peran === 'Helper').reduce((s, h) => s + (Number(h.total) || 0), 0);
            const setNum = (id, v) => { const el = document.getElementById(id); if (el) el.innerText = v; };
            setNum('hok-sum-hari', String(totalHari) + ' hari');
            setNum('hok-sum-upah', formatRupiah(totalUpah));
            setNum('hok-sum-tukang', formatRupiah(tukang));
            setNum('hok-sum-helper', formatRupiah(helper));
            const byProj = {};
            list.forEach(h => {
                const k = h.proyekId || String(h.proyek || '').trim().toLowerCase() || '(tanpa proyek)';
                if (!byProj[k]) byProj[k] = { nama: h.proyek || '(tanpa proyek)', hari: 0, total: 0 };
                byProj[k].hari += Number(h.hari) || 0;
                byProj[k].total += Number(h.total) || 0;
            });
            const sumEl = document.getElementById('hok-summary');
            if (sumEl) {
                sumEl.innerHTML = Object.keys(byProj).sort().map(k => {
                    const g = byProj[k];
                    return `<div class="flex flex-wrap items-center justify-between gap-2 p-2.5 rounded-lg border border-slate-200 bg-slate-50/70"><span class="font-bold text-slate-800">${escapeHtmlText(g.nama)}</span><span class="font-mono">${g.hari} HOK · <strong class="text-amber-800">${formatRupiah(g.total)}</strong></span></div>`;
                }).join('') || '<p class="text-slate-400">Belum ada ringkasan per proyek.</p>';
            }
            tbody.innerHTML = list.map(h => `<tr class="hover:bg-slate-50">
                <td class="py-2.5 px-3 whitespace-nowrap text-slate-600">${escapeHtmlText(h.tanggal || '')}</td>
                <td class="py-2.5 px-3"><span class="font-bold text-slate-900">${escapeHtmlText(h.nama || '')}</span><br><span class="${h.peran === 'Helper' ? 'text-emerald-600' : 'text-blue-600'} font-bold text-[11px]">${escapeHtmlText(h.peran || '')}</span></td>
                <td class="py-2.5 px-3 text-slate-700">${escapeHtmlText(h.proyek || '')}</td>
                <td class="py-2.5 px-3 text-center font-mono font-bold text-slate-900">${h.hari}</td>
                <td class="py-2.5 px-3 text-right font-mono text-slate-700 whitespace-nowrap">${formatRupiah(h.upahPerHari || 0)}</td>
                <td class="py-2.5 px-3 text-right font-mono font-bold text-amber-800 whitespace-nowrap">${formatRupiah(h.total || 0)}</td>
                <td class="py-2.5 px-3 text-center"><button type="button" onclick="removeHokRecord('${h.id}')" class="btn btn-xs btn-danger"><i class="fa-solid fa-trash-can"></i></button></td>
            </tr>`).join('');
            const empty = document.getElementById('hok-empty');
            if (empty) empty.classList.toggle('hidden', list.length > 0);
        }

        // ---------- Stok material + harga beli terakhir ----------
        function _stockKey(nama) { return String(nama || '').trim().toLowerCase(); }
        function _stockFind(nama) { return (appState.stockItems || []).find(s => _stockKey(s.nama) === _stockKey(nama)); }
        function addStockMovement() {
            _ensureBusinessState();
            const nama = _bizVal('stok-nama').trim();
            if (!nama) { showToast('Isi nama material terlebih dahulu', 'error'); return; }
            const jenis = _bizVal('stok-jenis') || 'masuk';
            const qty = Math.max(0, _bizNum('stok-qty'));
            const harga = Math.max(0, _bizNum('stok-harga'));
            const satuan = _bizVal('stok-satuan').trim() || 'Unit';
            const tanggal = _bizVal('stok-tanggal').trim() || (appState.rabMeta.tanggal || '');
            let item = _stockFind(nama);
            if (!item) {
                item = { id: 'stok-' + Date.now(), nama: nama, satuan: satuan, stok: 0, hargaBeliTerakhir: harga };
                appState.stockItems.unshift(item);
            }
            if (jenis === 'keluar') {
                if (qty > (Number(item.stok) || 0)) {
                    showToast('Stok ' + item.nama + ' tidak mencukupi (tersisa ' + item.stok + ')', 'error');
                    return;
                }
                item.stok = Math.max(0, (Number(item.stok) || 0) - qty);
            } else {
                item.stok = (Number(item.stok) || 0) + qty;
                if (harga > 0) item.hargaBeliTerakhir = harga;
            }
            if (satuan) item.satuan = satuan;
            appState.stockMovements.unshift({ id: 'mov-' + Date.now(), nama: item.nama, jenis: jenis, qty: qty, harga: harga, satuan: item.satuan, tanggal: tanggal });
            if (harga > 0) {
                const db = JSON.parse(JSON.stringify(getPriceDb()));
                const idx = db.findIndex(p => String(p.nama || '').trim().toLowerCase() === _stockKey(item.nama));
                if (idx >= 0) { db[idx].modalAwal = harga; if (item.satuan) db[idx].satuan = item.satuan; }
                else db.push({ nama: item.nama, satuan: item.satuan || 'Unit', modalAwal: harga });
                appState.priceDb = db;
            }
            saveAppState();
            refreshPriceDatalist();
            renderStock();
            showToast((jenis === 'keluar' ? 'Material keluar: ' : 'Material masuk: ') + item.nama + ' ' + qty + ' ' + item.satuan + (harga > 0 ? ' @ ' + formatRupiah(harga) + ' (database harga diperbarui)' : ''), 'success');
        }
        function removeStockItem(id) {
            openConfirmModal('Hapus Material Stok', '<p>Material ini dan stoknya akan dihapus dari daftar stok. Lanjutkan?</p>', () => {
                appState.stockItems = (appState.stockItems || []).filter(s => s.id !== id);
                saveAppState();
                renderStock();
                showToast('Material stok dihapus', 'info');
            });
        }
        function renderStock() {
            _ensureBusinessState();
            const tbody = document.getElementById('stok-tbody');
            if (!tbody) return;
            const items = appState.stockItems || [];
            const totalValue = items.reduce((s, it) => s + (Number(it.stok) || 0) * (Number(it.hargaBeliTerakhir) || 0), 0);
            const movs = appState.stockMovements || [];
            const setNum = (id, v) => { const el = document.getElementById(id); if (el) el.innerText = v; };
            setNum('stok-sum-items', String(items.length));
            setNum('stok-sum-value', formatRupiah(totalValue));
            setNum('stok-sum-in', String(movs.filter(m => m.jenis === 'masuk').reduce((s, m) => s + (Number(m.qty) || 0), 0)));
            setNum('stok-sum-out', String(movs.filter(m => m.jenis === 'keluar').reduce((s, m) => s + (Number(m.qty) || 0), 0)));
            tbody.innerHTML = items.map(s => `<tr class="hover:bg-slate-50">
                <td class="py-2.5 px-3 font-bold text-slate-900">${escapeHtmlText(s.nama || '')}</td>
                <td class="py-2.5 px-3 text-center text-slate-600">${escapeHtmlText(s.satuan || '')}</td>
                <td class="py-2.5 px-3 text-right font-mono font-extrabold ${ (Number(s.stok)||0) <= 0 ? 'text-rose-600' : 'text-slate-900'}">${s.stok}</td>
                <td class="py-2.5 px-3 text-right font-mono text-blue-700 whitespace-nowrap">${formatRupiah(s.hargaBeliTerakhir || 0)}</td>
                <td class="py-2.5 px-3 text-right font-mono font-bold text-slate-800 whitespace-nowrap">${formatRupiah((Number(s.stok)||0) * (Number(s.hargaBeliTerakhir)||0))}</td>
                <td class="py-2.5 px-3 text-center"><button type="button" onclick="removeStockItem('${s.id}')" class="btn btn-xs btn-danger"><i class="fa-solid fa-trash-can"></i></button></td>
            </tr>`).join('');
            const empty = document.getElementById('stok-empty');
            if (empty) empty.classList.toggle('hidden', items.length > 0);
            const movEl = document.getElementById('stok-movements');
            if (movEl) {
                movEl.innerHTML = movs.slice(0, 12).map(m => {
                    const masuk = m.jenis === 'masuk';
                    return `<div class="flex flex-wrap items-center justify-between gap-2 py-1.5 border-b border-slate-100 last:border-0"><span><span class="badge-status ${masuk ? 'st-disetujui' : 'st-dibayar'}" style="${masuk ? '' : 'background:#fff1f2;color:#be123c'}">${masuk ? 'MASUK' : 'KELUAR'}</span> <strong class="text-slate-800">${escapeHtmlText(m.nama || '')}</strong> <span class="font-mono font-bold">${m.qty} ${escapeHtmlText(m.satuan || '')}</span>${(Number(m.harga)||0) > 0 && masuk ? ' @ ' + formatRupiah(m.harga) : ''}</span><span class="text-slate-400">${escapeHtmlText(m.tanggal || '')}</span></div>`;
                }).join('') || '<p class="text-slate-400">Belum ada mutasi.</p>';
            }
            const dl = document.getElementById('stok-datalist');
            if (dl) dl.innerHTML = items.map(s => `<option value="${escapeHtmlText(s.nama)}"></option>`).join('');
        }

        // ---------- Foto dokumentasi progres ----------
        function _compressPhotoFileToJpeg(file, maxW, cb) {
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
                    cb(canvas.toDataURL('image/jpeg', 0.75));
                } finally { URL.revokeObjectURL(url); }
            };
            img.onerror = () => { URL.revokeObjectURL(url); showToast('Gagal membaca salah satu foto', 'error'); cb(null); };
            img.src = url;
        }
        function handleProgressPhotos(input) {
            const live = input.files;
            const files = [];
            if (live) for (let i = 0; i < live.length; i++) files.push(live[i]);
            input.value = '';
            if (!files.length) return;
            _ensureBusinessState();
            const r = _bizResolveProject('foto-proyek-select', '');
            const tanggal = _bizVal('foto-tanggal').trim() || (appState.rabMeta.tanggal || '');
            const ketUmum = _bizVal('foto-ket').trim();
            let done = 0;
            files.forEach(file => {
                _compressPhotoFileToJpeg(file, 800, (dataUrl) => {
                    done++;
                    if (dataUrl) {
                        appState.progressPhotos.unshift({
                            id: 'foto-' + Date.now() + '-' + done,
                            proyekId: r.proyekId,
                            proyek: r.proyek,
                            tanggal: tanggal,
                            keterangan: ketUmum || file.name.replace(/\.[^.]+$/, '').replace(/[-_]+/g, ' '),
                            dataUrl: dataUrl,
                            ikutCetak: true
                        });
                        saveAppState();
                        renderProgressPhotos();
                    }
                    if (done === files.length) showToast(files.length + ' foto progres ditambahkan' + (ketUmum ? ' untuk ' + r.proyek : ''), 'success');
                });
            });
        }
        function updatePhotoField(id, field, value) {
            const p = (appState.progressPhotos || []).find(x => x.id === id);
            if (!p) return;
            if (field === 'ikutCetak') p.ikutCetak = !!value; else p[field] = value;
            saveAppState();
            renderProgressPhotos();
        }
        function removeProgressPhoto(id) {
            openConfirmModal('Hapus Foto', '<p>Foto progres ini akan dihapus. Lanjutkan?</p>', () => {
                appState.progressPhotos = (appState.progressPhotos || []).filter(x => x.id !== id);
                saveAppState();
                renderProgressPhotos();
                showToast('Foto dihapus', 'info');
            });
        }
        function renderProgressPhotos() {
            _ensureBusinessState();
            const grid = document.getElementById('foto-grid');
            if (!grid) return;
            const empty = document.getElementById('foto-empty');
            const list = appState.progressPhotos || [];
            if (empty) empty.classList.toggle('hidden', list.length > 0);
            grid.innerHTML = list.map(p => `<div class="rounded-xl border border-slate-200 overflow-hidden bg-slate-50/70">
                <img src="${p.dataUrl}" alt="Foto progres" class="w-full h-40 object-contain bg-white">
                <div class="p-2.5 space-y-1.5">
                    <input type="text" value="${escapeHtmlText(p.keterangan || '')}" onchange="updatePhotoField('${p.id}', 'keterangan', this.value)" class="w-full px-2 py-1.5 rounded-lg border border-slate-300 text-[11px] font-semibold bg-white" placeholder="Keterangan foto">
                    <p class="text-[10px] text-slate-500 truncate">${escapeHtmlText(p.tanggal || '')} · ${escapeHtmlText(p.proyek || '')}</p>
                    <div class="flex items-center justify-between gap-2">
                        <label class="flex items-center gap-1.5 text-[11px] font-bold text-slate-700 cursor-pointer"><input type="checkbox" ${p.ikutCetak ? 'checked' : ''} onchange="updatePhotoField('${p.id}', 'ikutCetak', this.checked)" class="w-3.5 h-3.5"> Ikut Cetak</label>
                        <button type="button" onclick="removeProgressPhoto('${p.id}')" class="btn btn-xs btn-danger"><i class="fa-solid fa-trash-can"></i></button>
                    </div>
                </div>
            </div>`).join('');
        }
        async function printProgressPhotos() {
            _ensureBusinessState();
            const selected = (appState.progressPhotos || []).filter(p => p.ikutCetak);
            if (!selected.length) { showToast('Centang Ikut Cetak pada minimal satu foto terlebih dahulu', 'error'); return; }
            const content = document.getElementById('foto-print-content');
            if (!content) return;
            content.innerHTML = `<div class="doc-sheet"><h3 class="text-base font-extrabold uppercase text-center mb-1">DOKUMENTASI PROGRES PEKERJAAN</h3><p class="text-xs text-center mb-4">${escapeHtmlText(appState.rabMeta.proyek || '')} — ${escapeHtmlText(appState.rabMeta.klien || '')}</p>` +
                selected.map((p, i) => `<div class="foto-print-card"><img class="foto-print-img" src="${p.dataUrl}" alt="Foto progres"><p class="text-xs mt-2"><strong>Foto ${i + 1}.</strong> ${escapeHtmlText(p.keterangan || '')} <span style="color:#64748b">(${escapeHtmlText(p.tanggal || '')} · ${escapeHtmlText(p.proyek || '')})</span></p></div>`).join('') + '</div>';
            const sheet = document.getElementById('foto-print-sheet');
            if (sheet) sheet.classList.remove('hidden');
            document.body.classList.add('print-foto-only');
            document.title = 'FotoProgres_' + _thtFileName(appState.rabMeta.nomor || 'Proyek');
            try {
                if (window.thtApi && window.thtApi.printToPdf) {
                    const res = await window.thtApi.printToPdf({ defaultName: 'FotoProgres_' + (appState.rabMeta.nomor || '').replace(/\//g, '-') + '.pdf' });
                    if (res && res.saved) showToast('PDF foto progres berhasil disimpan', 'success');
                    if (res && !res.saved) return;
                }
            } catch (e) { /* fallback */ }
            window.print();
            setTimeout(() => {
                document.body.classList.remove('print-foto-only');
                if (sheet) sheet.classList.add('hidden');
            }, 400);
        }

        // ---------- Rekap pajak bulanan detail ----------
        function _taxMonthlyEntries() {
            _ensureBusinessState();
            const byKey = new Map();
            const merge = (entry) => {
                const key = entry.key;
                if (!byKey.has(key)) byKey.set(key, entry);
                else {
                    const cur = byKey.get(key);
                    cur.dpp += entry.dpp; cur.ppn += entry.ppn; cur.pph += entry.pph; cur.result += entry.result;
                }
            };
            (appState.taxHistory || []).forEach(h => {
                const month = h.month || _todayIdStr().slice(0, 7);
                const mode = h.mode || '';
                merge({
                    key: 'hist:' + month + ':' + mode + ':' + (h.input || 0),
                    month: month,
                    sumber: (mode.includes('+Pajak') ? 'Kalkulator (DPP + Pajak)' : mode.includes('-Pajak') ? 'Kalkulator (Inklusif)' : 'Riwayat Pajak') + ' · ' + (h.time || ''),
                    dpp: Number(h.dpp) || 0, ppn: Number(h.ppn) || 0, pph: Number(h.pph) || 0, result: Number(h.result) || 0
                });
            });
            (appState.rabDrafts || []).forEach(d => {
                const nomor = String(d.nomor || '').trim();
                if (!nomor || !(Number(d.grandTotal) > 0)) return;
                const s = d.settings || {};
                const ppnRate = (Number(s.ppnPct) || 0) / 100;
                const pphRate = (Number(s.pphPct) || 0) / 100;
                const dpp = Math.round((Number(d.grandTotal) || 0) / (1 + ppnRate));
                const ppn = (Number(d.grandTotal) || 0) - dpp;
                const pph = Math.round(dpp * pphRate);
                const month = _phpMonthFromDateInput(d.savedAt) || _todayIdStr().slice(0, 7);
                merge({
                    key: 'draft-rab:' + nomor + ':' + month,
                    month: month,
                    sumber: 'RAB Tersimpan ' + nomor + ' · ' + ((d.meta && d.meta.proyek) || ''),
                    dpp: dpp, ppn: ppn, pph: pph, result: Number(d.grandTotal) || 0
                });
            });
            const manual = (appState.taxHistory || []).filter(h => String(h.mode || '').startsWith('Manual'));
            manual.forEach(h => {
                const month = h.month || _todayIdStr().slice(0, 7);
                merge({
                    key: 'hist:' + month + ':' + (h.mode || '') + ':' + (h.input || 0),
                    month: month,
                    sumber: (h.mode || 'Manual') + ' · ' + (h.time || ''),
                    dpp: Number(h.dpp) || 0, ppn: Number(h.ppn) || 0, pph: Number(h.pph) || 0, result: Number(h.result) || 0
                });
            });
            return Array.from(byKey.values()).sort((a, b) => String(a.month).localeCompare(String(b.month)) || String(a.sumber).localeCompare(String(b.sumber)));
        }
        function _selectedTaxMonth() {
            const el = document.getElementById('taxm-month');
            const v = el ? el.value.trim() : '';
            return /^\d{4}-\d{2}$/.test(v) ? v : _todayIdStr().slice(0, 7);
        }
        function addManualTaxRecord() {
            _ensureBusinessState();
            const nominal = Math.max(0, _bizNum('tax-manual-nominal'));
            if (!(nominal > 0)) { showToast('Isi DPP/nominal manual terlebih dahulu', 'error'); return; }
            const ppnPct = _bizNum('tax-manual-ppn');
            const pphPct = _bizNum('tax-manual-pph');
            const month = _phpMonthFromDateInput(_bizVal('tax-manual-month')) || _todayIdStr().slice(0, 7);
            const ppn = Math.round(nominal * ppnPct / 100);
            const pph = Math.round(nominal * pphPct / 100);
            appState.taxHistory.unshift({
                id: 'hist-manual-' + Date.now(),
                month: month,
                time: 'Manual',
                mode: 'Manual +Pajak',
                input: nominal, dpp: nominal, ppn: ppn, pph: pph, result: nominal + ppn - pph
            });
            if (appState.taxHistory.length > 500) appState.taxHistory.pop();
            saveAppState();
            renderTaxHistory();
            renderTaxMonthlyDetail();
            showToast('Catatan pajak manual masuk rekap ' + month, 'success');
        }
        function renderTaxMonthlyDetail() {
            const monthEl = document.getElementById('taxm-month');
            if (!monthEl) return;
            if (monthEl.value && !_selectedTaxMonth()) monthEl.value = '';
            if (!monthEl.value) monthEl.value = _selectedTaxMonth();
            const month = _selectedTaxMonth();
            const entries = _taxMonthlyEntries().filter(e => e.month === month);
            const sum = entries.reduce((a, e) => ({ dpp: a.dpp + (e.dpp || 0), ppn: a.ppn + (e.ppn || 0), pph: a.pph + (e.pph || 0) }), { dpp: 0, ppn: 0, pph: 0 });
            const setNum = (id, v) => { const el = document.getElementById(id); if (el) el.innerText = v; };
            setNum('taxm-card-dpp', formatRupiah(sum.dpp));
            setNum('taxm-card-ppn', formatRupiah(sum.ppn));
            setNum('taxm-card-pph', formatRupiah(sum.pph));
            setNum('taxm-card-count', String(entries.length));
            const tbody = document.getElementById('taxm-tbody');
            if (tbody) {
                tbody.innerHTML = entries.map(e => `<tr class="hover:bg-slate-50">
                    <td class="py-2.5 px-3 text-slate-700">${escapeHtmlText(e.sumber || '')}</td>
                    <td class="py-2.5 px-3 text-right font-mono text-slate-800 whitespace-nowrap">${formatRupiah(e.dpp || 0)}</td>
                    <td class="py-2.5 px-3 text-right font-mono text-blue-600 whitespace-nowrap">${formatRupiah(e.ppn || 0)}</td>
                    <td class="py-2.5 px-3 text-right font-mono text-rose-600 whitespace-nowrap">${formatRupiah(e.pph || 0)}</td>
                    <td class="py-2.5 px-3 text-right font-mono font-bold text-slate-900 whitespace-nowrap">${formatRupiah(e.result || 0)}</td>
                </tr>`).join('');
            }
            const empty = document.getElementById('taxm-empty');
            if (empty) empty.classList.toggle('hidden', entries.length > 0);
            const all = _taxMonthlyEntries();
            const byMonth = {};
            all.forEach(e => {
                if (!byMonth[e.month]) byMonth[e.month] = { count: 0, dpp: 0, ppn: 0, pph: 0 };
                byMonth[e.month].count++;
                byMonth[e.month].dpp += Number(e.dpp) || 0;
                byMonth[e.month].ppn += Number(e.ppn) || 0;
                byMonth[e.month].pph += Number(e.pph) || 0;
            });
            const sumEl = document.getElementById('tax-month-summary');
            if (sumEl) {
                sumEl.innerHTML = Object.keys(byMonth).sort().reverse().map(m => {
                    const g = byMonth[m];
                    const active = m === month;
                    return `<button type="button" onclick="const _e=document.getElementById('taxm-month'); if(_e){_e.value='${escapeHtmlText(m)}'; renderTaxMonthlyDetail();}" class="w-full flex flex-wrap items-center justify-between gap-2 p-2.5 rounded-lg border ${active ? 'border-blue-400 bg-blue-50' : 'border-slate-200 bg-slate-50/70'} text-left"><span class="font-bold text-slate-800 font-mono">${escapeHtmlText(m)} <span class="font-normal text-slate-400">(${g.count} transaksi)</span></span><span class="font-mono">DPP <strong>${formatRupiah(g.dpp)}</strong> · PPN <strong class="text-blue-700">${formatRupiah(g.ppn)}</strong> · PPh <strong class="text-rose-600">${formatRupiah(g.pph)}</strong></span></button>`;
                }).join('') || '<p class="text-slate-400">Belum ada data pajak untuk semua bulan.</p>';
            }
        }
        async function exportTaxRecapExcel() {
            const month = _selectedTaxMonth();
            const entries = _taxMonthlyEntries().filter(e => e.month === month);
            if (!entries.length) { showToast('Tidak ada data pajak pada bulan ' + month, 'error'); return; }
            try {
                if (typeof XLSX === 'undefined') throw new Error('XLSX tidak termuat');
                const rows = entries.map((e, i) => [i + 1, e.sumber, e.dpp, e.ppn, e.pph, e.result]);
                const total = entries.reduce((a, e) => ({ dpp: a.dpp + (e.dpp || 0), ppn: a.ppn + (e.ppn || 0), pph: a.pph + (e.pph || 0), result: a.result + (e.result || 0) }), { dpp: 0, ppn: 0, pph: 0, result: 0 });
                const aoa = [[kopNamaDokumen()], ['REKAP PAJAK BULANAN — ' + month], [], ['No', 'Sumber', 'DPP (Rp)', 'PPN (Rp)', 'PPh (Rp)', 'Hasil Akhir (Rp)'], ...rows, [], ['', 'TOTAL', total.dpp, total.ppn, total.pph, total.result]];
                const ws = XLSX.utils.aoa_to_sheet(aoa);
                ws['!cols'] = [{ wch: 5 }, { wch: 70 }, { wch: 18 }, { wch: 18 }, { wch: 18 }, { wch: 20 }];
                const wb = XLSX.utils.book_new();
                XLSX.utils.book_append_sheet(wb, ws, 'Pajak ' + month);
                const out = XLSX.write(wb, { bookType: 'xlsx', type: 'array' });
                const fname = 'RekapPajak_' + month + '.xlsx';
                const ok = await _saveViaElectronOrDownload(new Blob([out], { type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' }), fname, [{ name: 'Excel', extensions: ['xlsx'] }]);
                if (ok) showToast('Excel rekap pajak ' + month + ' berhasil disimpan', 'success');
            } catch (e) {
                console.error('exportTaxRecapExcel', e);
                showToast('Gagal membuat Excel: ' + (e.message || e), 'error');
            }
        }

        // ---------- Dokumen bisnis: Penawaran & BAST ----------
        function _bizDocText(kind, id) { const el = document.getElementById('doc-' + kind + '-' + id); return el ? el.value.trim() : ''; }
        function _bizDocNum(kind, id) { const el = document.getElementById('doc-' + kind + '-' + id); return el ? (parseFloat(el.value) || 0) : 0; }
        function saveBusinessDocInputs(kind) {
            _ensureBusinessState();
            if (kind === 'penawaran') {
                appState.businessDocs.penawaran = {
                    nomor: _bizDocText('pen', 'nomor'),
                    tanggal: _bizDocText('pen', 'tanggal'),
                    berlakuHari: Math.max(1, _bizDocNum('pen', 'berlaku') || 30),
                    tempat: _bizDocText('pen', 'tempat') || 'Negara'
                };
            } else {
                appState.businessDocs.bast = {
                    nomor: _bizDocText('bast', 'nomor'),
                    tanggal: _bizDocText('bast', 'tanggal'),
                    penerimaNama: _bizDocText('bast', 'penerima'),
                    penerimaJabatan: _bizDocText('bast', 'jabatan'),
                    penerimaAlamat: _bizDocText('bast', 'alamat'),
                    catatan: _bizDocText('bast', 'catatan')
                };
            }
            saveAppState();
        }
        function loadBusinessDocInputs() {
            _ensureBusinessState();
            const setV = (id, v) => { const el = document.getElementById(id); if (el) el.value = v == null ? '' : v; };
            const p = appState.businessDocs.penawaran || {};
            const b = appState.businessDocs.bast || {};
            setV('doc-pen-nomor', p.nomor); setV('doc-pen-tanggal', p.tanggal); setV('doc-pen-berlaku', p.berlakuHari); setV('doc-pen-tempat', p.tempat);
            setV('doc-bast-nomor', b.nomor); setV('doc-bast-tanggal', b.tanggal); setV('doc-bast-penerima', b.penerimaNama); setV('doc-bast-jabatan', b.penerimaJabatan); setV('doc-bast-alamat', b.penerimaAlamat); setV('doc-bast-catatan', b.catatan);
        }
        function _bizRabRowsWithCalc() {
            return (appState.rabItems || []).map((item, idx) => {
                const calc = calculateRabUnitSellingPrice(item.modalAwal);
                return { no: idx + 1, nama: item.nama, qty: item.qty, satuan: item.satuan, hargaSatuan: calc.hargaSatuanRab, jumlah: (Number(item.qty) || 0) * calc.hargaSatuanRab };
            });
        }
        function renderBusinessDocs() {
            _ensureBusinessState();
            const rows = _bizRabRowsWithCalc();
            const grand = rows.reduce((s, r) => s + (Number(r.jumlah) || 0), 0);
            const setT = (id, v) => { const el = document.getElementById(id); if (el) el.innerText = v == null || v === '' ? '-' : v; };
            const pen = appState.businessDocs.penawaran || {};
            setT('doc-pen-out-nomor', pen.nomor); setT('doc-pen-out-rab', appState.rabMeta.nomor);
            setT('doc-pen-out-tempat', pen.tempat || 'Negara'); setT('doc-pen-out-tanggal', pen.tanggal);
            setT('doc-pen-out-klien', appState.rabMeta.klien); setT('doc-pen-out-lokasi', appState.rabMeta.lokasi);
            setT('doc-pen-out-proyek', appState.rabMeta.proyek); setT('doc-pen-out-berlaku', pen.berlakuHari || 30);
            const penTbody = document.getElementById('doc-pen-tbody');
            if (penTbody) {
                penTbody.innerHTML = rows.length ? rows.map(r => `<tr><td class="text-center">${r.no}</td><td>${escapeHtmlText(r.nama || '')}</td><td class="text-center">${r.qty}</td><td class="text-center">${escapeHtmlText(r.satuan || '')}</td><td class="text-right">${formatRupiah(r.hargaSatuan || 0)}</td><td class="text-right">${formatRupiah(r.jumlah || 0)}</td></tr>`).join('') : '<tr><td colspan="6" class="text-center" style="color:#94a3b8">RAB masih kosong. Tambahkan item di tab RAB.</td></tr>';
            }
            setT('doc-pen-grand', formatRupiah(grand));
            setT('doc-pen-terbilang', (terbilangIndonesia(Math.round(grand)).trim() || 'Nol') + ' Rupiah');
            const direktur = String(appState.rabMeta.direktur || 'Direktur Utama').trim() || 'Direktur Utama';
            setT('doc-pen-out-ttd', direktur);
            const bast = appState.businessDocs.bast || {};
            setT('doc-bast-out-nomor', bast.nomor); setT('doc-bast-out-tanggal', bast.tanggal);
            setT('doc-bast-out-pihak1', direktur);
            setT('doc-bast-out-penerima', bast.penerimaNama); setT('doc-bast-out-jabatan', bast.penerimaJabatan); setT('doc-bast-out-alamat', bast.penerimaAlamat);
            setT('doc-bast-out-penerima2', bast.penerimaNama); setT('doc-bast-out-jabatan2', bast.penerimaJabatan || 'Penerima');
            setT('doc-bast-out-proyek', appState.rabMeta.proyek); setT('doc-bast-out-klien', appState.rabMeta.klien); setT('doc-bast-out-lokasi', appState.rabMeta.lokasi); setT('doc-bast-out-rab', appState.rabMeta.nomor);
            setT('doc-bast-out-catatan', bast.catatan);
            setT('doc-bast-out-ttd', direktur);
            const bastTbody = document.getElementById('doc-bast-tbody');
            if (bastTbody) {
                bastTbody.innerHTML = rows.length ? rows.map(r => `<tr><td class="text-center">${r.no}</td><td>${escapeHtmlText(r.nama || '')}</td><td class="text-center">${r.qty}</td><td class="text-center">${escapeHtmlText(r.satuan || '')}</td><td class="text-center">Baik, berfungsi</td></tr>`).join('') : '<tr><td colspan="5" class="text-center" style="color:#94a3b8">RAB masih kosong. Tambahkan item di tab RAB.</td></tr>';
            }
            applyKop();
            applySignImages();
        }
        function previewBusinessDoc(kind) {
            saveBusinessDocInputs(kind);
            renderBusinessDocs();
            const sheetId = kind === 'bast' ? 'bast-sheet' : 'penawaran-sheet';
            const sheet = document.getElementById(sheetId);
            if (sheet) { sheet.classList.remove('hidden'); sheet.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
            showToast('Pratinjau ' + (kind === 'bast' ? 'BAST' : 'Penawaran') + ' ditampilkan di bawah', 'info');
        }
        async function printBusinessDoc(kind) {
            saveBusinessDocInputs(kind);
            saveCurrentRabDraft({ silent: true });
            renderBusinessDocs();
            const isBast = kind === 'bast';
            const modeClass = isBast ? 'print-bast-only' : 'print-penawaran-only';
            const sheetId = isBast ? 'bast-sheet' : 'penawaran-sheet';
            const otherId = isBast ? 'penawaran-sheet' : 'bast-sheet';
            const sheet = document.getElementById(sheetId);
            const other = document.getElementById(otherId);
            if (sheet) sheet.classList.remove('hidden');
            if (other) other.classList.add('hidden');
            document.body.classList.add(modeClass);
            const label = isBast ? 'BAST' : 'Penawaran';
            const nomor = (appState.businessDocs[kind] && appState.businessDocs[kind].nomor) || appState.rabMeta.nomor || label;
            document.title = label + '_' + _thtFileName(nomor);
            try {
                if (window.thtApi && window.thtApi.printToPdf) {
                    const res = await window.thtApi.printToPdf({ defaultName: label + '_' + String(nomor).replace(/\//g, '-') + '.pdf' });
                    if (res && res.saved) { showToast('PDF ' + label + ' berhasil disimpan', 'success'); return; }
                    if (res && !res.saved) return;
                }
            } catch (e) { /* fallback */ }
            window.print();
            setTimeout(() => { document.body.classList.remove(modeClass); }, 400);
        }
        async function exportBusinessDocExcel(kind) {
            saveBusinessDocInputs(kind);
            saveCurrentRabDraft({ silent: true });
            const isBast = kind === 'bast';
            const rows = _bizRabRowsWithCalc();
            try {
                if (typeof XLSX === 'undefined') throw new Error('XLSX tidak termuat');
                let aoa, fname;
                if (isBast) {
                    const b = appState.businessDocs.bast || {};
                    aoa = [[kopNamaDokumen()], ['BERITA ACARA SERAH TERIMA PEKERJAAN — ' + (b.nomor || '')], [], ['Tanggal', b.tanggal || ''], ['Pekerjaan', appState.rabMeta.proyek || ''], ['Klien', appState.rabMeta.klien || ''], ['Lokasi', appState.rabMeta.lokasi || ''], ['Penerima', b.penerimaNama || ''], ['Jabatan', b.penerimaJabatan || ''], [], ['No', 'Uraian Pekerjaan yang Diserahkan', 'Volume', 'Satuan', 'Kondisi'], ...rows.map(r => [r.no, r.nama, r.qty, r.satuan, 'Baik, berfungsi']), [], ['Catatan', b.catatan || '']];
                    fname = 'BAST_' + _thtFileName(b.nomor || appState.rabMeta.nomor || 'BAST') + '.xlsx';
                } else {
                    const p = appState.businessDocs.penawaran || {};
                    const grand = rows.reduce((s, r) => s + (Number(r.jumlah) || 0), 0);
                    aoa = [[kopNamaDokumen()], ['SURAT PENAWARAN — ' + (p.nomor || '')], [], ['Tanggal', (p.tempat || 'Negara') + ', ' + (p.tanggal || '')], ['Klien', appState.rabMeta.klien || ''], ['Pekerjaan', appState.rabMeta.proyek || ''], ['Nomor RAB', appState.rabMeta.nomor || ''], [], ['No', 'Uraian Barang / Pekerjaan', 'Volume', 'Satuan', 'Harga Satuan (Rp)', 'Jumlah (Rp)'], ...rows.map(r => [r.no, r.nama, r.qty, r.satuan, r.hargaSatuan, r.jumlah]), [], ['', '', '', '', 'TOTAL PENAWARAN', grand], ['', '', '', '', 'Terbilang', (terbilangIndonesia(Math.round(grand)).trim() || 'Nol') + ' Rupiah']];
                    fname = 'Penawaran_' + _thtFileName(p.nomor || appState.rabMeta.nomor || 'Penawaran') + '.xlsx';
                }
                const ws = XLSX.utils.aoa_to_sheet(aoa);
                ws['!cols'] = [{ wch: 5 }, { wch: 70 }, { wch: 12 }, { wch: 12 }, { wch: 22 }, { wch: 22 }];
                const wb = XLSX.utils.book_new();
                XLSX.utils.book_append_sheet(wb, ws, isBast ? 'BAST' : 'Penawaran');
                const out = XLSX.write(wb, { bookType: 'xlsx', type: 'array' });
                const ok = await _saveViaElectronOrDownload(new Blob([out], { type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' }), fname, [{ name: 'Excel', extensions: ['xlsx'] }]);
                if (ok) showToast('Excel ' + (isBast ? 'BAST' : 'Penawaran') + ' berhasil disimpan', 'success');
            } catch (e) {
                console.error('exportBusinessDocExcel', e);
                showToast('Gagal membuat Excel: ' + (e.message || e), 'error');
            }
        }
        function renderBusinessAll() {
            _ensureBusinessState();
            _bizFillProjectSelects();
            renderPayments();
            renderHok();
            renderStock();
            renderProgressPhotos();
            renderTaxMonthlyDetail();
        }

        // ---------- Mirror database + backup otomatis ----------
        function _bkSettings() {
            _ensureBusinessState();
            const s = appState.backupSettings || {};
            return {
                enabled: s.enabled !== false,
                intervalMin: [15, 30, 60, 180].includes(Number(s.intervalMin)) ? Number(s.intervalMin) : 60,
                keep: [10, 30, 50].includes(Number(s.keep)) ? Number(s.keep) : 30,
                lastAt: s.lastAt || '',
                lastReason: s.lastReason || ''
            };
        }
        function renderBackupSettings() {
            _ensureBusinessState();
            const s = _bkSettings();
            const en = document.getElementById('bk-enabled'); if (en) en.checked = s.enabled;
            const iv = document.getElementById('bk-interval'); if (iv) iv.value = String(s.intervalMin);
            const kp = document.getElementById('bk-keep'); if (kp) kp.value = String(s.keep);
            const st = document.getElementById('bk-status');
            if (st) {
                if (window.thtApi && window.thtApi.writeBackup) {
                    st.innerText = s.lastAt ? 'Mirror Electron aktif · terakhir ' + s.lastAt + ' (' + s.lastReason + ') · folder backup di data aplikasi.' : 'Mirror Electron aktif · backup pertama akan dibuat saat simpan/interval.';
                } else {
                    st.innerText = 'Mode browser/web: mirror file tidak tersedia — unduh Backup JSON secara berkala. Terakhir: ' + (s.lastAt || 'belum pernah') + '.';
                }
            }
        }
        function saveBackupSettingsFromInputs() {
            _ensureBusinessState();
            const en = document.getElementById('bk-enabled');
            const iv = document.getElementById('bk-interval');
            const kp = document.getElementById('bk-keep');
            appState.backupSettings.enabled = en ? en.checked : true;
            appState.backupSettings.intervalMin = iv ? (parseInt(iv.value, 10) || 60) : 60;
            appState.backupSettings.keep = kp ? (parseInt(kp.value, 10) || 30) : 30;
            saveAppState();
            startAutoBackupTimer();
            renderBackupSettings();
            showToast('Pengaturan backup otomatis disimpan', 'success');
        }
        async function forceMirrorBackup(reason) {
            _ensureBusinessState();
            const s = _bkSettings();
            appState.backupSettings.lastAt = new Date().toLocaleString('id-ID');
            appState.backupSettings.lastReason = reason || 'manual';
            saveAppState();
            let ok = false;
            if (window.thtApi && window.thtApi.writeBackup) {
                try {
                    const payload = { app: 'kalkulator-pajak-rab-tht', version: 1, exportedAt: new Date().toISOString(), reason: reason || 'manual', settings: _bkSettings(), state: JSON.parse(JSON.stringify(appState)) };
                    const res = await window.thtApi.writeBackup(payload);
                    ok = !!(res && res.ok);
                    if (!ok && res && res.error) console.error('mirror backup gagal', res.error);
                } catch (e) { console.error('mirror backup gagal', e); }
            }
            renderBackupSettings();
            if (ok) showToast('Mirror database berhasil diperbarui (' + (reason || 'manual') + ')', 'success');
            else if (reason === 'manual') showToast('Mirror file hanya tersedia di aplikasi desktop. Gunakan Unduh Backup JSON di browser/web.', 'error');
            return ok;
        }
        function startAutoBackupTimer() {
            if (_thtBackupTimer) { clearTimeout(_thtBackupTimer); _thtBackupTimer = null; }
            _ensureBusinessState();
            const s = _bkSettings();
            if (!s.enabled) return;
            if (!(window.thtApi && window.thtApi.writeBackup)) return;
            const tick = () => {
                forceMirrorBackup('auto-interval');
                _thtBackupTimer = setTimeout(tick, s.intervalMin * 60000);
            };
            _thtBackupTimer = setTimeout(tick, s.intervalMin * 60000);
        }
        function restoreMirrorIfLocalEmpty() {
            try {
                const hasLocal = !!localStorage.getItem(STORAGE_KEY);
                if (hasLocal) return;
                if (!(window.thtApi && window.thtApi.readBackup)) return;
                window.thtApi.readBackup().then(res => {
                    if (!res || !res.ok || !res.data) return;
                    const incoming = res.data.state ? res.data.state : res.data;
                    if (!incoming || typeof incoming !== 'object') return;
                    appState = Object.assign(JSON.parse(JSON.stringify(defaultState)), incoming);
                    appState.rabDbMigratedEmpty = true;
                    saveAppState();
                    loadRabMetaToInputs(); renderRabTable(); loadInvoiceToInputs(); renderInvoiceAndFaktur();
                    renderChecklist(); renderProjects(); refreshPriceDatalist();
                    _ensureBusinessState(); renderRabDrafts(); renderBusinessAll(); loadBusinessDocInputs(); renderBusinessDocs(); renderBackupSettings();
                    _ensureNumberRegistry(); applyKop(); applySignImages();
                    showInvoiceDoc(appState.uiDokumen === 'faktur' ? 'faktur' : 'invoice');
                    syncRabToNegotiation(false); calculateTerminSchedule(); renderTaxHistory();
                    showToast('Data dipulihkan dari mirror database aplikasi', 'success');
                }).catch(() => { /* abaikan */ });
            } catch (e) { /* abaikan */ }
        }
'''
rep("        // =====================================================================\n        // INITIALIZATION",
    JS_BIZ + "\n        // =====================================================================\n        // INITIALIZATION", 'insert-js-biz')

write(P, txt)
print('patched stage2 OK bytes:', len(txt.encode('utf-8')))
