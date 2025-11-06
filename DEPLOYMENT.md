# Bot Deployment Rehberi (VDS Gerektirmez!)

Bu botu ücretsiz cloud servislerde çalıştırabilirsiniz. VDS gerektirmez! 🎉

## 🚀 Seçenek 1: Railway.app (Önerilen - En Kolay)

Railway.app ücretsiz tier sunar ve çok kolay kurulum yapılır.

### Adımlar:

1. **Railway hesabı oluşturun:**
   - https://railway.app adresine gidin
   - GitHub hesabınızla giriş yapın

2. **Yeni proje oluşturun:**
   - "New Project" butonuna tıklayın
   - "Deploy from GitHub repo" seçin
   - Bu repository'yi seçin

3. **Environment Variables ekleyin:**
   - Proje ayarlarına gidin
   - "Variables" sekmesine tıklayın
   - Şu değişkenleri ekleyin:
     - `BOT_TOKEN`: Telegram bot token'ınız
     - `CHAT_ID`: Telegram chat ID'niz

4. **Deploy edin:**
   - Railway otomatik olarak deploy edecek
   - "Deployments" sekmesinden logları görebilirsiniz

### Ücretsiz Limitler:
- Ayda $5 kredi (bot için yeterli)
- 7/24 çalışır
- Otomatik restart

---

## 🌐 Seçenek 2: Render.com

Render.com da ücretsiz tier sunar.

### Adımlar:

1. **Render hesabı oluşturun:**
   - https://render.com adresine gidin
   - GitHub hesabınızla giriş yapın

2. **Yeni Web Service oluşturun:**
   - "New +" butonuna tıklayın
   - "Background Worker" seçin
   - GitHub repository'nizi bağlayın

3. **Ayarları yapın:**
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python bot.py`
   - **Environment Variables:**
     - `BOT_TOKEN`: Telegram bot token'ınız
     - `CHAT_ID`: Telegram chat ID'niz

4. **Deploy edin:**
   - "Create Background Worker" butonuna tıklayın

### Ücretsiz Limitler:
- 750 saat/ay (31 gün için yeterli)
- 7/24 çalışır
- Otomatik restart

---

## 💻 Seçenek 3: PythonAnywhere

PythonAnywhere ücretsiz tier sunar ama sınırlıdır.

### Adımlar:

1. **PythonAnywhere hesabı oluşturun:**
   - https://www.pythonanywhere.com adresine gidin
   - Ücretsiz hesap oluşturun

2. **Dosyaları yükleyin:**
   - Files sekmesinden dosyalarınızı yükleyin
   - `bot.py`, `requirements.txt` ve `.env` dosyalarını yükleyin

3. **Paketleri yükleyin:**
   - Bash konsolunda: `pip3.10 install --user -r requirements.txt`

4. **Task oluşturun:**
   - Tasks sekmesine gidin
   - "Create a new task" tıklayın
   - Komut: `python3.10 bot.py`
   - Zaman: Her saat başı (veya istediğiniz zaman)

### Ücretsiz Limitler:
- Günlük 100 saniye CPU zamanı
- Sınırlı çalışma süresi

---

## 🖥️ Seçenek 4: Kendi Bilgisayarınızda (7/24 Açık Olması Gerekir)

Eğer bilgisayarınız 7/24 açık kalacaksa, kendi bilgisayarınızda çalıştırabilirsiniz.

### Windows için:

1. **Paketleri yükleyin:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Botu çalıştırın:**
   ```bash
   python bot.py
   ```

3. **Otomatik başlatma için:**
   - Görev Zamanlayıcı (Task Scheduler) kullanın
   - Windows başlangıcında otomatik çalışacak şekilde ayarlayın

### Linux/Mac için:

1. **Paketleri yükleyin:**
   ```bash
   pip install -r requirements.txt
   ```

2. **systemd service oluşturun** (Linux):
   ```bash
   sudo nano /etc/systemd/system/telegram-bot.service
   ```
   
   İçeriği:
   ```
   [Unit]
   Description=Telegram Study Bot
   After=network.target
   
   [Service]
   Type=simple
   User=your-username
   WorkingDirectory=/path/to/bot
   ExecStart=/usr/bin/python3 /path/to/bot/bot.py
   Restart=always
   
   [Install]
   WantedBy=multi-user.target
   ```
   
   Servisi başlatın:
   ```bash
   sudo systemctl enable telegram-bot
   sudo systemctl start telegram-bot
   ```

---

## ⚙️ Zaman Dilimi (Timezone) Ayarları

Bot Türkiye saatini (UTC+3) kullanır. Eğer farklı bir saat dilimindeyseniz, `bot.py` dosyasındaki `TURKEY_TZ` değişkenini değiştirebilirsiniz.

---

## 🔧 Sorun Giderme

### Bot çalışmıyor:
- Environment variables'ların doğru ayarlandığından emin olun
- Logları kontrol edin
- Bot token'ının geçerli olduğundan emin olun

### Bildirimler gelmiyor:
- Chat ID'nin doğru olduğundan emin olun
- Bot'a `/start` komutu gönderin
- Zaman diliminin doğru olduğundan emin olun

### Bot duruyor:
- Cloud servislerde otomatik restart olmalı
- Logları kontrol edin
- Ücretsiz limitlerinizi kontrol edin

---

## 📝 Notlar

- **Railway.app** en kolay ve en güvenilir seçenektir
- **Render.com** da iyi bir alternatiftir
- Ücretsiz tier'lar genellikle bot için yeterlidir
- VDS gerektirmez! 🎉

Başarılar! 🚀

