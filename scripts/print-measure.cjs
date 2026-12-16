// Ukur tipografi + overflow dalam mode cetak, lalu hasilkan PDF nyata (tanpa rebuild asar).
// Pakai: node_modules/electron/dist/electron.exe scripts/print-measure.cjs <probeJs> [outPdf]
const { app, BrowserWindow } = require('electron');
const path = require('path');
const fs = require('fs');

const probeFile = process.argv[2];
const outPdf = process.argv[3];

// lebar konten cetak A4 dengan margin 14mm kiri/kanan
const PRINT_W = Math.round((210 - 28) * 96 / 25.4); // ~688 px

app.disableHardwareAcceleration();

app.whenReady().then(async () => {
  const win = new BrowserWindow({
    show: true,
    frame: false,
    width: PRINT_W,
    height: 1000,
    useContentSize: true,
    webPreferences: { backgroundThrottling: false },
  });
  await win.loadFile(path.join(__dirname, '..', 'www', 'index.html'));
  win.webContents.debugger.attach('1.3');
  const send = (m, p) => win.webContents.debugger.sendCommand(m, p || {});

  await send('Emulation.setEmulatedMedia', { media: 'print' });
  await send('Emulation.setDeviceMetricsOverride', { width: PRINT_W, height: 1000, deviceScaleFactor: 1, mobile: false });
  await new Promise((r) => setTimeout(r, 500));

  const res = await win.webContents.executeJavaScript(fs.readFileSync(probeFile, 'utf8'), true);
  console.log('RESULT ' + JSON.stringify(res));

  await send('Emulation.clearDeviceMetricsOverride');
  await send('Emulation.setEmulatedMedia', { media: '' });
  await new Promise((r) => setTimeout(r, 300));

  if (outPdf) {
    const pdf = await win.webContents.printToPDF({
      printBackground: true,
      pageSize: 'A4',
      margins: { marginType: 'custom', top: 0.472, bottom: 0.472, left: 0.551, right: 0.551 },
    });
    fs.writeFileSync(outPdf, pdf);
    const pages = (pdf.toString('latin1').match(/\/Type\s*\/Page[^s]/g) || []).length;
    console.log('PDF ' + outPdf + ' bytes=' + pdf.length + ' pages=' + pages);
  }
  app.quit();
}).catch((e) => { console.error('FAIL', e && e.stack); app.quit(); });
