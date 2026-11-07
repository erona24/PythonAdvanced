import streamlit as st
import pandas as pd
import plotly.express as px

books_df=pd.read_csv("bestsellers_with_categories_2022_03_27.csv")
st.title("Bestselling books analysis")
st.write("This app analyzes the Amazon Top Bestselling books from 2009-2022")

st.subheader("Summary Statistics")
total_books = books_df.shape[0]
unique_titles = books_df['Name'].unique()
average_rating = books_df['User Rating'].mean()
average_price = books_df['Price'].mean()

col1,col2,col3,col4 = st.columns(4)

col1.metric("Total Books",total_books)
col2.metric("Unique Books",unique_titles)
col3.metric("AVG",f"{average_rating:.2f}")
col4.metric("AVG price",f"{average_price:.2f}")

st.subheader("Dataset Preview")
st.write(books_df.head())

col1, col2 = st.columns(2)

with col1:
    st.header("Top 10 Authors")
    top_authors = books_df['Authors'].value_counts().head10
    st.bar_chart(top_authors)

with col2:
    st.header("Top 10 Titles")
    top_titles = books_df['Name'].value_counts().head10
    st.bar_chart(top_titles)

st.subheader("Genre Distribution")
fig = px.pie(books_df,names="Genre",title="most liked genre 2009-2022",color="Genre",color_discrete_sequence=px.colors.sequential.Plasma)
st.plotly_chart(fig)

st.subheader("Number of fiction")