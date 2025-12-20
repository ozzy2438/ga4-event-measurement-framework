# Dashboard Design Plan

## Overview

This document outlines the 3-page dashboard approach that brings the measurement framework to life.

**Philosophy:** Dashboards should tell a story, not just display charts. Each page serves a specific audience and answers specific questions.

---

## Dashboard Structure: 3-Page Approach

### **Page 1: Executive Overview**
**Audience:** Leadership, C-suite, executives
**Goal:** Answer "Are we winning?" in 30 seconds

#### Key Metrics (4 tiles)
1. **North Star Metric**
   - Qualified Demo Requests (current vs target)
   - Trend line (last 8 weeks)
   - % to quarterly goal (+25% QoQ)

2. **Quality Indicator**
   - Qualification Rate (gauge: current vs 60% target)
   - Color-coded: Green ≥60%, Yellow 50-60%, Red <50%

3. **Conversion Health**
   - Form Completion Rate (gauge: current vs 65% target)
   - Shows funnel efficiency

4. **Traffic Quality**
   - Qualified Traffic % (gauge: current vs 40% target)
   - Shows if we're attracting the right audience

#### Visual Elements
- **Trend Chart:** Qualified Demo Requests over time (8-12 weeks)
- **Week-over-Week Change:** Small cards showing % change for each metric
- **Alert Indicators:** Red/yellow/green status for each KPI

**Questions Answered:**
- ✅ "Are we hitting our goals?"
- ✅ "Is quality improving or declining?"
- ✅ "Should we be concerned about anything?"

---

### **Page 2: Conversion Funnel Analysis**
**Audience:** Marketing, Demand Gen, Growth teams
**Goal:** Identify where prospects drop off and why

#### Primary Visualization: Funnel Chart
```
Page Views (Qualified Traffic)          10,000
    ↓ (10% CTA click rate)
CTA Clicks                                1,000
    ↓ (70% form start rate)
Form Starts                                 700
    ↓ (65% completion rate)
Form Submissions                            455
    ↓ (60% qualification rate)
Qualified Demo Requests                     273
```

#### Supporting Metrics (Side Panel)
- **CTA Performance by Location**
  - Pricing page: 12% click rate ✅
  - Homepage: 8% click rate ⚠️
  - Header: 6% click rate ⚠️

- **Form Friction Analysis**
  - Field error rate: 8% ✅
  - Average time to complete: 2.1 min
  - Most common error: Email validation (45 occurrences)

- **Abandonment Points**
  - Drop-off after field 1: 15%
  - Drop-off after field 2: 10%
  - Drop-off after field 3: 10%

#### Visual Elements
- **Sankey Diagram:** Shows flow from traffic source → page → CTA → form → submission
- **Heatmap:** Form fields by error rate and completion rate
- **Time Series:** Form completion rate trend (shows if recent changes helped/hurt)

**Questions Answered:**
- ✅ "Where are we losing prospects?"
- ✅ "Which CTAs are most effective?"
- ✅ "What's causing form abandonment?"
- ✅ "How can we optimize the funnel?"

---

### **Page 3: Intent & Content Engagement**
**Audience:** Marketing, Content team, Product Marketing
**Goal:** Understand what content signals buying intent

#### Primary Metrics (3 sections)

**Section 1: High-Intent Content Performance**
| Content Type | Engagement Rate | Conversion Impact |
|--------------|-----------------|-------------------|
| Pricing Page | 42% | 3.2x higher demo rate |
| Case Studies | 31% | 2.4x higher demo rate |
| Product Tour | 18% | 2.8x higher demo rate |

**Section 2: Content → Conversion Path**
- **Stacked Bar Chart:** Sessions by content consumed
  - Pricing only: 200 sessions → 5% demo rate
  - Pricing + Case Study: 150 sessions → 12% demo rate ⬆️
  - Pricing + Case Study + Tour: 50 sessions → 24% demo rate ⬆️⬆️

**Section 3: Engagement Quality**
- **Multi-page engagement:** 52% (target: 50%) ✅
- **Average session depth:** 3.4 pages
- **Return visitor rate:** 27% (target: 25%) ✅

#### Visual Elements
- **Bar Chart:** Content type by engagement rate (qualified traffic only)
- **Venn Diagram:** Content overlap (users who viewed multiple content types)
- **Scatter Plot:** Session depth vs conversion rate (shows correlation)

**Questions Answered:**
- ✅ "Which content drives the most demos?"
- ✅ "Do case studies actually influence conversions?"
- ✅ "What content combinations convert best?"
- ✅ "Are visitors engaging deeply or bouncing?"

---

## Implementation Approach

### Option 1: Looker Studio (Recommended for Portfolio)
**Pros:**
- Free
- Shareable link for recruiters
- Looks professional
- GA4 native integration

**Cons:**
- Requires Google account
- Limited customization

### Option 2: Python Visualization (Plotly/Dash)
**Pros:**
- Full control over design
- Can host as HTML
- Shows coding skills

**Cons:**
- More time to build
- No live data connection

### Option 3: Figma Mockup (Fastest)
**Pros:**
- Beautiful, pixel-perfect design
- No coding needed
- Quick to iterate

**Cons:**
- Static (no interactivity)
- Doesn't show data skills

---

## Recommended Approach for This Project

**Hybrid Solution:**

1. **Create Figma mockup** for visual design (2-3 hours)
   - Shows UX/UI thinking
   - Easy to iterate
   - Looks professional in portfolio

2. **Build simple Python dashboard** with Plotly (4-6 hours)
   - Use synthetic data (generated from event taxonomy)
   - Export as standalone HTML
   - Demonstrates technical skills

3. **Document in Looker Studio design doc** (1 hour)
   - "How this would be built in production"
   - Shows understanding of real-world tools

**Total Time:** ~8-10 hours (Week 2 realistic)

---

## Data Requirements

To build the dashboard, we need:

### Synthetic Event Data (CSV)
**Columns:**
- `event_timestamp` (datetime)
- `event_name` (from Event Taxonomy)
- `user_id` (anonymized)
- `session_id` (unique per session)
- `user_qualified` (boolean)
- `utm_source`, `utm_medium`, `utm_campaign`
- `page_location`
- Event-specific parameters (form_id, cta_location, etc.)

**Volume:**
- ~10,000 sessions over 8 weeks
- ~60% qualified traffic
- ~1,000 demo CTA clicks
- ~700 form starts
- ~455 form submissions
- ~273 qualified demos

### Calculation Logic
All KPIs calculated as defined in Measurement Plan:
- Form Completion Rate = `(submit_form_demo / start_form_demo) × 100`
- Qualification Rate = `(qualified=TRUE / total submits) × 100`
- etc.

---

## Success Criteria

The dashboard is successful if:

✅ A recruiter can understand the business story in 3 minutes
✅ Each page answers clear questions
✅ Metrics tie directly back to Measurement Plan
✅ Visual hierarchy guides the eye (most important metrics first)
✅ Professional design (clean, not cluttered)

---

## Next Steps

1. ✅ Design approved
2. 🔄 Generate synthetic event data (Python script)
3. 🔄 Build Figma mockup (optional but recommended)
4. 🔄 Build Python/Plotly dashboard
5. 🔄 Export as HTML for portfolio
6. 🔄 Document visualization logic

---

**Status:** Design approved, ready for implementation
**Timeline:** Week 2 (estimated 8-10 hours total)
**Priority:** P1 (core deliverable)
