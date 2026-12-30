"""Practice rules only. Source numbers correspond to 'Must Follow' on the portal."""
SOURCE = "https://udyamregistration.gov.in/"
RULES = {
    "R1": "One Udyam registration per enterprise. Activities can be added to it.",
    "R2": "EM-II, UAM or other prior Ministry registrations require re-registration.",
    "R3": "The portal describes online self-declaration without document uploads.",
    "R4": "Check Aadhaar and PAN availability. GSTIN depends on GST applicability.",
}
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
        check("Prior registration", "Unresolved", "R2")
    else:
        route = "New registration" if history == "New" else "Legacy re-registration"
        check(route, "Applicable", "R1" if history == "New" else "R2")
        check("Document uploads to portal", "Not applicable", "R3")
        required = ["aadhaar", "pan"]
        if facts["gst"] == "Yes":
            required.append("gstin")
        elif facts["gst"] == "No" and facts["gstin"] != "Yes":
            check("GSTIN for this scenario", "Not applicable", "R4")
        else:
            check("GSTIN applicability", "Conditional", "R4")
            questions.append("Have a reviewer confirm GST applicability and any existing GSTIN.")
        for field in required:
            name = FIELDS[field][0].split()[0]
            value = facts[field]
            check(name, {"Yes": "Reported present", "No": "Missing", "Unknown": "Unresolved"}[value], "R4")
            if value != "Yes":
                questions.append(f"Can the owner confirm {name} availability without sharing its number?")

    if history in ("Conflicting", "Existing Udyam") or any("reviewer" in q for q in questions):
        action = "Mock referral"
    elif questions:
        action = "Needs clarification"
    else:
        action = "Mock application summary"
    return dict(business="Barauni Bakery · fictional sole proprietor", route=route,
                action=action, facts=facts, checklist=rows, questions=questions,
                evidence={r["source"]: RULES[r["source"]] for r in rows},
                source=SOURCE, notice="Practice only. Self-reported inputs. No approval or filing.")
