"""
preview.py

Displays the generated remarks preview.
"""

import streamlit as st

from generator.builder import generate
from utils.helpers import collect_form_data
from utils.validation import validate_form
from components.clipboard import copy_button


def render_preview():

    st.subheader("📄 Generated Remarks")

    data = collect_form_data()

    errors = validate_form(data)

    # ======================================================
    # FORM HAS ERRORS
    # ======================================================

    if errors:

        st.markdown(
            f"""
            <div style="
                background-color: rgba(220,53,69,0.12);
                border-left:5px solid #dc3545;
                padding:14px 16px;
                border-radius:8px;
                margin-bottom:15px;
            ">

            <div style="
                font-size:16px;
                font-weight:700;
                color:#ff6b6b;
                margin-bottom:8px;
            ">
            ⚠ Missing Required Fields
            </div>

            <div style="
                font-size:14px;
                line-height:1.55;
            ">
            {"<br>".join(f"• {field}" for field in errors)}
            </div>

            </div>
            """,
            unsafe_allow_html=True,
        )

        st.text_area(
            "Generated Remarks",
            value="",
            placeholder="Generated remarks will appear here...",
            height=170,
            disabled=True,
        )

        st.caption("Characters: 0")

        return

    # ======================================================
    # GENERATE REMARKS
    # ======================================================

    remarks = generate(data)

    st.session_state.generated = remarks

    st.success("✅ Ready to Copy")

    st.text_area(
        "Generated Remarks",
        value=remarks,
        height=120,
        disabled=True,
    )

    st.caption(f"Characters: {len(remarks):,}")

    st.write("")

    copy_button(remarks)