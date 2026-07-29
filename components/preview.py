"""
preview.py

Displays generated remarks preview.
"""

import streamlit as st

from generator.builder import generate
from utils.helpers import collect_form_data
from utils.validation import validate_form
from components.clipboard import copy_button


def render_preview():

    st.subheader("📄 Generated Remarks")

    # Collect all form data
    data = collect_form_data()

    # Validate required fields
    errors = validate_form(data)

    # Generate remarks
    remarks = generate(data)

    st.session_state.generated = remarks

    # Show generated remarks
    st.text_area(
        "Generated Remarks",
        value=remarks,
        height=140,
        disabled=True
    )

    st.caption(f"Characters: {len(remarks):,}")

    st.write("")

    # Stop here if validation fails
    if errors:

        st.error(
            "Please complete the following required field(s):\n\n• "
            + "\n• ".join(errors)
        )

        st.button(
            "📋 Copy Remarks",
            disabled=True,
            use_container_width=True
        )

        return

    # Everything is valid
    st.success("✅ Remarks ready to copy.")

    copy_button(remarks)