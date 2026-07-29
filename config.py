"""
config.py

Global configuration for the Remarks Generator application.
"""

from pathlib import Path
import json
import streamlit as st


# ======================================================
# APPLICATION INFORMATION
# ======================================================

APP_NAME = "Remarks Generator"

APP_VERSION = "1.0.0"

PAGE_TITLE = "Remarks Generator"

PAGE_ICON = "📝"

LAYOUT = "wide"


# ======================================================
# DIRECTORY PATHS
# ======================================================

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"

ASSETS_DIR = BASE_DIR / "assets"

OPTIONS_FILE = DATA_DIR / "options.json"


# ======================================================
# LOAD OPTIONS JSON
# ======================================================

@st.cache_data(show_spinner=False)
def load_options():

    """
    Loads dropdown values from options.json
    """

    if not OPTIONS_FILE.exists():

        raise FileNotFoundError(
            f"Missing options file: {OPTIONS_FILE}"
        )

    with open(
        OPTIONS_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


OPTIONS = load_options()


# ======================================================
# DEFAULT SESSION VALUES
# ======================================================

DEFAULTS = {

    "repo_type": "Endorsed",

    "ptp_payment": "No",

    "reason_for_delinquency": "None",

    "informant": "CLIENT",

    "informant_name": "",

    "identifier": "POS PRI",

    "client_type": "None",

    "attribute": "[INB]",

    "remarks": "",

    "scanned_address": "",

    "mode_of_payment": "ADA",

    "negotiation_type": "PTP",

    "generated": ""

}


# ======================================================
# UI SETTINGS
# ======================================================

TEXTAREA_HEIGHT = 180

PREVIEW_HEIGHT = 300

MAX_REMARK_LENGTH = 5000


# ======================================================
# COLORS
# ======================================================

PRIMARY = "#0F62FE"

SUCCESS = "#198754"

WARNING = "#FF9800"

ERROR = "#DC3545"

BACKGROUND = "#F8F9FA"


# ======================================================
# LABELS
# ======================================================

COPY_BUTTON_TEXT = "📋 Copy Remarks"

CLEAR_BUTTON_TEXT = "🗑 Clear Form"


# ======================================================
# HELPER FUNCTIONS
# ======================================================

def get_options(category):

    """
    Returns dropdown values from options.json.

    Example:
        get_options("informant")
    """

    return OPTIONS.get(category, [])