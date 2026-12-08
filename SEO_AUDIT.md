# SEO and AI Discoverability Audit

Version: 0.1
Last updated: 8 December 2026
Related document: SEO_STRATEGY.md

## 1. Audit Objectives

- Establish a baseline before SEO optimisation.
- Identify technical SEO issues and improvement opportunities.
- Record implementation decisions and changes.
- Measure the impact of SEO improvements.
- Prevent SEO regressions through automated testing.

## 2. Baseline Audit

Date: 8 December 2026
Tool: Google Lighthouse
Environment: Production (GitHub Pages)
Page: Homepage
Device: Mobile
Mode: Navigation

URL:
https://michaela2024.github.io/personal-career-website/

### Lighthouse Results

| Category | Baseline | Target |
|---|---:|---:|
| Performance | 83 | 90+ |
| Accessibility | 100 | 100 |
| Best Practices | 96 | 100 |
| SEO | 100 | 100 |
| Agentic Browsing | 1/2 | To be determined |

Desktop baseline: Pending.

### Interpretation

The website performs well against Lighthouse's basic
technical SEO checks.

A score of 100 does not establish that the website:

- Is indexed by search engines.
- Ranks well for relevant search queries.
- Attracts organic search traffic.
- Appears in AI-generated answers.

Further investigation is required.

## 3. Technical SEO Checks

### Passed Lighthouse Checks

- Page is not blocked from indexing.
- Document has a title element.
- Document has a meta description.
- Page has a successful HTTP status code.
- Links have descriptive text.
- Links are crawlable.
- Image elements have alt attributes.
- Document passes the hreflang validity check.

Note: Passing the hreflang check does not necessarily
mean hreflang attributes have been implemented.

### Outstanding Investigations

- Performance score of 83.
- Best Practices score of 96.
- Agentic Browsing score of 1/2.
- Desktop Lighthouse results.
- Search engine indexing status.
- Page-specific metadata quality.
- Sitemap configuration.
- Robots.txt configuration.
- Canonical URLs.
- Structured data.
- Open Graph metadata.

## 4. Improvement Backlog

| ID | Improvement | Status |
|---|---|---|
| SEO-001 | Establish mobile Lighthouse baseline | Complete |
| SEO-002 | Establish desktop Lighthouse baseline | Pending |
| SEO-003 | Define SEO strategy | Initial version complete |
| SEO-004 | Optimise homepage metadata | Verified locally |
| SEO-005 | Establish page-level keyword mapping | Pending |
| SEO-006 | Optimise remaining page metadata | Pending |
| SEO-007 | Review crawling and indexing | Pending |
| SEO-008 | Review robots.txt | Pending |
| SEO-009 | Review XML sitemap | Pending |
| SEO-010 | Review canonical URLs | Pending |
| SEO-011 | Implement relevant structured data | Pending |
| SEO-012 | Review Open Graph metadata | Pending |
| SEO-013 | Configure Google Search Console | Pending |
| SEO-014 | Investigate Agentic Browsing results | Pending |
| SEO-015 | Review AI crawler permissions | Pending |
| SEO-016 | Extend automated SEO tests | Pending |
| SEO-017 | Investigate performance improvements | Pending |
| SEO-018 | Investigate Best Practices findings | Pending |
| SEO-019 | Establish search visibility baseline | Pending |
| SEO-020 | Establish AI visibility baseline | Pending |

## 5. Implementation Log

### SEO-004: Homepage Metadata

Date: 8 December 2026
File: index.html
Environment: Local development

Previous title:
Michaela Heigl | Product Leadership

New title:
Michaela Heigl | Senior SaaS Product Leader

Previous meta description:
Michaela Heigl - Product leadership, strategy and transformation.

New meta description:
Senior SaaS product leader combining strategy, hands-on
product development and team leadership to deliver
transformation and sustainable commercial growth.

Rationale:
Align homepage metadata with the agreed target audience,
SaaS market focus and professional value proposition.

Validation:
- Browser tab title verified locally.
- Meta description verified using JavaScript console.
- Automated regression testing pending.
- Production deployment pending.

## 6. Automated Testing

Existing regression test baseline: 136 passing tests.

Proposed additional SEO tests:

- Every public HTML page has a title.
- Every public HTML page has a meta description.
- Page titles are unique.
- Meta descriptions are unique.
- Essential metadata is not empty.
- Sitemap URLs resolve successfully.
- Canonical URLs are valid where required.
- Structured data is valid where implemented.

Detailed test requirements will be defined during
implementation.

## 7. Search Visibility Baseline

| Metric | Baseline |
|---|---|
| Indexed pages | Not yet measured |
| Organic impressions | Not yet measured |
| Organic clicks | Not yet measured |
| Organic click-through rate | Not yet measured |
| Search queries | Not yet measured |
| AI search visibility | Not yet measured |
| AI citations | Not yet measured |

## 8. Post-Implementation Measurements

| Metric | Baseline | Latest | Change |
|---|---:|---:|---:|
| Mobile Performance | 83 | Pending | Pending |
| Mobile Accessibility | 100 | Pending | Pending |
| Mobile Best Practices | 96 | Pending | Pending |
| Mobile SEO | 100 | Pending | Pending |
| Agentic Browsing | 1/2 | Pending | Pending |

Repeat Lighthouse audits under comparable conditions.

Record the date, environment, page, device and tool
version for each subsequent audit.

## 9. Version History

| Version | Date | Changes |
|---|---|---|
| 0.1 | 2026-12-08 | Initial baseline and improvement backlog |