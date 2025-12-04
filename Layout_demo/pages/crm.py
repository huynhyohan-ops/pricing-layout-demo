import streamlit as st
from menu import top_menu

top_menu(active="crm")  # MENU CẤP 1

st.title("👥 CRM")

st.subheader("CRM – Demo layout")
st.write("🚧 Đây là trang CRM mô phỏng.")
st.write("- Sau này anh có thể thêm sub-menu kiểu: Leads / Customers / Activities, v.v.")
