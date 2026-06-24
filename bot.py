from telegram import Bot
from apscheduler.schedulers.blocking import BlockingScheduler
import pytz
import os

TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = "-1003843622530"

bot = Bot(token=TOKEN)

def send_message(text):
    bot.send_message(chat_id=CHAT_ID, text=text)

scheduler = BlockingScheduler(timezone=pytz.timezone('Asia/Dhaka'))

# Saturday - Thursday

scheduler.add_job(
    lambda: send_message("🚌 Bus Time! সবাই প্রস্তুত হোন।"),
    'cron',
    day_of_week='sat,mon,tue,wed,thu',
    hour=8,
    minute=5
)

scheduler.add_job(
    lambda: send_message("🏢 Office Start. শুভ সকাল!"),
    'cron',
    day_of_week='sat,mon,tue,wed,thu',
    hour=9,
    minute=0
)

scheduler.add_job(
    lambda: send_message("☕ Tiffin Time!"),
    'cron',
    day_of_week='sat,mon,tue,wed,thu',
    hour=10,
    minute=55
)

scheduler.add_job(
    lambda: send_message("🕌 Namaz & Lunch Break."),
    'cron',
    day_of_week='sat,mon,tue,wed,thu',
    hour=13,
    minute=15
)

scheduler.add_job(
    lambda: send_message("🏠 Office End. ধন্যবাদ সবাইকে।"),
    'cron',
    day_of_week='sat,mon,tue,wed,thu',
    hour=16,
    minute=50
)

print("Employee Reminder Bot Running...")
scheduler.start()
