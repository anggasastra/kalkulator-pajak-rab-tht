const a = require('@electron/asar');
const src = require('fs').readFileSync('www/index.html', 'utf8');
const ex = a.extractFile('release/win-unpacked/resources/app.asar', 'www/index.html').toString('utf8');
console.log('source bytes:', Buffer.byteLength(src), 'asar bytes:', Buffer.byteLength(ex), 'identical:', src === ex);
const probes = ['openKopModal', 'showInvoiceDoc', 'applyNextNumber', 'handleSignFile', 'renderPriceDbModalList', 'v1.2.0', 'Export Excel (.xlsx)'];
let bad = 0;
for (const p of probes) {
  const srcN = src.split(p).length - 1, asarN = ex.split(p).length - 1;
  if (srcN !== asarN) bad++;
  console.log((srcN === asarN ? 'SAME ' : 'DIFF ') + p + ' src=' + srcN + ' asar=' + asarN);
}
const xlsxIcon = a.listPackage('release/win-unpacked/resources/app.asar').filter(f => f.includes('icon-512'));
console.log('icon-512 in asar:', xlsxIcon.length ? 'YES' : 'NO');
process.exit(bad ? 1 : 0);
