# VyapaarMitra

A practice navigator for a fictional sole proprietor in Barauni, Bihar. The central question is whether a new bakery belongs to an already registered enterprise. This EY Techathon 7.0 Challenge III prototype does not determine legal eligibility, file applications or contact a reviewer.

## Run locally

Use Python 3.9+ from this folder. No API keys or packages are needed.

```sh
python3 app.py
```

Open http://127.0.0.1:8080 in Chrome. Use fictional facts only. File imports accept one to three JSON histories of at most 4 KiB each. Supported status values are New, Existing Udyam and Legacy. Other keys are ignored. Changing a case preset starts a fresh log.

## Reproduce the demo

1. Choose **New bakery**. The form reports available Aadhaar and PAN and assumes no GSTIN requirement.
2. Say “PAN nahi hai” using Speak, or use the separate typed transcript field. Confirm the proposed edit. The checklist asks for clarification. Try “Nahi, PAN hai” and confirm to restore the mock summary.
3. Ask “Bakery nayi hai. Naya Udyam chahiye?” The supported phrase prompts a history check. It cannot infer which enterprise owns the record.
4. Compare **sample_record.json**. Both histories are retained. A mismatch blocks the mock summary and suggests review. A sample alone cannot silently fill unknown registration history.
5. Choose **Print decision pack** to use browser printing or Save as PDF. The print layout includes facts, sources and change history. **Download case & history** exports JSON. No referral leaves the browser automatically.

Speak uses the browser speech recogniser and may require internet access. Read next step uses browser speech synthesis. Recognition and available voices vary by device. Avoid speaking or typing identifiers. Only supported statuses enter the case log. Raw transcripts are not exported. No claim is made about browser service retention.

## Evidence snapshot

Run from the repository root. The optional transcript harness needs Node 18+ and python3.

```sh
python3 -m unittest -v
python3 evaluate.py
node test_voice.js
```

| Evaluation | Observed | What it measures |
|---|---|---|
| Python unit tests | 14 passed | Rules, missing and conflicting evidence, invalid status handling |
| Scripted HTTP checks | 5 scenarios passed across 6 requests | Expected action and checklist state |
| Transcript fixtures | Original 12/18, revised 18/18 | Field/value, clarification or abstention on fixed text |
| Simulated speech events | Cancel, accept and correction passed | Page handlers with stubbed browser APIs and real Python decisions |

The baseline matcher is copied from commit 4ffd555. The same authored fixtures exercise both matchers. These are regression checks, not a held-out benchmark or a speech accuracy estimate. The UI harness does not exercise real audio, printing or a physical browser.

See [rule traceability](TRACEABILITY.md) and the [pilot protocol](PILOT.md).

## Limits

Browser commands use a finite grammar, not open-ended language understanding. The app has no integrated LLM, OCR, live rule retrieval, independent identity checks or human review queue. GST applicability is supplied by the user. A match against the sample record cannot establish ownership. Official texts must be checked for changes before any real decision. Replace this illustrative profile with the organiser's prescribed case when supplied.
