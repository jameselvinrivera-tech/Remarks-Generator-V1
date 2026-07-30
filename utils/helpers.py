"""
helpers.py

Helper functions for the Remarks Generator.
"""

import streamlit as st

from config import DEFAULTS


def initialize_session_state():
    """
    Initialize Streamlit session state with default values.
    """

    for key, value in DEFAULTS.items():
        if key not in st.session_state:
            st.session_state[key] = value

    if "generated" not in st.session_state:
        st.session_state.generated = ""


def collect_form_data():
    """
    Collect all form values from session state.
    """

    return {

        "repo_type": st.session_state.get("repo_type", ""),

        "ptp_payment": st.session_state.get("ptp_payment", ""),

        "reason_for_delinquency": st.session_state.get(
            "reason_for_delinquency", ""
        ),

        "scanned_address": st.session_state.get(
            "scanned_address", ""
        ),

        "informant": st.session_state.get(
            "informant", ""
        ),

        "informant_name": st.session_state.get(
            "informant_name", ""
        ),

        "identifier": st.session_state.get(
            "identifier", ""
        ),

        "client_type": st.session_state.get(
            "client_type", ""
        ),

        "mode_of_payment": st.session_state.get(
            "mode_of_payment", ""
        ),

        "negotiation_type": st.session_state.get(
            "negotiation_type", ""
        ),

        "attribute": st.session_state.get(
            "attribute", ""
        ),

        "remarks": st.session_state.get(
            "remarks", ""
        ),
    }


def clear_form():
    """
    Reset the form to default values.
    """

    for key, value in DEFAULTS.items():
        st.session_state[key] = value

    st.session_state.generated = ""