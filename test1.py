import streamlit as st

st.title("My First Streamlit App 🚀")

st.write("こんにちは！これはハッカソン用のデモアプリです")

name = st.text_input("名前を入力してください")

if st.button("実行"):
    st.success(f"{name} さん、ようこそ！")