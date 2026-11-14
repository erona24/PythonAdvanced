
import pandas as pd
import streamlit as st
import plotly.express as px

books_df = pd.read_csv("bestsellers_with_categories_2022_03_27.csv")

st.title("Best selling books")
st.write("This app analyzes the Amazon top selling books from 2009 to 2022")

st.sidebar.header("Add new book data")

with st.sidebar.form("book_form"):
    new_name = st.text_input("Book Name")
    new_author = st.text_input("Author")
    new_user_rating = st.slider("User Rating", 0.0, 5.0, 0.0, 0.1)
    new_reviews = st.number_input("Reviews", min_value=0, step=1)
    new_price = st.number_input("Price", min_value=0, step=1)
    new_year = st.number_input("Year", min_value=2009, max_value=2022, step=1)
    new_genre = st.selectbox("Genre", books_df["Genre"].unique())

    submit_button = st.form_submit_button(label="Add Book")

    if submit_button:
        new_data = {
            "Name": new_name,
            "Author": new_author,
            "User Rating": new_user_rating,
            "Reviews": new_reviews,
            "Price": new_price,
            "Year": new_year,
            "Genre": new_genre
        }

        books_df = pd.concat(
            [pd.DataFrame(new_data, index=[0]), books_df],
            ignore_index=True
        )

        books_df.to_csv(
            "bestsellers_with_categories_2022_03_27.csv",
            index=False
        )

        st.sidebar.success("New book added successfully")

st.sidebar.header("Filter Options")
selected_author = st.sidebar.selectbox("Selected Author",["All"] + list(books_df["Author"].unique()))
selected_year = st.sidebar.selectbox("Select Year",["All"] + list(books_df["Year"].unique()))
selected_genre = st.sidebar.selectbox("Select Genre",["All"] + list(books_df["Genre"].unique()))


filtered_books_df = books_df.copy()

if selected_author != "All":
    filtered_books_df = filtered_books_df[filtered_books_df["Author"]==selected_author]

if selected_year != "All":
    filtered_books_df = filtered_books_df[filtered_books_df["Year"]==int(selected_year)]

if selected_genre != "All":
    filtered_books_df = filtered_books_df[filtered_books_df["Genre"]==selected_genre]

st.subheader("Summary statistic")

total_books = filtered_books_df.shape[0]
unique_titles = filtered_books_df["Name"].nunique()

col1,col2 = st.columns(2)

col1.metric("Total books",total_books)
col2.metric("unique titles",unique_titles)
