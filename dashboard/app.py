import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

import streamlit as st
import pandas as pd
import plotly.express as px

from db.database import init_db, get_latest_rates, get_history
from bot.fetcher import TRACKED_CURRENCIES

init_db()

st.set_page_config(page_title="Currency Dashboard", page_icon="💱", layout="wide")
st.title("💱 Currency Dashboard")
st.caption("Данные обновляются каждый час через бота")

# --- Current rates ---
st.header("Текущие курсы к USD")
rates = get_latest_rates("USD")

if rates:
    cols = st.columns(len(rates))
    for col, (currency, rate) in zip(cols, rates.items()):
        col.metric(label=currency, value=f"{rate:.4f}")
else:
    st.warning("Нет данных. Запусти бота чтобы загрузить курсы.")

st.divider()

# --- Historical chart ---
st.header("История курса")

col1, col2 = st.columns([1, 3])
with col1:
    selected_currency = st.selectbox("Валюта", TRACKED_CURRENCIES)
    days = st.slider("Дней", min_value=1, max_value=30, value=7)

history = get_history("USD", selected_currency, days=days)

with col2:
    if history:
        df = pd.DataFrame(history)
        df["date"] = pd.to_datetime(df["date"])
        fig = px.line(
            df, x="date", y="rate",
            title=f"{selected_currency}/USD за {days} дней",
            labels={"date": "Дата", "rate": "Курс"},
            markers=True,
        )
        fig.update_layout(hovermode="x unified")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info(f"Нет данных по {selected_currency} за последние {days} дней.")

st.divider()

# --- Comparison table ---
st.header("Сравнительная таблица (последние 7 дней)")

if rates:
    df_table = pd.DataFrame([
        {"Валюта": currency, "Текущий курс": f"{rate:.4f}"}
        for currency, rate in rates.items()
    ])
    st.dataframe(df_table, use_container_width=True, hide_index=True)
