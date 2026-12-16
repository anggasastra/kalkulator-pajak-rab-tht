// npx electron scripts/pdf-shot.cjs -- <indexHtml> <out.pdf> <docMode>
const { app, BrowserWindow } = require('electron');
const path = require('path');
const fs = require('fs');

const args = process.argv.slice(process.argv.indexOf('--') + 1);
const htmlPath = args[0];
const outPdf = args[1];
const mode = args[2] || 'rab';

app.disableHardwareAcceleration();
app.whenReady().then(async () => {
  const win = new BrowserWindow({
    width: 1240, height: 1754, show: true, frame: false,
    webPreferences: { contextIsolation: true, nodeIntegration: false },
  });
  await win.loadFile(htmlPath);
  const info = await win.webContents.executeJavaScript(`(async () => {
    switchTab('${mode}');
    document.body.classList.remove('print-invoice-only','print-faktur-only','print-penawaran-only','print-bast-only','print-foto-only');
    await new Promise(r => setTimeout(r, 400));
    return { tab: '${mode}', matchPrint: window.matchMedia('print').matches, sheetText: (document.getElementById('rab-document-sheet')||{}).innerText ? document.getElementById('rab-document-sheet').innerText.slice(0,120) : null, activeView: [...document.querySelectorAll('.tab-view')].filter(v=>!v.classList.contains('hidden')).map(v=>v.id), mainH: document.querySelector('main').offsetHeight };
  })()`);
  console.log('info:', JSON.stringify(info));
  await new Promise((r) => setTimeout(r, 1200));
  const shot = await win.capturePage();
  fs.writeFileSync(outPdf.replace(/\.pdf$/, '-screen.png'), shot.toPNG());
  const pdf = await win.webContents.printToPDF({
    printBackground: true,
    pageSize: 'A4',
    margins: { marginType: 'custom', top: 0.47, bottom: 0.47, left: 0.55, right: 0.55 },
  });
  fs.writeFileSync(outPdf, pdf);
  console.log('pdf bytes:', pdf.length);
  app.quit();
}).catch((e) => { console.error('FAIL', e); app.exit(1); });
