import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.enums import ParseMode

BOT_TOKEN = "9217635490:AAGFVmYr-_WuiB_pJk91WbqeB8YWR8V71yk"
VOICE_CHAT_LINK = "https://t.me/debati_live?videochat"
PHOTO_URL = "https://i.imgur.com/fvimIdz.jpeg"
CHAT_ID = -1002850497296

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

async def publish_post():
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="👉 Подключиться к голосовому чату 👈",
            url=VOICE_CHAT_LINK
        )]
    ])

    # Отправляем пост
    message = await bot.send_photo(
        chat_id=CHAT_ID,
        photo=PHOTO_URL,
        caption="<b>🎙️ Голосовой чат «Дебаты LIVE» запущен!</b>\n\nНажми кнопку ниже, чтобы присоединиться:",
        reply_markup=keyboard,
        parse_mode=ParseMode.HTML
    )

    # Закрепляем сообщение
    try:
        await bot.pin_chat_message(
            chat_id=CHAT_ID,
            message_id=message.message_id,
            disable_notification=True
        )
        print("Пост опубликован и закреплён")
    except Exception as e:
        print("Не удалось закрепить:", e)

async def scheduler():
    while True:
        await publish_post()
        # Ждём 24 часа (86400 секунд)
        await asyncio.sleep(86400)

async def main():
    print("Бот запущен. Автопостинг каждые 24 часа...")
    # Сразу публикуем один раз при запуске
    await publish_post()
    # Запускаем планировщик
    await scheduler()

if __name__ == "__main__":
    asyncio.run(main())