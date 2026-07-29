"""
clipboard.py

Simple clipboard component for Streamlit.
Uses the built-in copy icon from st.code().
"""

import streamlit as st


def copy_button(text, disabled=False):

    if disabled:

        st.code(
            "Complete all required fields to enable copying.",
            language=None
        )

        st.caption(
            "Copy is disabled until all required fields are completed."
        )

    else:

        st.code(
            text,
            language=None
        )

        st.caption(
            "Click the copy icon (📋) in the upper-right corner of the box above."
        )