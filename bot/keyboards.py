from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from bot.fetcher import TRACKED_CURRENCIES


def currency_keyboard(prefix: str) -> InlineKeyboardMarkup:
    buttons = [
        InlineKeyboardButton(text=c, callback_data=f"{prefix}:{c}")
        for c in TRACKED_CURRENCIES
    ]
    rows = [buttons[i:i+4] for i in range(0, len(buttons), 4)]
    return InlineKeyboardMarkup(inline_keyboard=rows)
