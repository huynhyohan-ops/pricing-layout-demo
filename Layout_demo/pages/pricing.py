import streamlit as st
from menu import top_menu

# Sub-page: Normalize
def render_pricing_normalize():
    st.subheader("Pricing → Normalize")
    st.write("🚧 Đây là trang mô phỏng. Sau này sẽ gắn logic normalize thật vào đây.")
    st.write("Ví dụ: upload file giá, xử lý pandas, cho tải file normalized...")

# Sub-page: Quote
def render_pricing_quote():
    st.subheader("Pricing → Quote")
    st.write("🚧 Trang Quote (báo giá). Sau này có thể cho nhập giá, lưu template báo giá, v.v.")

# Sub-page: Schedule
def render_pricing_schedule():
    st.subheader("Pricing → Schedule")
    st.write("🚧 Trang Schedule. Sau này có thể show lịch tàu, tuyến, filter theo cảng...")

# Toàn bộ nội dung page Pricing
# Không cần if __name__..., Streamlit sẽ execute file này khi page được chọn
top_menu(active="pricing")  # MENU CẤP 1

st.title("💲 Pricing")

# MENU CẤP 2: Normalize / Quote / Schedule
if "pricing_subpage" not in st.session_state:
    st.session_state["pricing_subpage"] = "normalize"

sub_cols = st.columns(3)
with sub_cols[0]:
    if st.button("Normalize"):
        st.session_state["pricing_subpage"] = "normalize"
with sub_cols[1]:
    if st.button("Quote"):
        st.session_state["pricing_subpage"] = "quote"
with sub_cols[2]:
    if st.button("Schedule"):
        st.session_state["pricing_subpage"] = "schedule"

st.write("")  # spacing nhỏ

sub = st.session_state["pricing_subpage"]

if sub == "normalize":
    render_pricing_normalize()
elif sub == "quote":
    render_pricing_quote()
elif sub == "schedule":
    render_pricing_schedule()
