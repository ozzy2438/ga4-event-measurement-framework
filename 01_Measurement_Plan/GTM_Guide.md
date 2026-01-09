# Google Tag Manager (GTM) Strategy Guide for B2B

This guide outlines the **implementation strategy** for capturing the high-value events defined in our measurement plan.

## 1. The "Data Layer First" Philosophy

In B2B analytics, data accuracy is critical because volume is lower than B2C. A single lost lead is expensive.

**Bad Practice:** Scraping the DOM (e.g., "Click Text contains 'Submit'").
**Good Practice:** Pushing structured data to the Data Layer.

### Why Data Layer?
- **Stability:** Doesn't break when frontend devs change button classes or text.
- **Context:** Passes rich metadata (e.g., `user_qualified: true`) that isn't visible on the screen.
- **Timing:** Ensures tags fire *after* validation success, not just on button click.

---

## 2. Key Implementation Patterns

### Pattern A: The "Golden Path" Form Submission
For our critical `submit_form_demo` event.

**Frontend Requirement:**
Developer must execute this code upon successful 200 OK response from the form backend:

```javascript
window.dataLayer.push({
  'event': 'form_submission_success',
  'form_id': 'demo_request_v1',
  'user_qualified': true,  // Backend calculated based on company size/email
  'user_id': 'uid_12345'   // If generated
});
```

**GTM Configuration:**
1. **Trigger:** Custom Event equals `form_submission_success`
2. **Tag:** GA4 Event Tag -> Event Name: `submit_form_demo`
3. **Parameters:** Map `form_id` and `user_qualified` from Data Layer Variables.

### Pattern B: High-Intent Content Tracking
For `view_content_case_study`.

**Frontend Requirement:**
On case study templates, push metadata on page load:

```javascript
window.dataLayer.push({
  'page_type': 'case_study',
  'content_topic': 'b2b-saas',
  'content_author': 'Analytics Team'
});
```

**GTM Configuration:**
1. **Trigger:** DOM Ready + Page Type equals `case_study`
2. **Tag:** GA4 Event Tag -> Event Name: `view_content_case_study`

### Pattern C: Error Tracking (Friction Analysis)
To capture `error_field_company`.

**Frontend Requirement:**
When form validation fails:

```javascript
window.dataLayer.push({
  'event': 'form_error',
  'error_field': 'phone_number',
  'error_type': 'invalid_format'
});
```

**GTM Configuration:**
1. **Trigger:** Custom Event equals `form_error`
2. **Tag:** GA4 Event Tag -> Event Name: `form_error_tracking`

---

## 3. Data Privacy & Consent (Consent Mode v2)

This framework assumes Google Consent Mode v2 is implemented.

- **Default State:** All tags blocked (denied).
- **Update State:** Tags fire only after user accepts `analytics_storage`.
- **GTM Setup:** Enable "Consent Overview" in container settings.

---

## 4. QA Checklist before Publishing

1. **Preview Mode:** Use GTM Preview to verify tags fire on the correct triggers.
2. **Variable Check:** Ensure `user_qualified` is passing `true/false` correctly, not strings like `"true"`.
3. **GA4 DebugView:** Validate that events are arriving in GA4 real-time debug view.
4. **Cross-Browser:** Test specifically on Safari (ITP restrictions) and Chrome.

---

**Role:** This guide acts as the "spec" handed off to Frontend Developers and GTM Implementation Specialists.
