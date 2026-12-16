const { contextBridge, ipcRenderer } = require('electron');

contextBridge.exposeInMainWorld('thtApi', {
  isElectron: true,
  saveFile: (payload) => ipcRenderer.invoke('tht:save-file', payload),
  printToPdf: (opts) => ipcRenderer.invoke('tht:print-to-pdf', opts),
  writeBackup: (payload) => ipcRenderer.invoke('tht:write-backup', payload),
  readBackup: () => ipcRenderer.invoke('tht:read-backup'),
});
