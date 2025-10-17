import streamlit as st
import pandas as pd
from currency_utils import get_exchange_rates

# ตั้งค่าหน้าเว็บ
st.set_page_config(page_title="💱 Exchange Rate App", layout="wide")

st.title("💹 แอปดูอัตราแลกเปลี่ยนเงินตรา (Exchange Rate API)")

# ------------------------------
# ส่วนที่ 1: เลือกสกุลเงินต้นทาง (Base Currency)
# ------------------------------
base_currency = st.selectbox(
    "เลือกสกุลเงินหลัก (Base Currency)",
    ["USD", "THB", "EUR", "JPY", "GBP", "AUD", "CNY"]
)

# ดึงข้อมูลจาก API
data = get_exchange_rates(base_currency)

if data:
    st.success(f"ข้อมูลอัปเดตล่าสุด: {data['time_last_update_utc']}")
    rates = data["conversion_rates"]
    df = pd.DataFrame(list(rates.items()), columns=["Currency", "Rate"])

    # แสดงตารางอัตราแลกเปลี่ยน
    st.subheader("📊 ตารางอัตราแลกเปลี่ยน")
    st.dataframe(df, use_container_width=True)

    # ------------------------------
    # ส่วนที่ 2: คำนวณแปลงสกุลเงิน
    # ------------------------------
    st.subheader("💰 คำนวณแปลงเงิน")

    col1, col2, col3 = st.columns(3)
    with col1:
        amount = st.number_input("จำนวนเงิน", min_value=0.0, value=100.0, step=1.0)
    with col2:
        target_currency = st.selectbox("แปลงเป็นสกุลเงิน", list(rates.keys()))
    with col3:
        st.write(" ")

    if st.button("คำนวณ"):
        rate = rates.get(target_currency)
        if rate:
            converted = amount * rate
            st.success(f"{amount:,.2f} {base_currency} = {converted:,.2f} {target_currency}")
        else:
            st.error("ไม่พบอัตราแลกเปลี่ยนของสกุลเงินนี้")

else:
    st.error("โหลดข้อมูลจาก API ไม่สำเร็จ กรุณาลองใหม่")
