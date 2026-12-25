from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from keyboards import inline_markup

router = Router()

@router.message(CommandStart())
async def start(message: Message):
    await message.answer(
        f'{message.from_user.first_name}, Добро пожаловать!', reply_markup=inline_markup
    )