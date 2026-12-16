import streamlit as st
import pandas as pd

st.title("CSV Data Explorer using SQL")
st.subheader("Process any CSV data using SQL queries")

file = st.file_uploader("Upload any CSV File")
if file: # if some file is selected, ...
    df = pd.read_csv(file)
    st.dataframe(df)

sql = st.chat_input("Enter SQL query")
if sql: # if sql query is given, ...
    ## use pandasql to process data in "df"
    # result = ps.sqldf(sql, {"data", df})
    ## collect the result and display it
    # st.dataframe(result)
    pass

