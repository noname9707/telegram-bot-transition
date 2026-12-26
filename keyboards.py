from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from config import TARGET_URL

inline_markup = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text='🚀 Подключиться',
                url=TARGET_URL,
                style='success'
            )
        ]
    ]
)