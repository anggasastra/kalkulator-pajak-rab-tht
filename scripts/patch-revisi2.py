# -*- coding: utf-8 -*-
"""Perbaiki exportRabToCsv berbasis nomor baris terverifikasi (LF-only)."""
P = 'www/index.html'
t = open(P, 'rb').read().decode('utf-8').replace('\r\n', '\n')
L = t.split('\n')

start = next(i for i, l in enumerate(L) if 'function exportRabToCsv()' in l)
# baris penutup fungsi tepat setelah a.click(); a.remove(); revoke; toast; }
end = None
for i in range(start, start + 40):
    if L[i].strip() == '}' and 'showToast' in L[i - 1]:
        end = i
        break
assert end is not None, 'end of exportRabToCsv not found'
block = L[start:end + 1]
assert any('Harga Satuan Awal (Modal)' in l for l in block), block[:3]

DQ = chr(34)
BT = chr(96)
NEW = [
    '        function exportRabToCsv() {',
    "            const headers = ['No', 'Uraian Barang / Pekerjaan', 'Volume', 'Satuan', 'Harga Satuan RAB (Sudah Termasuk PPN & PPh)', 'Jumlah Harga RAB'];",
    '            const rows = _rabExportRows().map(r => [',
    '                r[0],',
    '                ' + BT + '${String(r[1]).replace(/' + DQ + '/g, ' + "'" + DQ*2 + "'" + ')}' + BT + ',',
    '                r[2],',
    '                ' + BT + '${String(r[3]).replace(/' + DQ + '/g, ' + "'" + DQ*2 + "'" + ')}' + BT + ',',
    '                r[4],',
    '                r[5]',
    "            ]);",
    r"            const csv = '﻿' + [headers.join(','), ...rows.map(r => r.join(','))].join('\n');",
    "            const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });",
    '            const url = URL.createObjectURL(blob);',
    "            const a = document.createElement('a');",
    '            a.href = url;',
    '            a.download = ' + BT + 'RAB_${appState.rabMeta.nomor.replace(/\\//g, ' + "'" + '-' + "'" + ')}.csv' + BT + ';',
    '            document.body.appendChild(a);',
    '            a.click();',
    '            a.remove();',
    '            URL.revokeObjectURL(url);',
    "            showToast('File CSV RAB berhasil diunduh', 'success');",
    '        }',
]
L[start:end + 1] = NEW
t = '\n'.join(L)
open(P, 'wb').write(t.encode('utf-8'))
print('patched OK bytes:', len(t.encode('utf-8')), 'startline:', start + 1)
