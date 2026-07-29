"""
helpers.py

Common helper functions used by the Remarks Generator.
"""

import streamlit as st

from config import DEFAULTS


# =====================================================
# SESSION STATE
# =====================================================

def initialize_session():

    """
    Initialize Streamlit session variables.
    """

    for key, value in DEFAULTS.items():

        if key not in st.session_state:

            st.session_state[key] = value



# =====================================================
# RESET FORM
# =====================================================

def reset_form():

    """
    Reset all fields back to default values.
    """

    for key, value in DEFAULTS.items():

        st.session_state[key] = value



# =====================================================
# CONDITIONAL LOGIC
# =====================================================

def is_repo_ai():

    return (
        st.session_state.get("repo_type")
        == "REPO AI"
    )


def is_endorsed():

    return (
        st.session_state.get("repo_type")
        == "Endorsed"
    )


def has_ptp():

    return (
        st.session_state.get("ptp_payment")
        == "Yes"
    )


def needs_scanned_address():

    """
    Scanned Address only appears
    for REPO AI.
    """

    return is_repo_ai()



def needs_informant_name():

    """
    Informant Name is not required
    when CLIENT is selected.
    """

    return (
        st.session_state.get("informant")
        in [
            "COMAKER",
            "THIRD PARTY"
        ]
    )



def needs_payment_details():

    """
    Negotiation Type and MOP
    only appear when PTP/Payment
    is Yes.
    """

    return has_ptp()



# =====================================================
# VALIDATION
# =====================================================

def validate():

    """
    Checks required fields.
    Returns a list of errors.
    """

    errors = []


    if not st.session_state.remarks.strip():

        errors.append(
            "Remarks cannot be empty."
        )


    if needs_scanned_address():

        if not st.session_state.scanned_address.strip():

            errors.append(
                "Scanned Address is required for REPO AI."
            )


    if needs_informant_name():

        if not st.session_state.informant_name.strip():

            errors.append(
                "Informant Name is required."
            )


    return errors



# =====================================================
# DATA PREPARATION
# =====================================================

def collect_form_data():

    """
    Converts Streamlit session state
    into dictionary format for generator.
    """

    return {

        "repo_type":
            st.session_state.repo_type,

        "ptp_payment":
            st.session_state.ptp_payment,

        "reason_for_delinquency":
            st.session_state.reason_for_delinquency,

        "informant":
            st.session_state.informant,

        "informant_name":
            st.session_state.informant_name,

        "identifier":
            st.session_state.identifier,

        "client_type":
            st.session_state.client_type,

        "attribute":
            st.session_state.attribute,

        "remarks":
            st.session_state.remarks,

        "scanned_address":
            st.session_state.scanned_address,

        "mode_of_payment":
            st.session_state.mode_of_payment,

        "negotiation_type":
            st.session_state.negotiation_type
    }



# =====================================================
# TEXT HELPERS
# =====================================================

def character_count(text):

    return len(text)



def clean_text(text):

    if text is None:

        return ""

    return str(text).strip()
    
def needs_client_type():

    return (
        st.session_state.get("repo_type")
        != "REPO AI"
    )