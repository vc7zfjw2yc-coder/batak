const { app, BrowserWindow, Menu } = require('electron');
const path = require('path');
// Oyunlar (PC): Okey + Pişti + Batak — Oyunlar Yöneticisi: Ali Kıyak
const TIP = process.env.OYUNLAR_TIP || 'yonetici';
function create() {
  const w = new BrowserWindow({
    width: 1280, height: 760, minWidth: 800, minHeight: 480,
    backgroundColor: '#141a2e', title: TIP === 'oyuncu' ? 'Oyunlar Oyuncu' : 'Oyunlar',
    icon: path.join(__dirname, TIP, 'icon-512.png'),
    autoHideMenuBar: true,
    webPreferences: { contextIsolation: true }
  });
  Menu.setApplicationMenu(null);
  w.webContents.on('before-input-event', (e, input) => {
    if (input.type !== 'keyDown') return;
    if (input.key === 'F11') { w.setFullScreen(!w.isFullScreen()); e.preventDefault(); }
  });
  w.on('page-title-updated', e => e.preventDefault());
  w.loadFile(path.join(__dirname, TIP, 'index.html'));
}
app.whenReady().then(create);
app.on('window-all-closed', () => app.quit());
