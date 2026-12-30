"""Practice checklist. Decisions are local safeguards, not official determinations."""
from sources import PORTAL as SOURCE, SOURCES

FIELDS = {
    "status": ("Registration history", ["New", "Existing Udyam", "Legacy", "Conflicting"]),
    "aadhaar": ("Aadhaar available", ["Yes", "No"]),
    "pan": ("PAN available", ["Yes", "No"]),
    "gst": ("GSTIN required for this business", ["Yes", "No"]),
    "gstin": ("GSTIN available", ["Yes", "No"]),
}


def assess(profile):
    # Keep unknown facts unknown. Never guess a regulatory requirement.
    facts = {key: profile.get(key) if profile.get(key) in choices else "Unknown"
             for key, (_, choices) in FIELDS.items()}
    records = profile.get("records", [])
    if not isinstance(records, list) or len(records) > 3 or any(
            value not in ("New", "Existing Udyam", "Legacy") for value in records):
        raise ValueError("Invalid sample histories")
    owner = facts["status"]
    if len(set(records)) > 1 or (records and owner not in ("Unknown", records[0])):
        facts["status"] = "Conflicting"
    history = facts["status"]
    rows = []
    questions = []

    def check(label, state, source):
        rows.append(dict(item=label, state=state, source=source))

    if history == "Existing Udyam":
        route = "Review existing registration"
        check("Second Udyam registration", "Not applicable", "R1")
        questions.append("Which activity needs updating on the existing record?")
    elif history == "Conflicting":
        route = "Resolve conflicting records"
        questions.append("Ask a reviewer to reconcile the two registration histories.")
        check("Prior registration", "Unresolved", "R1")
    elif history == "Unknown":
        route = "Confirm history first"
        questions.append("Is this a new business, an existing Udyam holder or a legacy registration?")
        check("Prior registration", "Unresolved", "R1")
    else:
        route = "New registration" if history == "New" else "Legacy re-registration"
        check(route, "Applicable", "R1" if history == "New" else "R2")
        check("Document uploads to portal", "Not applicable", "R3")
        required = ["aadhaar", "pan"]
        check("GSTIN applicability", "Applicable" if facts["gst"] == "Yes" else
              "Not applicable" if facts["gst"] == "No" and facts["gstin"] != "Yes"
              else "Conditional", "G")
        if facts["gst"] == "Yes":
            required.append("gstin")
        elif facts["gst"] != "No" or facts["gstin"] == "Yes":
            questions.append("Have a reviewer confirm GST applicability and any existing GSTIN.")
        for field in required:
            name = FIELDS[field][0].split()[0]
            value = facts[field]
            check(name, {"Yes": "Reported present", "No": "Missing", "Unknown": "Unresolved"}[value],
                  {"aadhaar": "A", "pan": "P", "gstin": "G"}[field])
            if value != "Yes":
                questions.append(f"Can the owner confirm {name} availability without sharing its number?")

    if history in ("Conflicting", "Existing Udyam") or any("reviewer" in q for q in questions):
        action = "Mock referral"
    elif questions:
        action = "Needs clarification"
    else:
        action = "Mock application summary"
    if any(row["source"] not in SOURCES for row in rows):
        raise ValueError("Unmapped checklist rule")
    return dict(reportedHistory=owner, sampleHistories=records,
                business="Barauni Bakery · fictional sole proprietor", route=route,
                action=action, facts=facts, checklist=rows, questions=questions,
                evidence={r["source"]: SOURCES[r["source"]] for r in rows},
                source=SOURCE, notice="Practice only. Self-reported inputs. No approval or filing.")
