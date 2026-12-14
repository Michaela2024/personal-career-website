# SEO and AI Discoverability Audit

Version: 0.3
Last updated: 13 December 2026
Related document: SEO_STRATEGY.md

## 1. Audit Objectives

- Establish a baseline before SEO optimisation.
- Identify technical SEO issues and improvement opportunities.
- Record implementation decisions and changes.
- Measure the impact of SEO improvements.
- Prevent technical regressions through proportionate testing.
- Improve search engine and AI discoverability.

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

### Passed Baseline Lighthouse Checks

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
- JavaScript-rendered content and crawler accessibility.
- Structured data.
- Production verification of recent SEO changes.
- AI crawler permissions.
- Search and AI visibility.

## 4. Improvement Backlog

| ID | Improvement | Status |
|---|---|---|
| SEO-001 | Establish mobile Lighthouse baseline | Complete |
| SEO-002 | Establish desktop Lighthouse baseline | Pending |
| SEO-003 | Define SEO strategy | Complete, living document |
| SEO-004 | Optimise homepage metadata | Complete |
| SEO-005 | Establish page-level keyword mapping | Initial mapping complete |
| SEO-006 | Optimise remaining page metadata | Implemented locally |
| SEO-007 | Review crawling and indexing | Partially complete |
| SEO-008 | Review robots.txt | Reviewed, implementation not planned |
| SEO-009 | Implement XML sitemap | Implemented locally |
| SEO-010 | Implement canonical URLs | Implemented locally |
| SEO-011 | Implement relevant structured data | Pending |
| SEO-012 | Implement Open Graph metadata | Implemented, verification pending |
| SEO-013 | Configure Google Search Console | Pending |
| SEO-014 | Investigate Agentic Browsing results | Pending |
| SEO-015 | Review AI crawler permissions | Pending |
| SEO-016 | Extend automated SEO tests | Deferred |
| SEO-017 | Investigate performance improvements | Pending |
| SEO-018 | Investigate Best Practices findings | Pending |
| SEO-019 | Establish search visibility baseline | Pending |
| SEO-020 | Establish AI visibility baseline | Pending |
| SEO-021 | Review structural test coverage | Reviewed, manual content review preferred |
| SEO-022 | Implement page-sharing functionality | Implemented and tested locally |
| SEO-023 | Resolve mobile navigation accessibility violation | Fixed and retested |
| SEO-024 | Review JavaScript-rendered content for crawler accessibility | Static-rendering refactor merged; production verification pending |
| SEO-025 | Verify generated HTML in production | Pending |
| SEO-026 | Repeat Gemini discoverability experiment | Pending |

## 5. Implementation Log

### SEO-004: Homepage Metadata

Date: 8 December 2026
File: index.html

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
- Browser tab title verified.
- Meta description verified.
- Homepage title regression test updated and passed.
- Initial production deployment completed.

### SEO-006: About Page Metadata

File: about.html

Title:
About Michaela Heigl | Product Leadership Philosophy

Description:
Explore Michaela Heigl's product leadership philosophy:
connecting strategy and hands-on innovation, delivering
customer outcomes and developing teams.

Additional improvement:
- Removed duplicated recommendations section.

Status:
Initial production deployment completed.

### SEO-006: Capabilities Page Metadata

File: capabilities.html

Title:
Product & Technology Leadership | Michaela Heigl

Description:
Explore Michaela Heigl's expertise in product and
engineering leadership, AI innovation, digital delivery,
transformation and commercial growth.

Validation:
- Local browser title verified.
- Meta description verified.
- Production deployment pending.

### SEO-006: Work Page Metadata

File: work.html

Title:
Product Leadership Case Studies | Michaela Heigl

Description:
Explore Michaela Heigl's B2B and B2C product leadership
achievements in SaaS, product-led growth, consumer
subscriptions, commercial strategy, platform engineering
and AI.

Validation:
- Metadata verified locally.
- Production deployment pending.

### SEO-006: AI Portfolio Metadata

File: ai-projects.html

Title:
AI Product Development Portfolio | Michaela Heigl

Description:
Explore Michaela Heigl's hands-on AI product experiments,
building applications and investigating LLM evaluation,
grounding, agentic workflows, cost, trust and user experience.

Outstanding:
- Review JavaScript-rendered project content.
- Verify crawler accessibility.
- Production deployment pending.

### SEO-006: Writing Page Metadata

File: writing.html

Title:
Product Leadership & Strategy | Michaela Heigl

Description:
Read Michaela Heigl's perspectives on product leadership,
commercial strategy, product-led growth, technology and AI,
informed by practical experience building products and
leading teams.

Status:
Implemented locally. Production verification pending.

### SEO-008: Robots.txt

Decision:
Do not implement a robots.txt file at this stage.

Rationale:
- Public website content is intended to be discoverable.
- Robots.txt must be located at the origin root.
- The website is hosted within a GitHub Pages project
  subdirectory.
- A project-level robots.txt would not provide standard
  crawler directives for the origin.

Review AI-specific crawler permissions separately.

### SEO-009: XML Sitemap

File: sitemap.xml

Implementation:
- Includes all six primary website pages.
- Uses absolute production URLs.
- XML structure verified locally.

Outstanding:
- Verify production sitemap.
- Submit sitemap through Google Search Console.

### SEO-010: Canonical URLs

Implementation:
- Canonical link elements added to all six primary pages.
- Canonical URLs reference the preferred production URLs.
- Tracking parameters are excluded from canonical URLs.

Rationale:
Help search engines consolidate URL variants, including
URLs containing campaign tracking parameters.

Status:
Implemented locally. Production verification pending.

### SEO-012: Open Graph Metadata

Purpose:
Improve presentation when website pages are shared
through social and professional networks.

Status:
Implemented. Page-level metadata and social preview
verification pending.

### SEO-022: Page-Sharing Functionality

Date: 9 December 2026

Implementation:
- Share button added to all six primary pages.
- Native browser sharing where supported.
- Clipboard fallback.
- Manual copy fallback.
- Canonical URL used for sharing.
- Accessible button label and status announcement.
- Responsive header integration.

Validation:
- Native sharing behaviour tested.
- Clipboard fallback tested.
- Share cancellation tested.
- Button presence verified across all six pages.
- Responsive layout tested.
- Accessible button label verified.
- Manual sharing verified locally.

Outstanding:
- Production HTTPS verification.
- Explicit keyboard interaction verification.

### SEO-023: Mobile Navigation Accessibility

Date: 9 December 2026

Issue:
Automated accessibility testing identified insufficient
clickable target sizes in the mobile navigation.

Original clickable height:
Approximately 17px.

Resolution:
- Set minimum mobile navigation link height to 44px.
- Vertically centre navigation text.
- Restrict changes to the mobile media query.

Validation:
- Previously failing accessibility test passed.
- Mobile navigation visually verified.

Outstanding:
- Manual verification of SVG text colour contrast.
- Production verification.

## 6. Automated Testing

### Original Baseline

136 passing automated tests.

### Updated Test Coverage

14 additional tests covering:

- Native sharing functionality.
- Clipboard fallback.
- Share cancellation.
- Share button presence across all six pages.
- Share button accessible label.
- Responsive header layout.

Total automated tests: 150.

### Regression Testing - 9 December 2026

| Metric | Result |
|---|---:|
| Total tests | 150 |
| Initial passes | 148 |
| Initial failures | 2 |
| Previously failing tests passed on retest | 2 |

Initial regression execution time:
13 minutes and 55 seconds.

Failures identified:
- Homepage title test contained outdated expected metadata.
- Mobile navigation links failed target-size accessibility checks.

Both issues were resolved and the affected tests passed
on retesting.

The complete regression suite was not rerun after the
two fixes.

### Testing Strategy Decision

Exploratory duplicate-heading testing identified both
potential content duplication and legitimate repetition
within case-study structures.

The exploratory test was discontinued because a blanket
duplicate-heading rule did not adequately distinguish
intentional repetition from editorial defects.

Agreed approach:

- Automate objective, repeatable functional checks.
- Automate meaningful accessibility checks.
- Use manual review for editorial quality.
- Use manual review for duplicate content and headings.
- Avoid unnecessary test complexity and maintenance costs.
- Assess additional automation against its expected value.

### Potential Future SEO Tests

Deferred rather than committed:

- Presence of page titles and meta descriptions.
- Unique page titles and meta descriptions.
- Valid canonical URLs.
- Duplicate HTML IDs.
- Sitemap URL validation.
- Structured data validation.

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

Google Search Console will be used to establish
Google search visibility and indexing baselines.

AI visibility measurement will be investigated separately.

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

## 9. Deployment Status

### Previously Deployed

- Homepage metadata.
- About page metadata.
- Removal of duplicate recommendations.
- Initial SEO strategy and audit documentation.

### Pending Deployment and Production Verification

- Remaining page metadata.
- XML sitemap.
- Canonical URLs.
- Open Graph metadata.
- Share functionality.
- Mobile navigation accessibility improvements.
- Updated regression tests.
- Updated design system and SEO documentation.

## 10. Static-rendering refactor and post-merge verification

Date: 13 December 2026

- JSON remains the content source; the generator produces static HTML so core content no longer depends on client-side JavaScript for rendering.
- Refactor merged into main. Merge does not establish successful deployment or live crawler accessibility.
- Latest reported test coverage: 12 generator tests and 173 regression tests. These are recorded separately from the historical 150-test baseline; no new test execution was performed for this document update.
- Production deployment, live verification and Gemini retest remain pending.

### Prioritised next actions

1. Confirm GitHub Pages deployment of the merged revision.
2. Inspect production HTML and verify core content is present with JavaScript disabled; check metadata, canonicals, sitemap and internal links.
3. Verify Google Search Console ownership, submit sitemap and inspect representative URLs for indexing and rendered content.
4. Repeat comparable mobile and desktop Lighthouse audits and record results.
5. Repeat the Gemini experiment using the original prompts and record date, model, responses, citations and limitations. Do not treat a single successful retrieval as evidence of general AI visibility.

Record each item as implemented, locally tested, merged, production-verified or measured, as supported by evidence. Historical implementation and test records above remain unchanged.

## 11. Version History

| Version | Date | Changes |
|---|---|---|
| 0.1 | 2026-12-08 | Initial baseline and improvement backlog |
| 0.2 | 2026-12-09 | Metadata, sitemap, canonical URLs, sharing, accessibility fixes, regression results and revised testing strategy |
| 0.3 | 2026-12-13 | Static-rendering refactor, updated test coverage and post-merge verification plan |
