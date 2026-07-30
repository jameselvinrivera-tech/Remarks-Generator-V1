"""
form.py

Main input form.
"""

import streamlit as st

from config import OPTIONS


def render_form():

    st.subheader("📝 Remarks Information")

    # ==========================================
    # REPO TYPE
    # ==========================================

    st.selectbox(
        "REPO AI or Endorsed *",
        OPTIONS["repo_type"],
        key="repo_type",
    )

    # ==========================================
    # PTP
    # ==========================================

    st.selectbox(
        "Is this PTP / Payment? *",
        OPTIONS["ptp_payment"],
        key="ptp_payment",
    )

    # ==========================================
    # RFD
    # ==========================================

    st.selectbox(
        "Reason for Delinquency *",
        OPTIONS["reason_for_delinquency"],
        key="reason_for_delinquency",
    )

    # ==========================================
    # REPO AI ONLY
    # ==========================================

    if st.session_state.repo_type == "REPO AI":

        st.text_input(
            "Scanned Address *",
            key="scanned_address",
            placeholder="Enter scanned address..."
        )

    # ==========================================
    # INFORMANT
    # ==========================================

    st.selectbox(
        "Informant *",
        OPTIONS["informant"],
        key="informant",
    )

    if st.session_state.repo_type != "REPO AI":

        st.text_input(
            "Informant Name",
            key="informant_name",
            placeholder="Optional"
        )

    # ==========================================
    # IDENTIFIER
    # ==========================================

    st.selectbox(
        "Identifier *",
        OPTIONS["identifier"],
        key="identifier",
    )

    # ==========================================
    # CLIENT TYPE
    # ==========================================

    if st.session_state.repo_type != "REPO AI":

        st.selectbox(
            "Type of Client *",
            OPTIONS["client_type"],
            key="client_type",
        )

    # ==========================================
    # REPO AI OR PTP
    # ==========================================

    if (
        st.session_state.repo_type == "REPO AI"
        or st.session_state.ptp_payment == "Yes"
    ):

        st.selectbox(
            "Mode of Payment *",
            OPTIONS["mode_of_payment"],
            key="mode_of_payment",
        )

        st.selectbox(
            "Negotiation Type *",
            OPTIONS["negotiation_type"],
            key="negotiation_type",
        )

    # ==========================================
    # ATTRIBUTE
    # ==========================================

    st.selectbox(
        "Attribute *",
        OPTIONS["attribute"],
        key="attribute",
    )

    # ==========================================
    # REMARKS
    # ==========================================

    st.text_area(
        "Agent Remarks *",
        key="remarks",
        height=120,
        placeholder="Type remarks here..."
    )