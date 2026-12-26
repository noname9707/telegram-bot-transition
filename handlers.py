from aiogram import Router, Bot
from aiogram.filters import CommandStart
from aiogram.types import Message, BotCommand
from keyboards import inline_markup

router = Router()

@router.message(CommandStart())
async def start(message: Message):
    await message.answer(
        f'{message.from_user.first_name}, Добро пожаловать!', reply_markup=inline_markup
    )

async def set_commands(bot: Bot):
    commands=[
        BotCommand(command='start', description='Запустить бота')
    ]
    await bot.set_my_commands(commands)