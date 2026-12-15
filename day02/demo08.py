import streamlit as st
import pandas as pd

st.title("GenAI at Sunbeam")
st.write("We are learning generative AI at Sunbeam from Nilesh sir.")

books_df = pd.read_csv("books_hdr.csv")
st.dataframe(books_df)

# cmd> streamlit run demo08.py
