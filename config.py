"""
config.py

Application configuration and dropdown options.
"""

# ==========================================================
# APPLICATION
# ==========================================================

APP_NAME = "Remarks Generator"
APP_VERSION = "1.0.0"

PAGE_TITLE = "Remarks Generator"
PAGE_ICON = "📝"

LAYOUT = "wide"
SIDEBAR_STATE = "expanded"

# ==========================================================
# OPTIONS
# ==========================================================

OPTIONS = {

    "repo_type": [
        "-- Select REPO Type --",
        "REPO AI",
        "Endorsed"
    ],

    "ptp_payment": [
        "-- Select PTP / Payment --",
        "Yes",
        "No"
    ],

    "reason_for_delinquency": [

        "-- Select Reason for Delinquency --",

        "ADA related (unenrolled; late; pending)",
        "Assumed balance/Pasalo scheme/Unit pawned",
        "Business bankruptcy /closure",
        "Business slowdown (temporary problem)",
        "Calamity/Natural disasters",
        "Claiming paid (subject to TFS investigation)",
        "Client and/or Family Migration",
        "Client not around (subject for revisit at least 3x)",
        "Commission-based income (delayed commission or low sales)",
        "Convicted with criminal act",
        "Death of family member/relative",
        "Deceased client",
        "Deceived by sales agent (not amenable to the contract)",
        "Delayed remittance",
        "Delayed salary",
        "Digicars scam",
        "Due to Pandemic/Covid",
        "Forgot due date",
        "Fraud transaction (confirmed)",
        "Grab franchise problem (rejected/delayed)",
        "HPG Apprehended/recovered unit",
        "Insurance-related (with pending issue)",
        "Jobless (due to regular retirement)",
        "Jobless (lost job; laid-off)",
        "Jobless (still looking for a new job)",
        "Loan accommodation (Labas Casa)",
        "LTO Apprehended unit (colorum operation)",
        "Marital problem",
        "MCARS Pasalo",
        "Medical or health issues (borrower/co-maker)",
        "Medical or health issues (family member/relative)",
        "Misposted or unposted payment (not yet reflected in account)",
        "Moratorium related (BARO; typhoon)",
        "Moved-out (confirmed by valid informant/s)",
        "Muslim scam",
        "No Capacity to Pay (insufficient salary, insufficient business income)",
        "Paid to the dealer (indicate dealer name)",
        "Paydate and due date mis-match",
        "PDC related (ran out; lost in transit; technical)",
        "Refuse to pay",
        "Rent-Sangla",
        "Rent-Tangay",
        "Restricted or high risk area (unserviceable)",
        "Suspected/possible fraud",
        "The Ark scam",
        "Total wreck w/o Insurance",
        "Total wreck with Insurance",
        "Unknown borrower to area/neighborhood (confirmed by valid informant/s)",
        "Unknown business/company employer",
        "Unlocated address (employer or business address)",
        "Unlocated address (home address)",
        "Unregistered borrower in the barangay (confirmed by valid informant/s)",
        "Unregistered business/company/fly by night/transient business",
        "Victim of fraud/scam",
        "Others - please specify",
        "None"
    ],

    "informant": [
        "-- Select Informant --",
        "CLIENT",
        "COMAKER",
        "THIRD PARTY"
    ],

    "identifier": [
        "-- Select Identifier --",
        "POS PRI",
        "POS SEC",
        "POS TER",
        "POS NEW",
        "REFUSED TO GAVE POS ADDRESS"
    ],

    "client_type": [
        "-- Select Type of Client --",
        "Controller",
        "Analyzer",
        "Promoter",
        "Supporter"
    ],

    "attribute": [
        "-- Select Attribute --",
        "[INB]",
        "[OBD]"
    ],

    "mode_of_payment": [
        "-- Select Mode of Payment --",
        "ADA",
        "BILLS PAYMENT",
        "PDC"
    ],

    "negotiation_type": [
        "-- Select Negotiation Type --",
        "PTVS",
        "UPDATING",
        "PAYOFF",
        "PTP"
    ]

}

# ==========================================================
# DEFAULT VALUES
# ==========================================================

DEFAULTS = {

    "repo_type": OPTIONS["repo_type"][0],
    "ptp_payment": OPTIONS["ptp_payment"][0],
    "reason_for_delinquency": OPTIONS["reason_for_delinquency"][0],
    "informant": OPTIONS["informant"][0],
    "identifier": OPTIONS["identifier"][0],
    "client_type": OPTIONS["client_type"][0],
    "attribute": OPTIONS["attribute"][0],
    "mode_of_payment": OPTIONS["mode_of_payment"][0],
    "negotiation_type": OPTIONS["negotiation_type"][0],

    "remarks": "",
    "informant_name": "",
    "scanned_address": ""

}