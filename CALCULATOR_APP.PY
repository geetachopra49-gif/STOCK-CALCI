import streamlit as st
import pandas as pd

# -----------------------
# Helper Functions
# -----------------------
def format_inr(value):
    """Format number with commas for INR."""
    if pd.isna(value):
        return ""
    return f"₹{value:,.2f}"

def calc_calculator(capital, risk_perc, entry, sl, nr, custom_r):
    """Returns calculation dictionary."""
    # Risk per trade
    risk_amount = capital * (risk_perc / 100)

    # Qty calculations
    raw_qty = risk_amount / abs(entry - sl)
    final_qty = raw_qty * 0.95  # reduce by 5%

    # Capital deployed
    raw_capital_deployed = raw_qty * entry
    final_capital_deployed = final_qty * entry

    raw_capital_perc = (raw_capital_deployed / capital) * 100
    final_capital_perc = (final_capital_deployed / capital) * 100

    # Custom R profit
    target_price = entry + (abs(entry - sl) * custom_r)
    profit_raw = (target_price - entry) * raw_qty
    profit_final = (target_price - entry) * final_qty

    return {
        "NR": nr,
        "Risk %": risk_perc,
        "Entry": entry,
        "SL": sl,
        "Raw Qty": int(raw_qty),
        "Final Qty": int(final_qty),
        "% Cap Deploy (Raw)": raw_capital_perc,
        "₹ Cap Deploy (Raw)": raw_capital_deployed,
        "% Cap Deploy (Final)": final_capital_perc,
        "₹ Cap Deploy (Final)": final_capital_deployed,
        f"Target @ {custom_r}R": target_price,
        f"Profit ₹ @ {custom_r}R (Raw)": profit_raw,
        f"Profit ₹ @ {custom_r}R (Final)": profit_final
    }

# -----------------------
# Streamlit UI
# -----------------------
st.set_page_config(page_title="📊 Stock Trading Calculator", layout="wide")

st.title("📊 Stock Market Risk & Quantity Calculator")

col1, col2 = st.columns(2)

# User Inputs - shared
with st.sidebar:
    st.header("⚙️ Common Inputs")
    capital = st.number_input("💰 Capital", value=1500000, step=1000)
    risk_perc = st.number_input("⚠️ % Risk per trade", value=1.0, step=0.01, format="%.2f")
    entry = st.number_input("📈 Entry Price", value=100.0, step=0.05)
    sl = st.number_input("🛑 Stop Loss Price", value=95.0, step=0.05)
    custom_r = st.number_input("🎯 Custom R Multiple", value=2.0, step=0.1)

# Full Capital Calculator
with col1:
    st.subheader("🏦 Full Capital Calculator")
    nr_full = st.number_input("NR (Full Capital)", value=1.0, step=0.1, key="nr_full")
    data_full = calc_calculator(capital, risk_perc, entry, sl, nr_full, custom_r)

    df_full = pd.DataFrame([data_full])
    df_full_display = df_full.copy()
    # Format values
    for col in ["₹ Cap Deploy (Raw)", "₹ Cap Deploy (Final)", f"Profit ₹ @ {custom_r}R (Raw)", f"Profit ₹ @ {custom_r}R (Final)"]:
        df_full_display[col] = df_full_display[col].apply(format_inr)
    # Highlight >25% capital deployed
    def highlight_red(val):
        color = 'background-color: #ff4d4d' if val > 25 else ''
        return color
    st.dataframe(df_full_display.style.applymap(highlight_red, subset=["% Cap Deploy (Raw)", "% Cap Deploy (Final)"]))

# 25% Capital Calculator
with col2:
    st.subheader("💳 25% Capital Calculator")
    nr_quarter = st.number_input("NR (25% Capital)", value=1.0, step=0.1, key="nr_quarter")
    data_quarter = calc_calculator(capital * 0.25, risk_perc, entry, sl, nr_quarter, custom_r)

    df_quarter = pd.DataFrame([data_quarter])
    df_quarter_display = df_quarter.copy()
    for col in ["₹ Cap Deploy (Raw)", "₹ Cap Deploy (Final)", f"Profit ₹ @ {custom_r}R (Raw)", f"Profit ₹ @ {custom_r}R (Final)"]:
        df_quarter_display[col] = df_quarter_display[col].apply(format_inr)
    st.dataframe(df_quarter_display.style.applymap(highlight_red, subset=["% Cap Deploy (Raw)", "% Cap Deploy (Final)"]))
