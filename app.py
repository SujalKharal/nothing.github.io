import streamlit as st
import requests

def getCurrencyCode(baseURL2, country):
    try:
        response = requests.get(baseURL2 + f"/{country}")
        if response.status_code == 404:
                    st.success("Country Not Found")
                    return None
        response.raise_for_status()
        if response.status_code == 200:
            data = response.json()
            currencyCode = data[0]["currencies"][0]["code"]
            return currencyCode
    except requests.exceptions.RequestException as e:
        st.write(e)
        return None
    
def getCurrencyMultiplier(baseURL1, currencyCode):
    try:
        response = requests.get(baseURL1 + f"/{currencyCode}")
        if response.status_code == 404:
            st.success("Country Not Found")
            return None
        response.raise_for_status()
        if response.status_code == 200:
            data = response.json()
            currencyMultiplier = data["conversion_rates"]["NPR"]
            return currencyMultiplier
    except requests.exceptions.RequestException as e:
        st.write(e)
        return None

def CurrencyIntoNPR(amount, multiplier):
    return amount * multiplier
st.title('Currency Converter')
st.header("This Web App Helps You To Convert Currency Of Any Country Into Nepalese Rupee(NPR)")
amount = st.number_input("Enter A Amount")
country = st.text_input("Enter The Country Whose Currency From Which You Want To Convert The Given Amount To NPR. #Example: Japan")

baseURL = "https://v6.exchangerate-api.com/v6/c51d714a878e99039b1d4107/latest"
baseURL2 = "https://countries.dev/name"

try: 
    if amount and country:
        currencyCode = getCurrencyCode(baseURL2 , country.strip())
        if currencyCode != None:
            currencyMultiplier = getCurrencyMultiplier(baseURL, currencyCode)
            if currencyMultiplier != None:
                AmountInNPR = CurrencyIntoNPR(amount, currencyMultiplier)
                st.success(f"{AmountInNPR} NPR")
except Exception as e:
    st.write(e)
    
            
