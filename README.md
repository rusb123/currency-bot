# Currency Bot + Dashboard

Telegram-бот для отслеживания курсов валют с веб-дашбордом на Streamlit.

## Features

- Актуальные курсы 8 валют к USD (обновление каждый час)
- История курса за любой период
- Подписка на ежедневную рассылку в 9:00
- Интерактивный дашборд с графиками
- Бесплатное публичное API — без ключей

## Tech Stack

| Компонент | Технология |
|---|---|
| Бот | aiogram 3 (async) |
| HTTP клиент | aiohttp |
| Планировщик | APScheduler |
| База данных | SQLite |
| Дашборд | Streamlit + Plotly |

## Быстрый старт

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env
# Вставь BOT_TOKEN от @BotFather в .env
```

### Запуск бота

```bash
python main.py
```

### Запуск дашборда (отдельный терминал)

```bash
streamlit run dashboard/app.py
```

Дашборд откроется на `http://localhost:8501`

## Команды бота

| Команда | Описание |
|---|---|
| `/start` | Приветствие и список команд |
| `/rates` | Текущие курсы всех валют |
| `/history` | История курса выбранной валюты |
| `/subscribe` | Подписаться на ежедневную рассылку |
| `/unsubscribe` | Отписаться от рассылки |
| `/mysubs` | Мои активные подписки |

## Отслеживаемые валюты

EUR · RUB · GBP · JPY · CNY · KZT · TRY · AED

## Структура проекта

```
currency-bot/
├── main.py              # Точка входа бота
├── bot/
│   ├── fetcher.py       # Загрузка курсов с API
│   ├── handlers.py      # Обработчики команд
│   ├── keyboards.py     # Inline-клавиатуры
│   └── scheduler.py     # Планировщик задач
├── db/
│   └── database.py      # SQLite — сохранение и выборка
├── dashboard/
│   └── app.py           # Streamlit дашборд
└── requirements.txt
```

## API

Используется бесплатное API без ключей: [open.er-api.com](https://open.er-api.com)
