from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart, Command

from bot.fetcher import fetch_rates, TRACKED_CURRENCIES
from bot.keyboards import currency_keyboard
from db.database import (
    get_latest_rates, get_history,
    add_subscription, remove_subscription, get_subscriptions,
)

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        "💱 <b>Currency Bot</b>\n\n"
        "Команды:\n"
        "/rates — текущие курсы\n"
        "/history — история курса валюты\n"
        "/subscribe — подписаться на ежедневную рассылку\n"
        "/unsubscribe — отписаться\n"
        "/mysubs — мои подписки",
        parse_mode="HTML",
    )


@router.message(Command("rates"))
async def cmd_rates(message: Message):
    rates = get_latest_rates("USD")
    if not rates:
        rates = await fetch_rates("USD")

    lines = [f"<b>Курсы к USD</b> 💵\n"]
    for currency, rate in rates.items():
        lines.append(f"  {currency}: <code>{rate:.4f}</code>")

    await message.answer("\n".join(lines), parse_mode="HTML")


@router.message(Command("history"))
async def cmd_history(message: Message):
    await message.answer(
        "Выбери валюту для просмотра истории за 7 дней:",
        reply_markup=currency_keyboard("history"),
    )


@router.callback_query(F.data.startswith("history:"))
async def history_callback(callback: CallbackQuery):
    currency = callback.data.split(":")[1]
    history = get_history("USD", currency, days=7)

    if not history:
        await callback.message.edit_text(f"Нет данных по {currency} за последние 7 дней.")
        return

    lines = [f"<b>История {currency}/USD за 7 дней</b>\n"]
    for entry in history:
        lines.append(f"  {entry['date']}: <code>{entry['rate']:.4f}</code>")

    await callback.message.edit_text("\n".join(lines), parse_mode="HTML")
    await callback.answer()


@router.message(Command("subscribe"))
async def cmd_subscribe(message: Message):
    await message.answer(
        "Выбери валюту для подписки:",
        reply_markup=currency_keyboard("sub"),
    )


@router.callback_query(F.data.startswith("sub:"))
async def subscribe_callback(callback: CallbackQuery):
    currency = callback.data.split(":")[1]
    add_subscription(callback.from_user.id, currency)
    await callback.message.edit_text(f"✅ Подписан на ежедневный курс {currency}/USD")
    await callback.answer()


@router.message(Command("unsubscribe"))
async def cmd_unsubscribe(message: Message):
    await message.answer(
        "Выбери валюту для отписки:",
        reply_markup=currency_keyboard("unsub"),
    )


@router.callback_query(F.data.startswith("unsub:"))
async def unsubscribe_callback(callback: CallbackQuery):
    currency = callback.data.split(":")[1]
    remove_subscription(callback.from_user.id, currency)
    await callback.message.edit_text(f"❌ Отписан от {currency}/USD")
    await callback.answer()


@router.message(Command("mysubs"))
async def cmd_mysubs(message: Message):
    subs = get_subscriptions(message.from_user.id)
    if not subs:
        await message.answer("У тебя нет активных подписок.")
    else:
        await message.answer(f"Твои подписки: {', '.join(subs)}")
