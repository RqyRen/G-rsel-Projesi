const { app, BrowserWindow } = require('electron')
const path = require('path');

const createWindow = () => {
  const win = new BrowserWindow({
    width: 1300,
    height: 900,
    icon: path.join(__dirname, 'images/logo.jpg'),
    // Çerçevesiz modern görünüm için (istersen frame: true yapabilirsin)
    // frame: false, 
    webPreferences: {
      nodeIntegration: true,
      contextIsolation: false, // Hızlı prototip için güvenliği esnettik
      webSecurity: false
    }
  })
  win.setMenu(null); // <- İŞTE BURAYA (15. Satır) file edit view gibi menüleri kaldırmak için

  win.loadFile('html/giris.html') // <- Burası 17. satır  üsttekinin çalışması için giris html  i yüklüyoruz uygulama açıldığında bembeyaz ekran olmasın diye

  // Geliştirici araçlarını (Console) açmak istersen bu satırı aç:
  // win.webContents.openDevTools()
}

app.whenReady().then(() => {
  createWindow()

  app.on('activate', () => {
    if (BrowserWindow.getAllWindows().length === 0) createWindow()
  })
})

app.on('window-all-closed', () => {
  if (process.platform !== 'darwin') app.quit()
})