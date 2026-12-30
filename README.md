# VyapaarMitra · Lesson 1

A local practice case for EY AI for Every Business. Use fictional data only.
The supplied challenge does not specify the actual business or journey. Replace these assumptions with the organizer case when available.

## Start

Use Python 3.9+ on your Mac. Open Terminal inside the extracted project folder.
Run `python3 app.py` and open http://127.0.0.1:8080 in Chrome. Stop with Control+C.
No packages, account or API keys required. The forms work locally. Browser speech recognition may need internet access and may send audio to a provider.

## A 5-minute demo

1. Click New bakery. Read the checklist and the draft.
2. Click Missing PAN. Change PAN available to Yes. Watch the result change.
3. Click GST unclear. The assistant should ask for review instead of guessing applicability.
4. Click New bakery and select sample_record.json in Compare a sample profile. The sample contains an existing registration. A new filing should stop for review. Change registration history to Existing Udyam.
5. Download the case and open it in a text editor. Compare reportedHistory and documentHistory in the last two log entries.
6. For voice, use English (India) and say “New business”, “No PAN”, “I have PAN” or “Already registered”. For Hindi try “पैन नहीं है”. Confirm the transcript. These are limited commands. Use the dropdowns if speech is unavailable.

## First Python exercise

Open engine.py. A dictionary pairs each key with a value. A list keeps items in order.
In Terminal run python3, then enter these lines one at a time.

    from engine import assess
    bakery = {"status":"New", "aadhaar":"Yes", "pan":"No", "gst":"No"}
    result = assess(bakery)
    print(result["questions"])
    bakery["pan"] = "Yes"
    print(assess(bakery)["action"])

Predict the last output before pressing Return. Why is result unchanged?
The function returned a new dictionary based on the facts at the time of the call.
Try changing gst to Unknown. Find the corresponding branch in engine.py.
Run exit() then python3 -m unittest -v to check all eight tests.

## Scope

Source snapshot, 29 Dec 2026 — https://udyamregistration.gov.in/ under Must Follow.
R1–R4 are local paraphrase labels, not legal clause numbers. This simplified sole-proprietor exercise checks availability only. GST applicability is an input. It omits other registration steps and cannot determine eligibility or file an application.
The local JSON sample represents history only. No PDF interpretation, general language model, live retrieval or government service integration is included. The workflow stores only the current browser session unless you export it.
Next exercise — add a test for contradictory GST answers before modifying a rule. Compare the result with the original sample.
