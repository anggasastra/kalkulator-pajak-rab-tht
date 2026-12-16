# Patcher v1.3.0: tambah readBackup + tht-latest.json + pruning snapshot di main.cjs/preload.cjs
import io

def load(p):
    with io.open(p, encoding='utf-8', newline='') as f:
        return f.read()

def save(p, t):
    with io.open(p, 'w', encoding='utf-8', newline='') as f:
        f.write(t)

# ---- reload helpers from patch-biz2 style (LF space, assert count==1) ----
def patch(path, pairs):
    txt = load(path).replace('\r\n', '\n')
    for old, new, label in pairs:
        c = txt.count(old)
        assert c == 1, (path, label, c)
        txt = txt.replace(old, new, 1)
    save(path, txt)

OLD_TAIL = """// ---- IPC: persistent app data backup mirror (localStorage fallback safety) ----
ipcMain.handle('tht:write-backup', async (_event, payload) => {
  try {
    const dir = path.join(app.getPath('userData'), 'backup');
    fs.mkdirSync(dir, { recursive: true });
    const stamp = new Date().toISOString().replace(/[:.]/g, '-');
    const file = path.join(dir, `tht-backup-${stamp}.json`);
    fs.writeFileSync(file, JSON.stringify(payload || {}, null, 2), 'utf8');
    return { ok: true, file };
  } catch (e) {
    return { ok: false, error: String(e) };
  }
});"""

NEW_TAIL = """// ---- IPC: persistent app data backup mirror (localStorage fallback safety) ----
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
    const raw = fs.readFileSync(latest, 'utf8').replace(/^\\uFEFF/, '');
    return { ok: true, data: JSON.parse(raw) };
  } catch (e) {
    return { ok: false, error: String(e) };
  }
});"""

patch('main.cjs', [(OLD_TAIL, NEW_TAIL, 'main-backup-ipc')])

patch('preload.cjs', [
    ("  writeBackup: (payload) => ipcRenderer.invoke('tht:write-backup', payload),\n});",
     "  writeBackup: (payload) => ipcRenderer.invoke('tht:write-backup', payload),\n  readBackup: () => ipcRenderer.invoke('tht:read-backup'),\n});",
     'preload-read-backup'),
])

print('patched IPC v1.3.0 OK')
