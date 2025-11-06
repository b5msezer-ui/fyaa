# Üniversite Sınavı Çalışma Planı Telegram Botu

Bu bot, günlük çalışma planınızı takip etmenize yardımcı olur ve her blok başlangıcında ve bitişinde size bildirim gönderir.

## 🚀 VDS Gerektirmez!

Bu botu **ücretsiz cloud servislerde** çalıştırabilirsiniz:
- **Railway.app** (Önerilen - En kolay)
- **Render.com** (Alternatif)
- **PythonAnywhere** (Sınırlı)

Detaylı deployment rehberi için `DEPLOYMENT.md` dosyasına bakın.

## Kurulum

1. Gerekli paketleri yükleyin:
```bash
pip install -r requirements.txt
```

2. `.env` dosyası oluşturun ve bot token'ınızı ekleyin:
```
BOT_TOKEN=your_telegram_bot_token_here
CHAT_ID=your_chat_id_here
```

## Bot Token Alma

1. Telegram'da [@BotFather](https://t.me/BotFather) ile konuşun
2. `/newbot` komutunu gönderin
3. Botunuza bir isim ve kullanıcı adı verin
4. BotFather size bir token verecek, bunu `.env` dosyasına ekleyin

## Chat ID Alma

1. Telegram'da [@userinfobot](https://t.me/userinfobot) ile konuşun
2. Size verilen ID'yi `.env` dosyasına ekleyin

## Kullanım

### Yerel Kullanım (Test için)

Botu çalıştırmak için:
```bash
python bot.py
```

### Cloud'da Deploy (7/24 Çalışması için)

Detaylı adımlar için `DEPLOYMENT.md` dosyasına bakın. Kısaca:

1. **Railway.app** (Önerilen):
   - GitHub'a push edin
   - Railway.app'e bağlayın
   - Environment variables ekleyin
   - Otomatik deploy!

2. **Render.com**:
   - GitHub'a push edin
   - Render.com'da Background Worker oluşturun
   - Environment variables ekleyin
   - Deploy edin!

Bot her gün otomatik olarak çalışma planınızı takip eder ve size bildirimler gönderir.

## Çalışma Planı

- 08:00 - 08:30: Rutin 1: PARAGRAF (Isınma)
- 08:30 - 09:15: Rutin 2: TÜRKÇE D.B. (Ezber/Yazma)
- 09:15 - 09:30: Mola
- 09:30 - 12:00: Blok 1: MATEMATİK (Kral Ders)
- 12:00 - 13:00: Öğle Yemeği & Dinlenme
- 13:00 - 15:00: Blok 2: FİZİK (Zorba Ders)
- 15:00 - 15:15: Mola
- 15:15 - 16:45: Blok 3: GEOMETRİ (Nankör Ders)
- 16:45 - 18:45: Blok 4: KİMYA (Paralel)
- 18:45 - 19:45: Akşam Yemeği & Dinlenme
- 19:45 - 21:15: Blok 5: BİYOLOJİ (Paralel)
- 21:15 - 22:30: Blok 6: PDF Soru Çözümü (Hasat)

