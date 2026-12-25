from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

inline_markup = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text='🚀 Тестовая кнопка',
                url='https://t.me/centaroy_vpnbot',
                style='success'
            )
        ]
    ]
)