"""
builder.py

Core remarks generation engine.
"""

from typing import Dict


def clean(value):
    """Clean empty values."""

    if value is None:
        return ""

    value = str(value).strip()

    if value.lower() == "none":
        return ""

    return value


class RemarksBuilder:

    def __init__(self, data: Dict):
        self.data = data
        self.parts = []

    def add(self, label, value):
        value = clean(value)

        if value:
            self.parts.append(f"{label}: {value}")

    def build(self):

        repo = clean(self.data.get("repo_type"))

        # Convert new lines to spaces
        remarks = str(self.data.get("remarks", "")).strip()
        remarks = " ".join(
            line.strip()
            for line in remarks.splitlines()
            if line.strip()
        )

        scanned = clean(self.data.get("scanned_address"))
        rfd = clean(self.data.get("reason_for_delinquency"))
        informant = clean(self.data.get("informant"))
        informant_name = clean(self.data.get("informant_name"))
        identifier = clean(self.data.get("identifier"))
        client_type = clean(self.data.get("client_type"))
        ptp = clean(self.data.get("ptp_payment"))
        nego = clean(self.data.get("negotiation_type"))
        mop = clean(self.data.get("mode_of_payment"))
        attribute = clean(self.data.get("attribute"))

        # =====================================
        # REPO AI
        # =====================================

        if repo == "REPO AI":

            if remarks:
                self.parts.append(
                    f"REMARKS: REPO AI Special Handling {remarks}"
                )
            else:
                self.parts.append(
                    "REMARKS: REPO AI Special Handling"
                )

            self.add("Scanned At", scanned)

        # =====================================
        # ENDORSED
        # =====================================

        else:

            if remarks:
                self.parts.append(
                    f"REMARKS: {remarks}"
                )

        # =====================================
        # COMMON
        # =====================================

        self.add("RFD", rfd)
        self.add("Informant", informant)

        # =====================================
        # ENDORSED ONLY
        # =====================================

        if repo != "REPO AI":

            self.add("Informant Name", informant_name)
            self.add("Type of Client", client_type)
            self.add("With PTP", ptp)

        # =====================================
        # PAYMENT
        # =====================================

        if ptp == "Yes":

            self.add("ECA Nego", nego)
            self.add("MOP", mop)

        # =====================================
        # FOOTER
        # =====================================

        self.add("Identifier", identifier)

        if attribute:
            self.parts.append(attribute)

        return ", ".join(self.parts)


def generate(data):
    return RemarksBuilder(data).build()