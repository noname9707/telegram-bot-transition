from aiogram import Bot, Dispatcher
import os, asyncio
from dotenv import load_dotenv
load_dotenv()


load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

from handlers import router as start_router
dp.include_router(start_router)

async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())