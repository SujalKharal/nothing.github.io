#c51d714a878e99039b1d4107
# https://v6.exchangerate-api.com/v6/c51d714a878e99039b1d4107/latest/USD
import streamlit as st
import requests
    
def getCurrencyMultiplier(baseURL1, currencyCode):
    try:
        response = requests.get(baseURL1)
        if response.status_code == 404:
            st.error("Something Went Wrong")
            return None
        response.raise_for_status()
        if response.status_code == 200:
            data = response.json()
            currencyMultiplier = data["conversion_rates"][currencyCode]
            return currencyMultiplier
    except requests.exceptions.RequestException as e:
        st.error(e)
        return None

def NPRIntoCurrency(amount, multiplier):
    return amount * multiplier
st.title('Currency Converter')
st.header("This Web App Helps You To Convert Nepalese Currency Into Other Currency")
amount = st.number_input("Enter A Amount")
country = st.selectbox("Choose The Currency To Convert To:", ["INR", "USD", "EUR", "JPY", "KRW","CHF"])

baseURL = "https://v6.exchangerate-api.com/v6/c51d714a878e99039b1d4107/latest/NPR"

try:
    if st.button("Convert"):
        currencyMultiplier = getCurrencyMultiplier(baseURL, country)
        st.write(currencyMultiplier)
        if currencyMultiplier != None:
            convertedAmount = NPRIntoCurrency(amount, currencyMultiplier)
            if convertedAmount != None:
                st.success(f"{convertedAmount:.2f} {country}")
except Exception as e:
    st.error(e)
            
