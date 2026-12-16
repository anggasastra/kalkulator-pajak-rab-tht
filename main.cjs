// Kalkulator Pajak & RAB — aplikasi kalkulator universal (Electron main process)
const { app, BrowserWindow, ipcMain, dialog } = require('electron');
const path = require('path');
const fs = require('fs');

const APP_NAME = 'Kalkulator Pajak & RAB THT';

// mkdir userData root + archive subfolder up-front so first launch via other
// flows never races folder creation.
try {
  const archiveDir = path.join(app.getPath('documents'), 'Arsip Kalkulator Pajak RAB');
  fs.mkdirSync(archiveDir, { recursive: true });
} catch (e) { /* Documents may be redirected; fall back to userData at runtime */ }

function resolveIcon() {
  const candidates = [
    path.join(__dirname, 'build', 'icon.png'),
    path.join(process.resourcesPath || '', 'build', 'icon.png'),
  ];
  for (const c of candidates) { try { if (fs.existsSync(c)) return c; } catch (e) {} }
  return undefined;
}

function createWindow() {
  const win = new BrowserWindow({
    width: 1400,
    height: 950,
    minWidth: 360,
    minHeight: 600,
    title: APP_NAME,
    icon: resolveIcon(),
    autoHideMenuBar: true,
    webPreferences: {
      preload: path.join(__dirname, 'preload.cjs'),
      contextIsolation: true,
      nodeIntegration: false,
      sandbox: true,
    },
  });

  // Keep navigation inside the app for file:// loads.
  win.webContents.on('will-navigate', (e, url) => {
    if (!url.startsWith('file://')) e.preventDefault();
  });
  win.webContents.setWindowOpenHandler(() => ({ action: 'deny' }));

  win.loadFile(path.join(__dirname, 'www', 'index.html'));
  return win;
}

if (!app.requestSingleInstanceLock()) {
  app.quit();
} else {
  app.on('second-instance', () => {
    const w = BrowserWindow.getAllWindows()[0];
    if (w) { if (w.isMinimized()) w.restore(); w.focus(); }
  });
  app.whenReady().then(createWindow);
  app.on('activate', () => {
    if (BrowserWindow.getAllWindows().length === 0) createWindow();
  });
}
app.on('window-all-closed', () => { if (process.platform !== 'darwin') app.quit(); });

// ---- IPC: 1-click PDF + CSV save (renderer feature-detects window.thtApi) ----
ipcMain.handle('tht:save-file', async (_event, payload) => {
  const { defaultName, filters, buffer, text } = payload || {};
  const { canceled, filePath } = await dialog.showSaveDialog({
    title: 'Simpan Berkas',
    defaultPath: defaultName || 'berkas',
    filters: filters || [{ name: 'Semua Berkas', extensions: ['*'] }],
  });
  if (canceled || !filePath) return { saved: false };
  const data = buffer ? Buffer.from(buffer) : Buffer.from(text || '', 'utf8');
  fs.writeFileSync(filePath, data);
  return { saved: true, filePath };
});

ipcMain.handle('tht:print-to-pdf', async (_event, opts) => {
  const win = BrowserWindow.getFocusedWindow() || BrowserWindow.getAllWindows()[0];
  if (!win) return { saved: false, error: 'no-window' };
  const { defaultName } = opts || {};
  const { canceled, filePath } = await dialog.showSaveDialog({
    title: 'Simpan PDF',
    defaultPath: defaultName || 'dokumen.pdf',
    filters: [{ name: 'PDF', extensions: ['pdf'] }],
  });
  if (canceled || !filePath) return { saved: false };
  const pdf = await win.webContents.printToPDF({
    printBackground: true,
    pageSize: 'A4',
    // v1.4.0: margin cetak 12mm atas/bawah, 14mm kiri/kanan (setara @page di CSS)
    margins: { top: 0.47, bottom: 0.47, left: 0.55, right: 0.55 },
  });
  fs.writeFileSync(filePath, pdf);
  return { saved: true, filePath };
});

// ---- IPC: persistent app data backup mirror (localStorage fallback safety) ----
// v1.3.0: mirror selalu menimpa tht-latest.json + snapshot berkala ter-prune.
function backupDir() {
  const dir = path.join(app.getPath('userData'), 'backup');
  fs.mkdirSync(dir, { recursive: true });
  return dir;
}
function pruneBackupSnapshots(dir, keep) {
  try {
    const files = fs.readdirSync(dir)
      .filter((n) => /^tht-backup-/.test(n) && n.endsWith('.json'))
      .map((n) => ({ n, t: fs.statSync(path.join(dir, n)).mtimeMs }))
      .sort((a, b) => b.t - a.t);
    const max = Math.max(1, Math.min(100, keep || 30));
    for (const f of files.slice(max)) {
      try { fs.unlinkSync(path.join(dir, f.n)); } catch (e) { /* abaikan */ }
    }
    return files.length;
  } catch (e) {
    return 0;
  }
}
ipcMain.handle('tht:write-backup', async (_event, payload) => {
  try {
    const dir = backupDir();
    const keep = (payload && payload.settings && Number(payload.settings.keep)) || 30;
    const latest = path.join(dir, 'tht-latest.json');
    fs.writeFileSync(latest, JSON.stringify(payload || {}, null, 2), 'utf8');
    const stamp = new Date().toISOString().replace(/[:.]/g, '-');
    const file = path.join(dir, `tht-backup-${stamp}.json`);
    fs.writeFileSync(file, JSON.stringify(payload || {}, null, 2), 'utf8');
    pruneBackupSnapshots(dir, keep);
    return { ok: true, file, latest };
  } catch (e) {
    return { ok: false, error: String(e) };
  }
});
ipcMain.handle('tht:read-backup', async () => {
  try {
    const latest = path.join(backupDir(), 'tht-latest.json');
    if (!fs.existsSync(latest)) return { ok: false, error: 'no-mirror' };
    const raw = fs.readFileSync(latest, 'utf8').replace(/^\uFEFF/, '');
    return { ok: true, data: JSON.parse(raw) };
  } catch (e) {
    return { ok: false, error: String(e) };
  }
});
