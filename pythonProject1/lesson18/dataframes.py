import pandas as pd
import streamlit as st

st.header("Displaying dataframes")

data = pd.DataFrame({
    'name':['Dua','Erona','Lora'],
    'age':[22,33,44],
    'city':["Prishtine","Prishtine","Prishtine"]
})

st.dataframe(data)