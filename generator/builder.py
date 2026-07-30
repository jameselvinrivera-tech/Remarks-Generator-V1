"""
builder.py

Builds the final remarks string.
"""


def clean(value):
    """Return a clean string."""

    if value is None:
        return ""

    value = str(value).strip()

    if value.startswith("-- Select"):
        return ""

    return value


class RemarksBuilder:

    def __init__(self, data):

        self.data = data

    def build(self):

        repo = clean(self.data.get("repo_type"))
        ptp = clean(self.data.get("ptp_payment"))
        rfd = clean(self.data.get("reason_for_delinquency"))
        remarks = clean(self.data.get("remarks"))
        scanned = clean(self.data.get("scanned_address"))
        informant = clean(self.data.get("informant"))
        informant_name = clean(self.data.get("informant_name"))
        identifier = clean(self.data.get("identifier"))
        client_type = clean(self.data.get("client_type"))
        nego = clean(self.data.get("negotiation_type"))
        mop = clean(self.data.get("mode_of_payment"))
        attribute = clean(self.data.get("attribute"))

        # Convert any line breaks in remarks into spaces
        remarks = " ".join(
            line.strip()
            for line in remarks.splitlines()
            if line.strip()
        )

        parts = []

        # ==================================================
        # REPO AI
        # ==================================================

        if repo == "REPO AI":

            parts.append(
                f"REMARKS: REPO AI Special Handling {remarks}"
            )

            if scanned:
                parts.append(f"Scanned At: {scanned}")

            if rfd:
                parts.append(f"RFD: {rfd}")

            if informant:
                parts.append(f"Informant: {informant}")

            if nego:
                parts.append(f"ECA Nego: {nego}")

            if mop:
                parts.append(f"MOP: {mop}")

            if identifier:
                parts.append(f"Identifier: {identifier}")

        # ==================================================
        # ENDORSED
        # ==================================================

        else:

            parts.append(f"REMARKS: {remarks}")

            if rfd:
                parts.append(f"RFD: {rfd}")

            if informant:
                parts.append(f"Informant: {informant}")

            if informant_name:
                parts.append(f"Informant Name: {informant_name}")

            if client_type:
                parts.append(f"Type of Client: {client_type}")

            parts.append(f"With PTP: {ptp}")

            if nego:
                parts.append(f"ECA Nego: {nego}")

            if mop:
                parts.append(f"MOP: {mop}")

            if identifier:
                parts.append(f"Identifier: {identifier}")

        # ==================================================
        # ATTRIBUTE
        # ==================================================

        if attribute:
            parts.append(attribute)

        # Remove blanks

        parts = [p for p in parts if p.strip()]

        return ", ".join(parts)


def generate(data):
    return RemarksBuilder(data).build()