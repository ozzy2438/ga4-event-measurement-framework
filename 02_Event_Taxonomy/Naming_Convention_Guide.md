# Event Naming Convention Guide

## Purpose

This document defines the **standardized naming convention** for all GA4 events in the DataFlow Analytics measurement framework.

**Why this matters:**

- ✅ Consistency across teams (marketing, engineering, analytics)
- ✅ Easier maintenance and troubleshooting
- ✅ Scalable as new events are added
- ✅ Clear intent and context for every event
- ✅ Reduces confusion and misinterpretation

---

## Naming Standard

### Format

```
{action}_{object}_{context}
```

### Rules

1. **All lowercase** — No camelCase, PascalCase, or UPPERCASE
2. **Use underscores** as separators (not hyphens or spaces)
3. **Action first** — Always start with the verb (what happened)
4. **Object second** — What was interacted with
5. **Context last** — Additional specificity (location, type, category)
6. **Maximum 50 characters** — Keep names readable and concise
7. **No special characters** — Only letters, numbers, and underscores

---

## Component Definitions

### 1. Action (Verb)

Describes **what the user did**.

| Action       | When to Use            | Examples                                                   |
| ------------ | ---------------------- | ---------------------------------------------------------- |
| `view`     | User sees content/page | `view_page_pricing`, `view_content_case_study`         |
| `click`    | User clicks element    | `click_cta_demo`, `click_button_pricing`               |
| `submit`   | User submits form/data | `submit_form_demo`, `submit_search_query`              |
| `download` | User downloads asset   | `download_asset_whitepaper`, `download_resource_guide` |
| `start`    | User begins action     | `start_form_demo`, `start_video_product_tour`          |
| `complete` | User finishes action   | `complete_form_demo`, `complete_video_product_tour`    |
| `scroll`   | User scrolls page      | `scroll_page_75`, `scroll_section_testimonials`        |
| `watch`    | User views video       | `watch_video_product_tour`, `watch_webinar_recording`  |
| `expand`   | User opens element     | `expand_accordion_faq`, `expand_menu_navigation`       |
| `search`   | User performs search   | `search_site_content`, `search_help_docs`              |

**Standard action verbs (use these):**

- `view`, `click`, `submit`, `download`, `start`, `complete`, `scroll`, `watch`, `expand`, `search`

**Avoid vague verbs:**

- ❌ `interact` (too generic)
- ❌ `engage` (unclear)
- ❌ `use` (not specific)

---

### 2. Object (Noun)

Describes **what was interacted with**.

| Object      | When to Use            | Examples                                                   |
| ----------- | ---------------------- | ---------------------------------------------------------- |
| `page`    | Page view events       | `view_page_pricing`, `view_page_about`                 |
| `form`    | Form interactions      | `start_form_demo`, `submit_form_contact`               |
| `button`  | Button clicks          | `click_button_cta`, `click_button_submit`              |
| `cta`     | Call-to-action element | `click_cta_demo_header`, `click_cta_signup`            |
| `content` | Content pieces         | `view_content_case_study`, `view_content_blog`         |
| `asset`   | Downloadable files     | `download_asset_whitepaper`, `download_asset_template` |
| `video`   | Video content          | `watch_video_product_tour`, `start_video_demo`         |
| `link`    | Text/nav links         | `click_link_external`, `click_link_footer`             |
| `menu`    | Navigation menus       | `expand_menu_mobile`, `click_menu_resources`           |
| `modal`   | Popup/overlay          | `view_modal_exit_intent`, `close_modal_promotion`      |

**Standard object nouns (use these):**

- `page`, `form`, `button`, `cta`, `content`, `asset`, `video`, `link`, `menu`, `modal`

---

### 3. Context (Descriptor)

Provides **additional specificity** about where/why/what type.

| Context Type           | Examples                                                             | Purpose                      |
| ---------------------- | -------------------------------------------------------------------- | ---------------------------- |
| **Location**     | `header`, `footer`, `sidebar`, `navbar`, `pricing_section` | Where on page event occurred |
| **Page Type**    | `pricing`, `case_study`, `blog`, `homepage`, `about`       | Which page/content category  |
| **Content Type** | `whitepaper`, `webinar`, `guide`, `template`, `checklist`  | Type of asset/content        |
| **Intent Level** | `demo`, `trial`, `contact`, `newsletter`                     | Type of conversion action    |
| **Depth**        | `25`, `50`, `75`, `100`                                      | Scroll depth percentage      |

**Examples of context in action:**

- `click_cta_demo_pricing` → CTA for demo, located on pricing page
- `download_asset_whitepaper_roi` → Whitepaper download, ROI topic
- `scroll_page_75` → User scrolled to 75% of page
- `view_content_case_study_saas` → Case study view, SaaS industry category

---

## Event Categories by Funnel Stage

Events are organized by **customer journey stage** to make analysis easier.

### Awareness Events

**Purpose:** User discovers brand/product

```
view_page_blog
view_page_homepage
view_content_blog_post
click_link_external_social
search_site_content
```

### Consideration Events

**Purpose:** User researches and evaluates

```
view_content_case_study
download_asset_whitepaper
view_page_product_features
watch_video_customer_testimonial
view_content_comparison
```

### Intent Events

**Purpose:** User shows buying signals

```
view_page_pricing
click_cta_demo_pricing
watch_video_product_tour
click_button_pricing_tier
start_trial_signup
```

### Conversion Events

**Purpose:** User takes conversion action

```
start_form_demo
submit_form_demo
complete_qualification_check
view_page_confirmation
```

### Engagement Events

**Purpose:** User engages with site/content

```
scroll_page_75
expand_accordion_faq
click_menu_navigation
watch_video_product_demo
```

---

## Examples: Good vs Bad Event Names

### ✅ GOOD Examples

| Event Name                        | Why It's Good                       |
| --------------------------------- | ----------------------------------- |
| `submit_form_demo`              | Clear action, object, and purpose   |
| `click_cta_demo_pricing`        | Descriptive, shows location context |
| `view_content_case_study`       | Follows format, clear object type   |
| `download_asset_whitepaper_roi` | Specific content type and topic     |
| `scroll_page_75`                | Precise scroll depth measurement    |
| `watch_video_product_tour`      | Clear action and content type       |
| `start_form_demo`               | Distinguishes start from submit     |
| `view_page_pricing`             | Standard page view format           |

### ❌ BAD Examples

| Bad Event Name                         | Problem                             | Corrected Version             |
| -------------------------------------- | ----------------------------------- | ----------------------------- |
| `buttonClick1`                       | CamelCase, no context, generic      | `click_cta_demo_header`     |
| `FormSubmit`                         | CamelCase, no context               | `submit_form_demo`          |
| `case-study-view`                    | Uses hyphens instead of underscores | `view_content_case_study`   |
| `download`                           | Missing object and context          | `download_asset_whitepaper` |
| `click`                              | Too generic, no object              | `click_cta_demo_pricing`    |
| `page_view_pricing`                  | Action and object reversed          | `view_page_pricing`         |
| `SUBMIT_DEMO_FORM`                   | All caps                            | `submit_form_demo`          |
| `user_clicked_demo_button_in_header` | Too long, verbose                   | `click_cta_demo_header`     |

---

## Special Cases & Edge Cases

### Page View Events

**Format:** `view_page_{page_type}`

Examples:

- `view_page_homepage`
- `view_page_pricing`
- `view_page_case_study`
- `view_page_blog_post`

**Note:** GA4 automatically tracks `page_view`, but we create custom events for specific page types to enable better segmentation.

---

### Scroll Depth Events

**Format:** `scroll_page_{depth}`

Examples:

- `scroll_page_25`
- `scroll_page_50`
- `scroll_page_75`
- `scroll_page_100`

**Alternative for section-specific:**

- `scroll_section_testimonials`
- `scroll_section_features`

---

### Form Events

Forms should track **multiple stages**:

1. `start_form_{form_type}` — User begins filling form
2. `complete_field_{field_name}` — User completes specific field (optional)
3. `error_field_{field_name}` — Validation error occurs (optional)
4. `submit_form_{form_type}` — User submits form

Example flow for demo form:

```
start_form_demo
  → complete_field_email
  → complete_field_company
  → error_field_phone  (if validation fails)
  → submit_form_demo
```

---

### Video Events

Video events should track **engagement depth**:

1. `start_video_{video_type}` — User plays video
2. `watch_video_{video_type}_25` — 25% watched
3. `watch_video_{video_type}_50` — 50% watched
4. `watch_video_{video_type}_75` — 75% watched
5. `complete_video_{video_type}` — 100% watched

Example:

```
start_video_product_tour
watch_video_product_tour_25
watch_video_product_tour_50
watch_video_product_tour_75
complete_video_product_tour
```

---

### File Download Events

**Format:** `download_asset_{asset_type}_{topic}` (topic optional)

Examples:

- `download_asset_whitepaper`
- `download_asset_whitepaper_roi`
- `download_asset_template_measurement`
- `download_asset_guide_getting_started`

---

## Parameters (Event Properties)

Every event can include **parameters** for additional context.

### Standard Parameters (use across all events)

| Parameter Name     | Description                     | Example Value                   |
| ------------------ | ------------------------------- | ------------------------------- |
| `page_location`  | Current page URL                | `/pricing`                    |
| `page_title`     | Current page title              | "Pricing - DataFlow"            |
| `user_qualified` | Whether user meets ICP criteria | `true` / `false`            |
| `utm_source`     | Traffic source                  | `google`, `linkedin`        |
| `utm_medium`     | Traffic medium                  | `cpc`, `organic`, `email` |
| `utm_campaign`   | Campaign name                   | `q4_demand_gen`               |

### Event-Specific Parameters

**For form events:**

- `form_id` — Unique form identifier
- `form_type` — `demo`, `contact`, `newsletter`
- `submission_success` — `true` / `false`
- `error_type` — `validation`, `network`, `server`

**For content events:**

- `content_id` — Unique content identifier
- `content_category` — `case_study`, `blog`, `whitepaper`
- `content_title` — Name of content piece

**For CTA/button events:**

- `cta_text` — Button/link text
- `cta_location` — `header`, `footer`, `inline`
- `cta_destination` — Where CTA leads to

---

## Implementation Checklist

Before implementing a new event:

- [ ] Follows `{action}_{object}_{context}` format
- [ ] Uses all lowercase with underscores
- [ ] Action verb is clear and specific
- [ ] Object noun describes what was interacted with
- [ ] Context provides useful specificity
- [ ] Event name is under 50 characters
- [ ] Documented in Event Taxonomy spreadsheet
- [ ] Mapped to relevant KPI(s)
- [ ] Parameters defined and documented
- [ ] Implementation priority assigned (P0/P1/P2)

---

## Governance & Maintenance

### Approval Process

1. Analyst proposes new event in Event Taxonomy spreadsheet
2. Engineering reviews technical feasibility
3. Marketing confirms business need
4. Analytics lead approves naming and parameters
5. Event added to tracking plan and implemented

### Deprecation Process

When an event is no longer needed:

1. Mark as `Deprecated` in Event Taxonomy
2. Document deprecation date and reason
3. Keep tracking for 90 days (for historical comparison)
4. Remove from implementation after 90 days

### Quarterly Review

- Review all events for usage (remove unused events)
- Check naming consistency
- Update taxonomy documentation
- Add new events as business needs evolve

---

**Document Version:** 1.0
**Last Updated:** December 2024
**Owner:** Analytics Team
**Next Review:** Quarterly
