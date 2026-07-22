import telebot

from config import BOT_TOKEN


# Хендлеры
from handlers.start import register_start
from handlers.back import register_back

from handlers.master import register_master
from handlers.client import register_client

from handlers.booking import register_booking
from handlers.register import register_registration

from handlers.services import register_services
from handlers.admin_services import register_admin_services

from handlers.statistics import register_statistics
from handlers.master_bookings import register_master_bookings


# Сервисы
from services.booking_checker import update_old_bookings


bot = telebot.TeleBot(
    BOT_TOKEN,
    parse_mode="HTML"
)


# =========================
# РЕГИСТРАЦИЯ ХЕНДЛЕРОВ
# =========================

# Старт / назад
register_start(bot)
register_back(bot)


# Клиент
register_client(bot)
register_booking(bot)


# Мастер
register_master(bot)
register_master_bookings(bot)


# Регистрация
register_registration(bot)


# Услуги
register_services(bot)
register_admin_services(bot)


# Статистика
register_statistics(bot)


# =========================
# ПРОВЕРКА СТАРЫХ ЗАПИСЕЙ
# =========================

try:
    update_old_bookings()
    print("✅ Старые записи обновлены")
except Exception as e:
    print("⚠️ Ошибка проверки записей:", e)



print("🚀 Бот запущен")


# =========================
# ЗАПУСК
# =========================

bot.infinity_polling(
    skip_pending=True
)