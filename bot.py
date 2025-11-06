import os
import asyncio
from datetime import datetime, time, date, timezone, timedelta
from dotenv import load_dotenv
from telegram import Bot
from telegram.error import TelegramError

# Türkiye saati (UTC+3)
TURKEY_TZ = timezone(timedelta(hours=3))

# .env dosyasını yükle
load_dotenv()

# Bot token ve chat ID'yi al
BOT_TOKEN = os.getenv('BOT_TOKEN')
CHAT_ID = os.getenv('CHAT_ID')

# Bot instance oluştur
bot = Bot(token=BOT_TOKEN)

# Çalışma planı verileri
STUDY_PLAN = [
    {
        'start': time(8, 0),
        'end': time(8, 30),
        'duration': '30 dk',
        'block_name': 'Rutin 1: PARAGRAF (Isınma)',
        'task': 'Her gün 15-20 soru çöz.'
    },
    {
        'start': time(8, 30),
        'end': time(9, 15),
        'duration': '45 dk',
        'block_name': 'Rutin 2: TÜRKÇE D.B. (Ezber/Yazma)',
        'task': 'Konu videosu izle + Deftere YAZ.'
    },
    {
        'start': time(9, 15),
        'end': time(9, 30),
        'duration': '15 dk',
        'block_name': 'Mola',
        'task': 'Dinlenme zamanı'
    },
    {
        'start': time(9, 30),
        'end': time(12, 0),
        'duration': '150 dk',
        'block_name': 'Blok 1: MATEMATİK (Kral Ders)',
        'task': 'Video izle, "Durdur-Çöz", anla.'
    },
    {
        'start': time(12, 0),
        'end': time(13, 0),
        'duration': '60 dk',
        'block_name': 'Öğle Yemeği & Dinlenme',
        'task': 'Yemek ve dinlenme'
    },
    {
        'start': time(13, 0),
        'end': time(15, 0),
        'duration': '120 dk',
        'block_name': 'Blok 2: FİZİK (Zorba Ders)',
        'task': 'Video izle, "Durdur-Çöz", anla.'
    },
    {
        'start': time(15, 0),
        'end': time(15, 15),
        'duration': '15 dk',
        'block_name': 'Mola',
        'task': 'Dinlenme zamanı'
    },
    {
        'start': time(15, 15),
        'end': time(16, 45),
        'duration': '95 dk',
        'block_name': 'Blok 3: GEOMETRİ (Nankör Ders)',
        'task': 'Video izle, "Çizerek" çöz.'
    },
    {
        'start': time(16, 45),
        'end': time(18, 45),
        'duration': '120 dk',
        'block_name': 'Blok 4: KİMYA (Paralel)',
        'task': 'TYT/AYT videosu izle + Deftere YAZ.'
    },
    {
        'start': time(18, 45),
        'end': time(19, 45),
        'duration': '60 dk',
        'block_name': 'Akşam Yemeği & Dinlenme',
        'task': 'Yemek ve dinlenme'
    },
    {
        'start': time(19, 45),
        'end': time(21, 15),
        'duration': '90 dk',
        'block_name': 'Blok 5: BİYOLOJİ (Paralel)',
        'task': 'TYT/AYT videosu izle + Deftere YAZ.'
    },
    {
        'start': time(21, 15),
        'end': time(22, 30),
        'duration': '75 dk',
        'block_name': 'Blok 6: PDF Soru Çözümü (Hasat)',
        'task': 'Gün içinde öğrendiğin konuların PDF testi.'
    }
]


async def send_notification(message: str):
    """Telegram'a bildirim gönder"""
    try:
        await bot.send_message(chat_id=CHAT_ID, text=message)
        print(f"Bildirim gönderildi: {message}")
    except TelegramError as e:
        print(f"Bildirim gönderilemedi: {e}")


def format_time(t: time) -> str:
    """Zamanı formatla"""
    return t.strftime("%H:%M")


def create_start_message(block: dict) -> str:
    """Blok başlangıç mesajı oluştur"""
    return f"""🎯 YENİ BLOK BAŞLIYOR!

📚 {block['block_name']}
⏰ Süre: {block['duration']}
📝 Görev: {block['task']}
🕐 Başlangıç: {format_time(block['start'])}
🕐 Bitiş: {format_time(block['end'])}

Başarılar! 💪"""


def create_end_message(block: dict) -> str:
    """Blok bitiş mesajı oluştur"""
    return f"""✅ BLOK TAMAMLANDI!

📚 {block['block_name']}
⏰ Süre: {block['duration']}
🕐 Bitiş: {format_time(block['end'])}

Harika iş çıkardın! 🎉"""


async def check_and_send_notifications(sent_notifications: dict, current_date: date):
    """Zamanlanmış bildirimleri kontrol et ve gönder"""
    # Türkiye saatini kullan
    now = datetime.now(TURKEY_TZ)
    current_time = now.time()
    
    for i, block in enumerate(STUDY_PLAN):
        start_time = block['start']
        end_time = block['end']
        
        # Başlangıç bildirimi kontrolü
        start_key = f"start_{i}_{current_date}"
        if (start_time.hour == current_time.hour and 
            start_time.minute == current_time.minute and 
            start_key not in sent_notifications):
            await send_notification(create_start_message(block))
            sent_notifications[start_key] = True
        
        # Bitiş bildirimi kontrolü
        end_key = f"end_{i}_{current_date}"
        if (end_time.hour == current_time.hour and 
            end_time.minute == current_time.minute and 
            end_key not in sent_notifications):
            await send_notification(create_end_message(block))
            sent_notifications[end_key] = True
    
    # Günlük özet mesajı (07:50)
    summary_key = f"summary_{current_date}"
    if (current_time.hour == 7 and 
        current_time.minute == 50 and 
        summary_key not in sent_notifications):
        await send_daily_summary()
        sent_notifications[summary_key] = True


async def send_daily_summary():
    """Günlük özet mesajı gönder"""
    summary = "📅 GÜNLÜK ÇALIŞMA PLANI\n\n"
    for i, block in enumerate(STUDY_PLAN, 1):
        summary += f"{i}. {format_time(block['start'])} - {format_time(block['end'])} ({block['duration']})\n"
        summary += f"   {block['block_name']}\n"
        summary += f"   📝 {block['task']}\n\n"
    
    summary += "Başarılar! Bugün de harika bir gün olacak! 💪"
    await send_notification(summary)


async def send_startup_message():
    """Bot başladığında bildirim gönder"""
    now = datetime.now(TURKEY_TZ)
    current_time = now.strftime("%H:%M")
    current_date = now.strftime("%d.%m.%Y")
    
    message = f"""🤖 BOT BAŞLATILDI!

✅ Bot başarıyla çalışmaya başladı!
📅 Tarih: {current_date}
🕐 Saat: {current_time}

🎯 Çalışma planınız takip ediliyor.
📱 Bildirimler otomatik olarak gönderilecek.

Başarılar! Bugün de harika bir gün olacak! 💪"""
    
    await send_notification(message)


async def main():
    """Ana fonksiyon"""
    if not BOT_TOKEN or not CHAT_ID:
        print("HATA: BOT_TOKEN ve CHAT_ID .env dosyasında tanımlanmalı!")
        return
    
    print("Bot başlatılıyor...")
    print("Bot çalışıyor! Bildirimler gönderilecek...")
    print("Durdurmak için Ctrl+C basın.")
    
    # Bot başladığında bildirim gönder
    try:
        await send_startup_message()
    except Exception as e:
        print(f"Başlangıç bildirimi gönderilemedi: {e}")
    
    # Gönderilen bildirimleri takip et
    sent_notifications = {}
    # Türkiye saatini kullan
    last_date = datetime.now(TURKEY_TZ).date()
    last_check_minute = -1
    
    # Ana döngü
    try:
        while True:
            # Türkiye saatini kullan
            now = datetime.now(TURKEY_TZ)
            current_date = now.date()
            current_minute = now.minute
            
            # Yeni gün başladıysa bildirim listesini temizle
            if current_date != last_date:
                sent_notifications.clear()
                last_date = current_date
                print(f"Yeni gün başladı: {current_date}")
            
            # Her dakika kontrol et (ama aynı dakikada sadece bir kez)
            if current_minute != last_check_minute:
                await check_and_send_notifications(sent_notifications, current_date)
                last_check_minute = current_minute
            
            # 1 saniye bekle
            await asyncio.sleep(1)
    except KeyboardInterrupt:
        print("\nBot durduruldu.")


if __name__ == "__main__":
    asyncio.run(main())

