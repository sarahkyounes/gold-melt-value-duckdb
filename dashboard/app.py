import duckdb
import streamlit as st
from pathlib import Path
import requests

TROY_OUNCE_GRAMS = 31.1035

@st.cache_data(ttl=300)
def get_live_gold_price():
    """
    Gets live gold price per troy ounce in USD from Gold-API.com.
    Refreshes every 5 minutes.
    If the API fails, returns None.
    """
    url = "https://api.gold-api.com/price/XAU"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        if "price" in data:
            return float(data["price"])

        if "ask" in data:
            return float(data["ask"])

        if "value" in data:
            return float(data["value"])

        return None

    except Exception:
        return None

st.set_page_config(
    page_title="Gold Melt Value Calculator",
    page_icon="⚜️",
    layout="centered"
)

st.markdown(
    """
    <style>
        html, body, [data-testid="stAppViewContainer"] {
            overflow-x: hidden;
        }

    </style>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div style="
        padding: 1.2rem;
        border-radius: 14px;
        background: linear-gradient(135deg, #1A1D24, #111827);
        border: 1px solid #e59935;
        margin-bottom: 1rem;
        text-align: center;
    ">
        <h2 style="margin: 0; color: #e59935;">
            Live Gold Valuation Tool
        </h2>
        <p style="margin: 0.5rem 0 0 0; color: #F5F5F5;">
            Estimate melt value using live spot pricing, karat purity, and item weight.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


db_path = Path(__file__).resolve().parents[1] / "gold_melt_value.duckdb"
con = duckdb.connect(str(db_path))

latest_price = con.execute("""
    SELECT
        date,
        gold_price_usd_per_oz
    FROM gold_prices
    WHERE date = (SELECT MAX(date) FROM gold_prices)
""").fetchdf()

karats = con.execute("""
    SELECT karat, purity_percent
    FROM karats
    ORDER BY karat
""").fetchdf()

latest_date = latest_price.loc[0, "date"]
historical_gold_price = float(latest_price.loc[0, "gold_price_usd_per_oz"])

live_gold_price = get_live_gold_price()

st.subheader("Gold Price Used for Estimate", anchor=False)

if live_gold_price is not None:
    latest_gold_price = live_gold_price
    price_source = "Live spot price from Gold-API.com"

    st.metric(
        "Gold price per troy ounce",
        f"${latest_gold_price:,.2f}"
    )

    st.caption(
    f"Using live gold spot price. Historical dataset latest price: "
    f"${historical_gold_price:,.2f} on {latest_date.strftime('%Y-%m-%d')}."
    )

else:
    latest_gold_price = historical_gold_price
    price_source = "Historical dataset fallback"

    st.warning("Live gold price API is unavailable right now. Using latest historical dataset price instead.")

    st.metric(
        "Gold price per troy ounce",
        f"${latest_gold_price:,.2f}"
    )

    st.caption(f"Using latest historical dataset price from {latest_date}.")

selected_karat = st.selectbox(
    "Select gold karat",
    options=karats["karat"].tolist(),
    index=karats["karat"].tolist().index(14)
)

weight_grams = st.number_input(
    "Enter item weight in grams",
    min_value=0.0,
    value=12.5,
    step=0.1
)

purity_percent = float(
    karats.loc[karats["karat"] == selected_karat, "purity_percent"].iloc[0]
)

melt_value_per_gram = (
    latest_gold_price / TROY_OUNCE_GRAMS
) * (purity_percent / 100)

estimated_melt_value = weight_grams * melt_value_per_gram

st.subheader("Estimated Melt Value")

st.metric("Purity", f"{purity_percent:.1f}%")
st.metric("Melt value per gram", f"${melt_value_per_gram:,.2f}")
st.metric("Estimated item melt value", f"${estimated_melt_value:,.2f}")

st.subheader("Buyer Offer Scenarios")

col1, col2, col3 = st.columns(3)

with col1:
    offer = estimated_melt_value * 0.70
    loss = estimated_melt_value - offer
    st.metric("70% offer", f"${offer:,.2f}")
    st.caption(f"Loss below melt: ${loss:,.2f}")

with col2:
    offer = estimated_melt_value * 0.80
    loss = estimated_melt_value - offer
    st.metric("80% offer", f"${offer:,.2f}")
    st.caption(f"Loss below melt: ${loss:,.2f}")

with col3:
    offer = estimated_melt_value * 0.90
    loss = estimated_melt_value - offer
    st.metric("90% offer", f"${offer:,.2f}")
    st.caption(f"Loss below melt: ${loss:,.2f}")

st.write("---")

st.caption(
    "Estimate only. Actual resale offers may vary and may not include gemstones, brand value, dealer margins, refining fees, or taxes."
)

con.close()