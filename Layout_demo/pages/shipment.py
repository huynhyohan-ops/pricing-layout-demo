import streamlit as st
from menu import top_menu

def render_follow_shipment():
    st.subheader("Shipment → Follow shipment")
    st.write("🚧 Mô phỏng Follow shipment.")
    st.write("- Sau này sẽ gắn bảng lô hàng, filter, KPI tháng, SI/CY alerts...")

def render_shipment_dashboard():
    st.subheader("Shipment → Dashboard")
    st.write("🚧 Mô phỏng Shipment Dashboard.")
    st.write("- Sau này sẽ gắn biểu đồ Volume/Profit theo khách, tuyến, tuần...")

top_menu(active="shipment")  # MENU CẤP 1

st.title("🚢 Shipment")

if "shipment_subpage" not in st.session_state:
    st.session_state["shipment_subpage"] = "follow"

sub_cols = st.columns(2)
with sub_cols[0]:
    if st.button("Follow shipment"):
        st.session_state["shipment_subpage"] = "follow"
with sub_cols[1]:
    if st.button("Dashboard"):
        st.session_state["shipment_subpage"] = "dashboard"

st.write("")

sub = st.session_state["shipment_subpage"]

if sub == "follow":
    render_follow_shipment()
elif sub == "dashboard":
    render_shipment_dashboard()
