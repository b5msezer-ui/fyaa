# 🚀 Hızlı Başlangıç - VDS Gerektirmez!

## Railway.app ile 5 Dakikada Deploy (Önerilen)

### 1. GitHub'a Yükleyin
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin YOUR_GITHUB_REPO_URL
git push -u origin main
```

### 2. Railway.app'e Bağlayın
1. https://railway.app adresine gidin
2. GitHub ile giriş yapın
3. "New Project" → "Deploy from GitHub repo"
4. Repository'nizi seçin

### 3. Environment Variables Ekleyin
Railway dashboard'da:
- "Variables" sekmesine gidin
- Şunları ekleyin:
  - `BOT_TOKEN`: Bot token'ınız
  - `CHAT_ID`: Chat ID'niz

### 4. Deploy!
Railway otomatik olarak deploy edecek. Logları kontrol edin.

---

## Render.com ile Deploy (Alternatif)

### 1. GitHub'a Yükleyin (Yukarıdaki gibi)

### 2. Render.com'da Worker Oluşturun
1. https://render.com adresine gidin
2. "New +" → "Background Worker"
3. GitHub repository'nizi bağlayın

### 3. Ayarları Yapın
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `python bot.py`
- **Environment Variables:**
  - `BOT_TOKEN`: Bot token'ınız
  - `CHAT_ID`: Chat ID'niz

### 4. Deploy!
"Create Background Worker" butonuna tıklayın.

---

## Bot Token ve Chat ID Nasıl Alınır?

### Bot Token:
1. Telegram'da [@BotFather](https://t.me/BotFather) ile konuşun
2. `/newbot` yazın
3. Bot ismi ve kullanıcı adı verin
4. Verilen token'ı kopyalayın

### Chat ID:
1. Telegram'da [@userinfobot](https://t.me/userinfobot) ile konuşun
2. Size verilen ID'yi kopyalayın

---

## ✅ Hazır!

Bot artık 7/24 çalışacak ve bildirimler gönderecek! 🎉

Sorun yaşarsanız `DEPLOYMENT.md` dosyasına bakın.

