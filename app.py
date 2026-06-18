import streamlit as st

st.title("📄 Fact Check Agent")

uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

if uploaded_file:
    st.success("PDF uploaded successfully")