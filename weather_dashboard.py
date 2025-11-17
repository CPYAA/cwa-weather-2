import requests
import streamlit as st
import pandas as pd
import json

# 你的中央氣象署 API Key
API_KEY = "CWA-24CFA903-427F-4281-9AA5-DB80DE9089CE"

# 選擇要查詢的城市
city = st.selectbox("選擇城市", ["Taipei", "Kaohsiung", "Taichung", "Tainan", "Hualien"])

# API URL
url = f"https://opendata.cwa.gov.tw/api/v1/rest/datastore/F-C0032-001?Authorization={API_KEY}&locationName={city}"

# 發送請求
response = requests.get(url, verify=False)  # verify=False 用於忽略 SSL 證書錯誤

# 解析 JSON
data = response.json()

# 將資料整理成 DataFrame
records = data.get("records", {}).get("location", [])
weather_list = []

for loc in records:
    location_name = loc.get("locationName")
    for weather_element in loc.get("weatherElement", []):
        element_name = weather_element.get("elementName")
        for time_item in weather_element.get("time", []):
            weather_list.append({
                "地點": location_name,
                "天氣參數": element_name,
                "開始時間": time_item.get("startTime"),
                "結束時間": time_item.get("endTime"),
                "數值": time_item.get("parameter", {}).get("parameterName")
            })

df = pd.DataFrame(weather_list)

# 顯示 DataFrame
st.title(f"{city} 36 小時天氣預報")
st.dataframe(df)
