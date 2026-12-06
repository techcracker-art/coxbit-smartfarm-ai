# User journeys — first prototype

This document defines the first user journeys before detailed UI implementation. The MVP is a tomato-focused web prototype.

## 1. Farmer: inspect a crop

1. The farmer signs in (authentication is planned; not implemented yet).
2. The farmer selects an existing farm/field or creates a field record.
3. The farmer chooses the crop (tomato in the first release).
4. The farmer uploads a clear crop or leaf image and confirms that they have permission to submit it.
5. The application validates file type and size, then submits the image and field context to the backend.
6. The AI workflow returns a **screening result**, not a guaranteed diagnosis. It shows the prediction, confidence/uncertainty, limitations and next steps.
7. If uncertainty is high or evidence is incomplete, CropTriage asks a small number of relevant follow-up questions.
8. The farmer receives cautious monitoring guidance and, when appropriate, a recommendation to contact an agricultural expert.
9. The case and later observations appear in the field history.

## 2. Farmer: follow a case

1. Open a previous crop-health case.
2. Review the submitted image, date, crop/field context and screening result.
3. Add a new observation or image if the condition changes.
4. View expert feedback, if a review has been completed.
5. Track the case status and the history of updates.

## 3. Agricultural expert: review a case

1. Open the expert review queue.
2. Review the farmer-submitted image, field context and AI screening with its uncertainty.
3. Request additional information if needed.
4. Record an expert assessment, rationale and recommended follow-up.
5. The system stores the review and makes the appropriate result visible to the farmer.

## 4. Researcher: evaluate the workflow

1. Access only approved, consented and appropriately de-identified research records.
2. Review dataset provenance, labels and protocol.
3. Evaluate model performance on a pre-defined held-out test set.
4. Record metrics and limitations in an evaluation report.
5. Do not treat model output as ground truth; expert-labelled reference data and documented protocols are required.

## Safety and privacy rules

- A model output is an initial screening result, not a confirmed diagnosis.
- Never recommend a pesticide, dosage or chemical treatment solely from an unvalidated model prediction.
- Escalate uncertain, severe or potentially high-impact cases to a qualified agricultural expert.
- Collect only data needed for the workflow; get consent for research use.
- Do not expose farmer-identifying information in researcher views by default.
- Keep image uploads private and validate file type, size and access permissions.
