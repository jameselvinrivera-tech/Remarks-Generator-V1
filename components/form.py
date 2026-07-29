"""
form.py

Contains the Remarks Generator input form.
Handles:
- REPO AI / Endorsed logic
- PTP Payment logic
- Conditional fields
- User inputs
"""

import streamlit as st

from config import OPTIONS

from utils.helpers import (
    needs_scanned_address,
    needs_informant_name,
    needs_payment_details,
    needs_client_type
)


def render_form():

    """
    Renders the complete remarks form.
    """

    st.subheader("📝 Remarks Information")


    # ==========================================
    # REPO TYPE
    # ==========================================

    st.radio(
        "REPO AI or Endorsed",
        OPTIONS["repo_type"],
        key="repo_type",
        horizontal=True
    )


    # ==========================================
    # PTP PAYMENT
    # ==========================================

    st.radio(
        "Is this PTP / Payment?",
        OPTIONS["ptp_payment"],
        key="ptp_payment",
        horizontal=True
    )


    # ==========================================
    # REASON
    # ==========================================

    st.selectbox(
        "Reason for Delinquency",
        OPTIONS["reason_for_delinquency"],
        key="reason_for_delinquency"
    )


    # ==========================================
    # INFORMANT
    # ==========================================

    st.selectbox(
        "Informant",
        OPTIONS["informant"],
        key="informant"
    )


    # Show only if COMAKER / THIRD PARTY

    if needs_informant_name():

        st.text_input(
            "Informant Name",
            key="informant_name",
            placeholder="Enter informant name"
        )


    # ==========================================
    # IDENTIFIER
    # ==========================================

    st.selectbox(
        "Identifier",
        OPTIONS["identifier"],
        key="identifier"
    )


    # ==========================================
    # CLIENT TYPE
    # ==========================================

    if needs_client_type():

        st.selectbox(
            "Type of Client",
            OPTIONS["client_type"],
            key="client_type"
        )


    # ==========================================
    # ATTRIBUTE
    # ==========================================

    st.selectbox(
        "Attribute",
        OPTIONS["attribute"],
        key="attribute"
    )


    # ==========================================
    # REPO AI ONLY
    # ==========================================

    if needs_scanned_address():

        st.text_area(
            "Scanned Address",
            key="scanned_address",
            placeholder="Enter scanned address",
            height=100
        )


    # ==========================================
    # PAYMENT DETAILS
    # ==========================================

    if needs_payment_details():

        st.markdown("### 💰 Payment Details")

        col1, col2 = st.columns(2)

        with col1:

            st.selectbox(
                "Negotiation Type",
                OPTIONS["negotiation_type"],
                key="negotiation_type"
            )


        with col2:

            st.selectbox(
                "Mode of Payment",
                OPTIONS["mode_of_payment"],
                key="mode_of_payment"
            )


    # ==========================================
    # REMARKS
    # ==========================================

    # ==========================================
    # REMARKS
    # ==========================================

    st.markdown("### 📝 Agent Remarks")

    st.text_area(
        "Agent Remarks",
        key="remarks",
        placeholder="Type your remarks here...\n\nPress Enter to create a new line.",
        height=120
    )

    return True