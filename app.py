import streamlit as st
import pandas as pd

st.title("Simple Data Dashboard")

data = {
    "Day": ["Mon", "Tue", "Wed", "Thu", "Fri"],
    "Sales": [120, 150, 90, 180, 200]
}

df = pd.DataFrame(data)

st.subheader("Sales Data")
st.dataframe(df)

st.subheader("Sales Chart")
st.bar_chart(df.set_index("Day"))
