# -*- coding: utf-8 -*-
"""v1.6.0 — skala tipografi cetak: isi 11–12pt, judul 16pt (sebelumnya 9–13.5pt campur)."""
P = 'www/index.html'
raw = open(P, encoding='utf-8', newline='').read()
txt = raw.replace('\r\n', '\n')
assert '\r' not in txt, 'file bukan LF murni'

OLD = """            /* v1.4.0: PDF proporsional - font dokumen ~10-11pt (sebelumnya Tailwind text-* membesar di kertas) */
            #rab-document-sheet, #invoice-document-sheet, #faktur-pajak-sheet, .doc-sheet { font-size: 10.5pt !important; line-height: 1.4 !important; }
            #rab-document-sheet .rab-table th, #rab-document-sheet .rab-table td,
            #invoice-document-sheet .rab-table th, #invoice-document-sheet .rab-table td,
            #faktur-pajak-sheet .rab-table th, #faktur-pajak-sheet .rab-table td { font-size: 10pt !important; padding: 4px 6px !important; }
            .doc-sheet th, .doc-sheet td { font-size: 10pt !important; padding: 4px 6px !important; }
            .doc-sheet p, .doc-sheet li { font-size: 10.5pt !important; }
            .kop-official-name { font-size: 15pt !important; }
            .kop-official-tag, .kop-official-addr { font-size: 9pt !important; }
"""

NEW = """            /* v1.6.0: skala cetak proporsional — judul 16pt, isi 12pt, tabel 11pt, catatan 9.5pt */
            #rab-document-sheet, #invoice-document-sheet, #faktur-pajak-sheet, .doc-sheet { font-size: 12pt !important; line-height: 1.45 !important; }
            #rab-document-sheet h3, #invoice-document-sheet h3, #faktur-pajak-sheet h3, .doc-sheet h3 { font-size: 16pt !important; line-height: 1.25 !important; }
            #rab-document-sheet h4, #invoice-document-sheet h4, #faktur-pajak-sheet h4, .doc-sheet h4 { font-size: 12pt !important; }
            #rab-document-sheet p, #invoice-document-sheet p, #faktur-pajak-sheet p, .doc-sheet p, .doc-sheet li { font-size: 12pt !important; line-height: 1.5 !important; }
            #rab-document-sheet .rab-table th, #invoice-document-sheet .rab-table th, #faktur-pajak-sheet .rab-table th { font-size: 10.5pt !important; padding: 4px 6px !important; }
            #rab-document-sheet .rab-table td, #invoice-document-sheet .rab-table td, #faktur-pajak-sheet .rab-table td { font-size: 11pt !important; padding: 4px 6px !important; }
            .doc-sheet th { font-size: 10.5pt !important; padding: 4px 6px !important; }
            .doc-sheet td { font-size: 11pt !important; padding: 4px 6px !important; }
            #rab-document-sheet .rab-table .th-sub, #invoice-document-sheet .rab-table .th-sub, #faktur-pajak-sheet .rab-table .th-sub { font-size: 9pt !important; }
            /* meta proyek: label 10pt, nilai 11pt, eyebrow 10pt */
            #rab-document-sheet .tht-meta-label, #invoice-document-sheet .tht-meta-label { font-size: 10pt !important; }
            #rab-document-sheet .tht-meta-full-row input, #rab-document-sheet .tht-meta-full-row .tht-meta-colon,
            #rab-document-sheet .tht-meta-full-row > div > span, #invoice-document-sheet .tht-meta-full-row input,
            .doc-sheet .tht-meta-full-row input { font-size: 11pt !important; }
            #rab-document-sheet .tht-meta-panel .text-\\[10px\\], #invoice-document-sheet .tht-meta-panel .text-\\[10px\\] { font-size: 10pt !important; letter-spacing: .08em !important; }
            .kop-official-name { font-size: 16pt !important; }
            .kop-official-tag, .kop-official-addr { font-size: 9.5pt !important; }
            /* v1.6.0 lanjutan: baris kecil terbilang/catatan/list, anti-split baris tabel */
            #rab-document-sheet .text-xs, #invoice-document-sheet .text-xs, .doc-sheet .text-xs { font-size: 10.5pt !important; }
            #rab-document-sheet .wrap-cell, #invoice-document-sheet .wrap-cell { font-size: 11pt !important; }
            #rab-document-sheet .rab-print-text, #invoice-document-sheet .rab-print-text { font-size: 11pt !important; line-height: 1.35 !important; }
            #rab-document-sheet li, #invoice-document-sheet li { font-size: 11pt !important; line-height: 1.45 !important; }
            #rab-document-sheet tbody tr, #invoice-document-sheet tbody tr, #faktur-pajak-sheet tbody tr, .doc-sheet tbody tr { break-inside: avoid !important; page-break-inside: avoid !important; }
            #rab-document-sheet tbody td, #invoice-document-sheet tbody td { line-height: 1.3 !important; }
            #rab-document-sheet .wrap-cell, .doc-sheet .wrap-cell, #rab-document-sheet .ttd-block, .doc-sheet .ttd-block { break-inside: avoid !important; }
            #rab-document-sheet thead, #invoice-document-sheet thead, #faktur-pajak-sheet thead, .doc-sheet thead { display: table-header-group !important; }
"""

assert txt.count(OLD) == 1, 'anchor typografi lama count=%d' % txt.count(OLD)
txt = txt.replace(OLD, NEW, 1)

open(P, 'w', encoding='utf-8', newline='').write(txt)
print('patched print scale v1.6.0 OK bytes:', len(txt), '| crlf:', txt.count('\r'))
