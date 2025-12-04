import streamlit as st

def top_menu(active: str):
    """
    Thanh menu ngang cấp 1 (trên cùng).
    active: 'pricing' | 'shipment' | 'crm'
    """

    st.markdown(
        """
        <style>
        .top-menu a {
            text-decoration: none !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    cols = st.columns(3)

    with cols[0]:
        st.page_link(
            "pages/pricing.py",
            label="💲 Pricing" if active == "pricing" else "Pricing",
        )

    with cols[1]:
        st.page_link(
            "pages/shipment.py",
            label="🚢 Shipment" if active == "shipment" else "Shipment",
        )

    with cols[2]:
        st.page_link(
            "pages/crm.py",
            label="👥 CRM" if active == "crm" else "CRM",
        )

    st.markdown("---")
