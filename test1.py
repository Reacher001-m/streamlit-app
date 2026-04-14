import streamlit as st

st.title("My First Streamlit App 🚀")

st.write("こんにちは！これはハッカソン用のデモアプリです")

name = st.text_input("名前を入力してください")

if st.button("実行"):
    st.success(f"{name} さん、ようこそ！")

#これはテストです

#git pull origin main 
#originという名前のmainブランチの最新状態を習得して自分の環境に反映させてる。ほかの人の状態を取り込むために使用
#git checkout -b feature-login
#新しい作業用ブランチを作成してそこに移動する。 checkout>切り替え　-b>新規作成　feature-login>ブランチ名
#git push origin feature-login
#作ったブランチをgithubにアップする
