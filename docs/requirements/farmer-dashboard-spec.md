# Farmer dashboard — first UI specification

## Purpose

Give a farmer a simple starting point to manage fields, submit tomato crop images, follow crop-health cases and find expert support.

## Navigation

1. **Overview** — status summary and recent activity.
2. **My Farms** — farm and field records.
3. **New Crop Scan** — start a crop-health screening.
4. **My Reports** — previous scans and case history.
5. **Advisory** — saved and current monitoring guidance.
6. **Expert Help** — request or view expert review.
7. **Profile** — language and account preferences (planned).

## Overview page layout

### Header
- Product name: COXBIT SmartFarm AI
- Current user greeting after authentication exists
- Language selector (planned)
- Profile menu (planned)

### Summary cards
- Number of farms
- Number of fields
- Crop-health cases
- Cases awaiting expert review

These values must come from real application data. Do not hard-code sample counts in a live dashboard.

### Main actions
- Add a farm/field
- Start a tomato crop scan
- View previous reports

### Recent activity
Show recent field updates and case status with date and clear labels. Provide an empty state when there is no history.

### Help and trust information
Explain that AI results are preliminary screening, show when a case needs expert review and provide a route to support.

## New Crop Scan flow

1. Select a field or enter field context.
2. Confirm crop: tomato in the first prototype.
3. Select or capture an image.
4. Show image preview and allow retake/removal before submission.
5. Collect only useful context (for example growth stage and visible symptoms).
6. Submit and show a clear processing state.
7. Display the screening result, uncertainty, limitations and next step.
8. Save the case to the field history.

## Responsive design

- Mobile-first layout with readable text and large touch targets.
- Navigation must remain usable on small screens.
- Forms should use clear labels and explain validation errors.
- Avoid relying on colour alone to communicate status.

## Initial release exclusions

No real login, live weather, trained AI inference, database-backed counts, online expert messaging or native mobile application is included in the first static UI scaffold. Add each only when its service is implemented and tested.
