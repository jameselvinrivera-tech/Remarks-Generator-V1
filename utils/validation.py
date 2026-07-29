"""
validation.py

Form validation.
"""


def validate_form(data):

    errors = []

    def blank(value):

        if value is None:
            return True

        value = str(value).strip()

        return value == "" or value.lower() == "none"

    # ============================
    # Required for ALL
    # ============================

    if blank(data.get("repo_type")):
        errors.append("REPO AI or Endorsed")

    if blank(data.get("ptp_payment")):
        errors.append("PTP / Payment")

    if blank(data.get("reason_for_delinquency")):
        errors.append("Reason for Delinquency")

    if blank(data.get("informant")):
        errors.append("Informant")

    if blank(data.get("identifier")):
        errors.append("Identifier")

    if blank(data.get("attribute")):
        errors.append("Attribute")

    if blank(data.get("remarks")):
        errors.append("Agent Remarks")

    # ============================
    # ENDORSED ONLY
    # ============================

    if data.get("repo_type") != "REPO AI":

        if blank(data.get("client_type")):
            errors.append("Type of Client")

    # ============================
    # REPO AI ONLY
    # ============================

    if data.get("repo_type") == "REPO AI":

        if blank(data.get("scanned_address")):
            errors.append("Scanned Address")

        if blank(data.get("mode_of_payment")):
            errors.append("Mode of Payment")

        if blank(data.get("negotiation_type")):
            errors.append("Negotiation Type")

    # ============================
    # PTP = YES
    # ============================

    if data.get("ptp_payment") == "Yes":

        if blank(data.get("mode_of_payment")):
            errors.append("Mode of Payment")

        if blank(data.get("negotiation_type")):
            errors.append("Negotiation Type")

    # Remove duplicates
    return list(dict.fromkeys(errors))