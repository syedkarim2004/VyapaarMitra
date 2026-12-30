"""Reviewed source snapshot for the fictional sole-proprietor case."""
BASE = "https://www.udyamregistration.gov.in/docs/261838_220191.pdf"
AMEND = "https://udyamregistration.gov.in/docs/225669.pdf#page=2"
PORTAL = "https://udyamregistration.gov.in/"
REVIEWED = "2026-12-30"


def citation(clause, reason, fact, test, amended=False):
    return dict(notification="S.O. 1055(E)" if amended else "S.O. 2119(E)",
                clause=clause, url=AMEND if amended else BASE,
                effective="2021-04-01" if amended else "2020-07-01",
                date_basis=PORTAL if amended else BASE, reviewed=REVIEWED,
                summary=reason, field=fact, test=test)


SOURCES = {
    "R1": citation("6(7)", "An enterprise can add activities to one registration. "
                   "Check that the older record belongs to this enterprise.",
                   "status", "test_conflict"),
    "R2": citation("7(1), 7(4)", "Prior EM-II, UAM or other Ministry registrations "
                   "require checking the re-registration route.", "status", "test_legacy"),
    "R3": citation("2(1)", "The registration uses self-declaration without "
                   "uploading documentary proof.", "status", "test_new"),
    "A": citation("6(3), 6(4), 9(3)", "Check the proprietor’s Aadhaar availability. "
                  "An applicant without Aadhaar can seek single-window assistance.",
                  "aadhaar", "test_aadhaar"),
    "P": citation("(ii), inserting 6(9)", "Check PAN availability. A qualifying "
                  "unregistered proprietorship may use the proprietor’s PAN.",
                  "pan", "test_missing", True),
    "G": citation("(i), inserting 5(4)", "GSTIN exemptions depend on the CGST Act. "
                  "This demo asks for applicability and does not decide exemption.",
                  "gst, gstin", "test_required_gstin", True),
}
