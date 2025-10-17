import requests
import streamlit as st

def get_exchange_rates(base_currency="USD"):
    """
    ดึงข้อมูลอัตราแลกเปลี่ยนจาก https://www.exchangerate-api.com/
    ต้องมี API key ของคุณเอง
    """
    # 👉 สมัครและรับ API Key ฟรีที่ https://www.exchangerate-api.com/
    API_KEY = "28128ef64cd93ca0a4f3661f"


    url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/{base_currency}"

    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return response.json()
        else:
            print("Error:", response.status_code, response.text)
            return None
    except Exception as e:
        print("Exception:", e)
        return None
