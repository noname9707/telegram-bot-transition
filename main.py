from aiogram import Bot, Dispatcher
import asyncio

from config import BOT_TOKEN

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

from handlers import router as start_router
dp.include_router(start_router)

from handlers import set_commands

async def main():
    await set_commands(bot)
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())