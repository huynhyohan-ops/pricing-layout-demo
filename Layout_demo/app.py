import streamlit as st

# Khai báo các page lớn (module chính)
pricing_page = st.Page(
    "pages/pricing.py",
    title="Pricing",
    icon="💲",
    default=True,  # mở app lần đầu -> vào Pricing
)

shipment_page = st.Page(
    "pages/shipment.py",
    title="Shipment",
    icon="🚢",
)

crm_page = st.Page(
    "pages/crm.py",
    title="CRM",
    icon="👥",
)

# Tập hợp lại thành list pages
pages = [pricing_page, shipment_page, crm_page]

# Router chính
# position="hidden" vì mình tự vẽ menu ngang, không dùng menu mặc định
pg = st.navigation(pages=pages, position="hidden")

# Cấu hình chung app
st.set_page_config(
    page_title="Internal Tools Layout Demo",
    layout="wide",
    initial_sidebar_state="collapsed",  # sidebar mặc định thu gọn
)

# CHẠY PAGE ĐANG ĐƯỢC CHỌN
pg.run()
