"""
validation.py

Form validation for the Remarks Generator.
"""


def validate_form(data):
    """
    Returns a list of missing required fields.
    If the list is empty, the form is valid.
    """

    errors = []

    def is_selected(value):
        """
        Returns True if the user selected a valid option.
        """

        if value is None:
            return False

        value = str(value).strip()

        if value == "":
            return False

        # Placeholder option
        if value.startswith("-- Select"):
            return False

        return True

    def has_text(value):
        """
        Returns True if textbox contains text.
        """

        if value is None:
            return False

        return str(value).strip() != ""

    # =====================================================
    # REQUIRED FOR EVERYONE
    # =====================================================

    if not is_selected(data.get("repo_type")):
        errors.append("REPO AI or Endorsed")

    if not is_selected(data.get("ptp_payment")):
        errors.append("PTP / Payment")

    if not is_selected(data.get("reason_for_delinquency")):
        errors.append("Reason for Delinquency")

    if not is_selected(data.get("informant")):
        errors.append("Informant")

    if not is_selected(data.get("identifier")):
        errors.append("Identifier")

    if not is_selected(data.get("attribute")):
        errors.append("Attribute")

    if not has_text(data.get("remarks")):
        errors.append("Agent Remarks")

    # =====================================================
    # ENDORSED ONLY
    # =====================================================

    if data.get("repo_type") == "Endorsed":

        if not is_selected(data.get("client_type")):
            errors.append("Type of Client")

    # =====================================================
    # REPO AI ONLY
    # =====================================================

    if data.get("repo_type") == "REPO AI":

        if not has_text(data.get("scanned_address")):
            errors.append("Scanned Address")

        if not is_selected(data.get("mode_of_payment")):
            errors.append("Mode of Payment")

        if not is_selected(data.get("negotiation_type")):
            errors.append("Negotiation Type")

    # =====================================================
    # PTP = YES
    # =====================================================

    if data.get("ptp_payment") == "Yes":

        if not is_selected(data.get("mode_of_payment")):
            errors.append("Mode of Payment")

        if not is_selected(data.get("negotiation_type")):
            errors.append("Negotiation Type")

    # Remove duplicates while preserving order
    errors = list(dict.fromkeys(errors))

    return errors