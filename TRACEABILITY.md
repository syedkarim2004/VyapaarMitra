# Source snapshot · 30 December 2026

The IDs are local references. Dates describe the underlying provisions or portal applicability, not a guarantee of current law. Verify amendment history before changing rules.

| ID | Fact | Official reference | Applies from | Checklist rationale | Example test |
|---|---|---|---|---|---|
| R1 | status | [S.O. 2119(E) paragraph 6(7)](https://www.udyamregistration.gov.in/docs/261838_220191.pdf) | [2020-07-01](https://www.udyamregistration.gov.in/docs/261838_220191.pdf) | An enterprise can add activities to one registration. Check that the older record belongs to this enterprise. | test_conflict |
| R2 | status | [S.O. 2119(E) paragraph 7(1), 7(4)](https://www.udyamregistration.gov.in/docs/261838_220191.pdf) | [2020-07-01](https://www.udyamregistration.gov.in/docs/261838_220191.pdf) | Prior EM-II, UAM or other Ministry registrations require checking the re-registration route. | test_legacy |
| R3 | status | [S.O. 2119(E) paragraph 2(1)](https://www.udyamregistration.gov.in/docs/261838_220191.pdf) | [2020-07-01](https://www.udyamregistration.gov.in/docs/261838_220191.pdf) | The registration uses self-declaration without uploading documentary proof. | test_new |
| A | aadhaar | [S.O. 2119(E) paragraph 6(3), 6(4), 9(3)](https://www.udyamregistration.gov.in/docs/261838_220191.pdf) | [2020-07-01](https://www.udyamregistration.gov.in/docs/261838_220191.pdf) | Check the proprietor’s Aadhaar availability. An applicant without Aadhaar can seek single-window assistance. | test_aadhaar |
| P | pan | [S.O. 1055(E) paragraph (ii), inserting 6(9)](https://udyamregistration.gov.in/docs/225669.pdf#page=2) | [2021-04-01](https://udyamregistration.gov.in/) | Check PAN availability. A qualifying unregistered proprietorship may use the proprietor’s PAN. | test_missing |
| G | gst, gstin | [S.O. 1055(E) paragraph (i), inserting 5(4)](https://udyamregistration.gov.in/docs/225669.pdf#page=2) | [2021-04-01](https://udyamregistration.gov.in/) | GSTIN exemptions depend on the CGST Act. This demo asks for applicability and does not decide exemption. | test_required_gstin |

The 2021 amendment was issued on 5 March. The portal specifies 1 April 2021 for PAN and applicable GSTIN. Conflicts, unknowns, draft pauses and referrals are local safeguards. No official source is claimed to mandate this software workflow. See engine.py, test_evidence.py and test_engine.py.
