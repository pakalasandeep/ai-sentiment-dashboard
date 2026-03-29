import streamlit as st
import requests

st.title("📊 AI Customer Sentiment Dashboard")

text = st.text_area("Enter customer feedback:")

if st.button("Analyze"):
    res = requests.post(
        "http://127.0.0.1:8000/predict",
        params={"text": text}
    )
    st.write("Result:", res.json())