"""
app.py

Main application entry point.
"""

import streamlit as st

from config import (
    APP_NAME,
    APP_VERSION,
    PAGE_TITLE,
    PAGE_ICON,
    LAYOUT
)

from utils.helpers import (
    initialize_session,
    reset_form
)

from components.form import render_form

from components.preview import render_preview


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title=PAGE_TITLE,
    page_icon=PAGE_ICON,
    layout=LAYOUT
)


# =====================================================
# INITIALIZE SESSION
# =====================================================

initialize_session()


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown(
    """
    <style>

    .block-container {

        padding-top:1.5rem;

        padding-bottom:1rem;

    }


    h1 {

        font-size:32px;

    }


    .stButton button {

        width:100%;

        border-radius:10px;

        height:42px;

        font-weight:600;

    }


    div[data-testid="stMetric"] {

        border-radius:12px;

    }


    </style>
    """,
    unsafe_allow_html=True
)



# =====================================================
# HEADER
# =====================================================

st.title(f"📝 {APP_NAME}")

st.caption(
    f"Version {APP_VERSION}"
)

st.divider()



# =====================================================
# MAIN LAYOUT
# =====================================================

left, right = st.columns(
    [1, 1]
)


# =====================================================
# FORM AREA
# =====================================================

with left:

    render_form()



# =====================================================
# PREVIEW AREA
# =====================================================

with right:

    render_preview()



# =====================================================
# FOOTER BUTTONS
# =====================================================

st.divider()


col1, col2, col3 = st.columns(
    [1,1,1]
)


with col1:

    if st.button(
        "🗑 Clear Form"
    ):

        reset_form()

        st.rerun()



with col2:

    st.empty()



with col3:

    st.caption(
        "Built with Streamlit"
    )