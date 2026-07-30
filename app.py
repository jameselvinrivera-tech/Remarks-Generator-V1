"""
app.py

Main application.
"""

import streamlit as st

from config import (
    APP_NAME,
    APP_VERSION,
    PAGE_TITLE,
    PAGE_ICON,
    LAYOUT,
    SIDEBAR_STATE,
)

from components.form import render_form
from components.preview import render_preview
from PIL import Image

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title=PAGE_TITLE,
    page_icon=PAGE_ICON,
    layout=LAYOUT,
    initial_sidebar_state=SIDEBAR_STATE,
)

# ==========================================
# SESSION STATE
# ==========================================

if "generated" not in st.session_state:
    st.session_state.generated = ""

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown(
    """
<style>

.block-container{
    padding-top:1.5rem;
    padding-bottom:2rem;
}

div[data-testid="stTextArea"] textarea{
    font-size:14px;
}

</style>
""",
    unsafe_allow_html=True,
)

# ==========================================
# HEADER
# ==========================================
logo = Image.open("assets/logo.jpg")

col1, col2 = st.columns([1, 15])

with col1:
    st.image(logo, width=100)

with col2:
    st.markdown(f"""
    <h1 style="
        margin-bottom:0px;
        font-size:46px;
        font-weight:800;
    ">
    {APP_NAME}
    </h1>

    <p style="
        margin-top:-8px;
        color:gray;
        font-size:15px;
    ">
    Version {APP_VERSION}
    </p>
    """, unsafe_allow_html=True)
# ==========================================
# LAYOUT
# ==========================================

left, right = st.columns([1, 1], gap="large")

with left:
    render_form()

with right:
    render_preview()
