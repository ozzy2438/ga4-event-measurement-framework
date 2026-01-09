# Google Tag Manager (GTM) Implementation Guide

This guide outlines the practical implementation of the measurement framework using Google Tag Manager.

## 1. GTM Container Structure

We follow a modular container structure:
- **Tags:** GA4 Configuration, GA4 Events, Marketing Pixels (LinkedIn Insight Tag, Google Ads)
- **Triggers:** Based on `click_id`, `click_class`, `form_submission`, and `custom_event` (Data Layer).
- **Variables:** Built-in Click/Form variables and Data Layer Variables (e.g., `dlv - user_qualified`).

## 2. Core Implementation Patterns

### A. Page View & Configuration
- **Tag:** GA4 Configuration
- **Trigger:** Initialization - All Pages
- **Fields to Set:**
  - `send_page_view`: `true`
  - `user_id`: `{{dlv - user_id}}` (if available)

### B. Button Clicks (Generic)
For simple interactions like "Get Started" clicks.

**Trigger:**
- **Type:** Click - All Elements
- **Condition:** `Click ID` equals `btn-get-started` OR `Click Text` contains `Get Started`

**Tag:**
- **Event Name:** `click_cta_header`
- **Parameters:**
  - `link_url`: `{{Click URL}}`
  - `link_text`: `{{Click Text}}`

### C. Form Submissions (The Robust Way)
We do **not** rely on GTM's auto-event listener for critical B2B forms (HubSpot, Marketo, Pardot) as they often use AJAX which bypasses standard listeners.

**Pattern: Data Layer Push**
Ask developers to push an event when the form is *successfully* validated and processed.

**Code Snippet (Developer Instructions):**
```javascript
window.dataLayer = window.dataLayer || [];
window.dataLayer.push({
  'event': 'form_submission_success',
  'form_id': 'demo_request_v1',
  'user_qualified': true  // Backend logic determines this
});
```

**GTM Configuration:**
1. **Trigger:** Custom Event -> Event Name = `form_submission_success`
2. **Variable:** Data Layer Variable -> `dlv - form_id`
3. **Tag:** GA4 Event -> `submit_form_demo`
   - Parameter `form_id`: `{{dlv - form_id}}`

### D. Video Tracking (YouTube/Vimeo)
- Enable Built-in **YouTube Video** trigger in GTM.
- Configure "Start", "Complete", and "Progress (10%, 25%, 50%, 75%)".
- **Tag:** GA4 Event -> `video_progress`
  - Parameter `video_title`: `{{Video Title}}`
  - Parameter `video_percent`: `{{Video Percent}}`

## 3. Data Layer Variable Map

| Variable Name | GTM Variable Type | Description |
|---|---|---|
| `user_id` | Data Layer Variable | Internal user ID for User-ID feature |
| `user_qualified` | Data Layer Variable | Boolean indicating ICP fit |
| `page_category` | Data Layer Variable | e.g., "Blog", "Pricing", "Case Study" |
| `plan_type` | Data Layer Variable | Used on pricing page interactions |

## 4. QA & Debugging Process

1. **Preview Mode:** Always test in GTM Preview mode before publishing.
2. **Data Layer Inspector:** Check the "API Call" tab to ensure `dataLayer.push()` happens *after* form success, not on button click.
3. **GA4 DebugView:** Verify events appear in GA4 DebugView with correct parameters.

---
**Note:** This guide is designed to hand off to a frontend developer or implementation specialist.
