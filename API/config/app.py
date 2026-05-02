import streamlit as st

st.set_page_config(
    page_title="胡啟萱的App 🫐",
    page_icon="🫐",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://www.extremelycoolapp.com/help',
        'Report a bug': "https://www.extremelycoolapp.com/bug",
        'About': "https://www.streamlit.io/about"
    }
)

st.title("胡啟萱的App 🫐")
st.write("这是一个基于Streamlit的App，用于展示胡啟萱的项目。")

st.sidebar.title("API列表")
st.sidebar.write("函数")