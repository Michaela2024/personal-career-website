# Personal career website | Design system

Version 1.1 · 4 December 2026

Status: working reference. Based on the supplied stylesheet and agreed page patterns. Implemented CSS is not equivalent to tested accessibility or responsive compliance.

## 1. Principles

- Professional simplicity: ivory, navy, slate, restrained terracotta accents, and generous whitespace.
- Evidence-led storytelling: pair claims with contextualised, verified outcomes.
- Consistency: reuse tokens and components before introducing variants.
- Accessibility by design: semantic HTML, keyboard operation, readable contrast and reduced motion.
- Responsive by default: test desktop, tablet, mobile and zoom.
- Maintainability: plain HTML, shared CSS and minimal JavaScript; avoid unnecessary dependencies.

## 2. Design tokens (implemented)

| Token | Value | Purpose |
|---|---|---|
| `--color-background` | `#F7F6F2` | Ivory page background |
| `--color-primary` | `#172C3A` | Navy text and strong surfaces |
| `--color-secondary` | `#536C7B` | Supporting text and interaction states |
| `--color-accent` | `#BC694B` | Terracotta for restrained visual emphasis |
| `--color-border` | `#D7DDE0` | Subtle dividers and borders |
| `--color-white` | `#FFFFFF` | Cards and reversed text |
| `--font-primary` | `"Inter", Arial, sans-serif` | Font stack |
| `--spacing-small` | `1rem` | Standard component spacing |
| `--spacing-medium` | `2rem` | Section spacing and grid gaps |
| `--spacing-large` | `4rem` | Generous layout gaps |
| `--content-width` | `1100px` | Maximum page content width |

At the default 16px root size, spacing tokens correspond to 16, 32 and 64px. Prefer rem for text and spacing. Inter is declared but font loading is not established by the supplied CSS; verify before relying on it.

Existing non-token values: hover surface `#E6EBED`; 4px button/image corners, 8px card corners, 16px portrait corners. These may become tokens later, not a requirement to refactor now.

### Accent colour usage

Terracotta provides restrained visual emphasis and establishes visual continuity with The Messy Middle newsletter. Navy remains the dominant colour.

Approved uses:

- Active navigation underlines.
- Capability card, About page, and Writing topic icons.
- Homepage impact card and engagement section top borders.
- The Messy Middle wordmark, subscription button border, and hover background.

Use `var(--color-accent)` rather than hard-coded hex values. For SVG icons, use the appropriate `stroke` or `color` property according to the existing component. Retain navy headings and primary actions, and the established body text colours. Avoid large accent backgrounds outside established components. Never rely on colour alone to communicate meaning. Validate contrast for functional elements. Do not introduce additional accent colours without reviewing the design system.

### Diagram-specific colours

Leadership `#7795AA`; innovation `#8E96B3`; delivery `#789D99`; transformation `#A5B3BA`; commercial `#BAA17C`. Circle fill opacity 0.22, stroke width 1.2. These are diagram accents, not a general colour-coding scheme for capability cards.

The diagram palette remains independent of the general accent token. Do not recolour diagrams solely to match the terracotta accent.

## 3. Typography

| Element | Implemented style |
|---|---|
| Body | 16px, line-height 1.6 |
| h1 | 2.5rem |
| h2 | 1.8rem |
| h3 | Browser/default or component-specific size |
| h1–h3 | Line-height 1.2 |
| Hero h1 | clamp(2rem, 3.5vw, 3rem), line-height 1.15 |
| Hero introduction | 1.25rem, weight 600, line-height 1.5 |
| Site name | 1.5rem, weight 700 |
| Navigation | 0.95rem, weight 500; current page 600 |
| Story company | 1.25rem, weight 700 |
| Story metric | 2.5rem, weight 700, line-height 1.2 |
| Story supporting text | 0.875rem; captions line-height 1.4, metric labels 1.5 |
| Story capability labels | 0.875rem, weight 500 |

Use one page h1, story/section h2 headings and subordinate h3 headings. Do not choose heading levels solely for visual size. Preserve readable paragraph lengths and avoid decorative typefaces except the existing Georgia quotation mark.

## 4. Layout and responsiveness

Header, main and footer use `width: min(100% - 2rem, var(--content-width))` and centred margins. Global border-box sizing. Images are block-level, constrained to their container with automatic height. Sections have 2rem bottom padding, reduced to 1rem at 600px and below.

Current CSS breakpoints: 900px (stack hero, two-column expertise grid, smaller impact figures); 600px (collapsed navigation, single-column expertise and impact grids). Recommendations currently resolve to two columns at all widths because of a later unscoped rule. Story and diagram grids have no mobile override in the supplied CSS.

Target behaviour (pending implementation/testing): collapse navigation before overflow; recommendations 3/2/1 columns as space permits; stack diagram and story layouts when columns become too narrow; ensure narrative/title precedes supporting evidence in logical reading order. Avoid horizontal scrolling. Scope header navigation rules to the main navigation rather than all nav elements.

## 5. Component catalogue

| Component | Existing selectors | Pattern |
|---|---|---|
| Header | `.site-name`, `.menu-toggle`, `#main-navigation` | Brand, page links, mobile toggle; current page via aria-current |
| Hero | `.hero`, `.hero-intro`, `.hero-actions`, `.hero-image` | Text and portrait, flex layout |
| Actions | `.hero-cta`, `.hero-cta-secondary` | Navy filled or outlined; 0.75rem × 1.5rem padding, 4px radius |
| Capability diagram | `.capability-layout`, `.capability-diagram`, `.capability-circle`, `.capability-label`, `.proposition-circle`, `.proposition-label` | Responsive SVG, five overlapping circles, central proposition |
| Capability cards | `.expertise-grid`, `.capability-card`, `.card-inner`, `.card-front`, `.card-back`, `.is-flipped` | White front, navy reverse, 8px radius, 1.5rem padding; accessible enhancement pending |
| Earlier expertise cards | `.expertise-card`, `.expertise-cta` | Existing CSS; check usage before removing |
| Homepage impact | `.impact-grid`, `.impact-card` | Navy cards, white text, prominent metric, 8px radius |
| Organisation logos | `.logo-viewport`, `.logo-grid`, `.logo-toggle`, `.logo-disclaimer`, `.is-paused` | 25s scrolling animation, pause controls, reduced-motion static layout |
| Recommendations | `.recommendations-grid`, `.recommendation` | White figure cards, italic blockquote, attribution separated by border |
| Contact CTA | `.contact-cta`, `.contact-cta-button`, `.engagement-models` | Navy centred section, white action, 8px radius, 650px paragraph maximum |
| Success stories | See section 6 | Alternating editorial layout |

Use native links for navigation and buttons for actions. Existing button classes have hover and focus-visible styles; test all other interactive controls and reversed surfaces. Avoid adding a new class merely to reproduce an existing style.

## 6. Success story component

Each article is a direct child of `.success-stories`, with a unique descriptive ID and two direct grid children. Odd stories use 1fr 2fr, even stories 2fr 1fr with explicit column placement. Evidence is white with 1rem padding and 8px radius. Narrative sits directly on ivory. Stories are separated by a border except the last.

```html
<article id="organisation-subject" class="success-story">
    <div class="story-evidence">
        <p class="story-company">Organisation</p>
        <p class="story-sector">Sector and context</p>
        <!-- Optional story-date -->
        <div class="story-metrics">
            <div class="story-metric">
                <p class="metric-value">Metric</p>
                <p class="metric-label">Meaning and timeframe</p>
            </div>
        </div>
        <!-- Optional figure.story-visual with image or chart and caption -->
    </div>
    <div class="story-narrative">
        <h2>Story title</h2>
        <h3>The challenge</h3>
        <p>Context and problem.</p>
        <h3>My approach</h3>
        <p>Responsibilities and contribution.</p>
        <h3>The outcome</h3>
        <p>Evidence and impact.</p>
        <p class="story-capabilities">Relevant capability names</p>
    </div>
</article>
```

The template reflects current DOM order; review reading order before launch. Do not add unrelated siblings inside the stories wrapper because nth-child controls alternation. Keep the contents navigation outside this wrapper. Replace whole articles, not partial nested fragments.

Metric groups: navy background, white text, 8px radius, 1rem padding and top margin. Multiple metrics separated by a slate line and 0.75rem spacing. Visual figures have 1.5rem top margin, images have 4px corners and subtle border. Captions provide context. Capability labels have a top divider and 1rem top padding.

Use exact capability names: Product & Engineering Leadership; Hands-on AI Innovation; Digital Product & Programme Delivery; Digital Transformation; Commercial Strategy & Growth. Associate only relevant capabilities. Bidirectional anchor links are planned, not yet implemented.

Page pattern: introduction, planned contents navigation, stories, final contact CTA. The last supplied work.html places CTA before stories; move only as an agreed change.

## 7. Data visualisation (proposed)

Prefer simple responsive SVG for small static charts; use HTML tables or text equivalents for underlying values. Use primary and secondary colours, subtle gridlines, direct labels and explicit units/time periods. Do not rely on colour alone. Use zero baselines for bar charts and distinguish missing data from zero. Avoid unnecessary animation, 3D effects and misleading scales. Give charts accessible names/descriptions and a meaningful figure caption. Compare like-for-like periods; distinguish throughput from productivity and avoid unsupported causal claims. Confirm publication permission for internal data. Establish shared chart classes with the first chart rather than inventing an unused library.

## 8. Accessibility and quality gates

Implemented CSS: visible focus for navigation and hero actions; logo hover/pause state and reduced-motion rules. Verify actual behaviour in HTML and JS.

Before publication:
- Check semantic landmarks, heading order, unique IDs, image alternatives, meaningful links and keyboard focus visibility.
- Test mobile menu with keyboard, touch and JavaScript disabled; keep navigation available without JS.
- Make flip cards progressively enhanced; both faces readable without JS, inactive face inert when enhanced, deliberate focus transfer and reduced-motion support.
- Make logos static without working pause controls; test pause and reduced motion.
- Test contrast on all surfaces, including links and focus indicators; target WCAG 2.2 AA (not a compliance claim).
- Test responsive layout, 200% zoom and narrow viewport reflow; check story reading order and chart labels.
- Verify metrics, image rights, testimonials and logo permissions before public deployment.
- Mobile navigation links must provide a minimum clickable height of 44px, without requiring an increase in text size.

## 9. AI-assisted development contract

1. Read this file and the current relevant HTML/CSS/JS before generating changes. Actual code is the source of truth for implementation; flag divergence from agreed standards.
2. Reuse tokens, selectors and component patterns. Propose new CSS only when necessary. No inline CSS or external dependencies without agreement.
3. Preserve existing content, IDs, functionality and layout unless explicitly changing them. Never invent evidence or silently change metrics.
4. Return complete replacement components with four-space indentation, matching the surrounding file. Specify exact start/end boundaries and destination file; provide separate CSS/JS changes and insertion locations.
5. Use semantic HTML, native controls and progressive enhancement. Explain new concepts when useful; avoid repetitive manual coding exercises.
6. Identify assumptions, risks and untested behaviour. Do not claim browser testing or accessibility compliance without evidence.
7. Review locally, test, then commit a working version to Git. Update this design system when a standard changes.

## 10. Maintenance backlog

The implementation observations below and in earlier sections include findings from v1.0. Reconcile them against the latest HTML, CSS, and JavaScript during testing and refactoring; do not assume all listed issues remain open.

- Replace remaining hard-coded terracotta values in newsletter styles with the shared accent token, where applicable. Verify accent contrast and consistency.

- Correct `.logo-grid img` invalid `max-width: : 180px;` declaration; verify intended logo sizing after correction.
- Consolidate duplicate `.recommendation`, `.recommendations-grid`, `.hero h1` and `.hero-intro` rules; preserve intended cascade.
- Repair responsive recommendations, story and diagram grids; review navigation breakpoint and scope.
- Review flip-card link contrast, focus, no-JS and reduced-motion behaviour; add missing reverse paragraph spacing if needed.
- Check font loading, unused legacy selectors, consistent formatting and duplicated section numbering.
- Build a local component preview page using shared CSS. Do not publish internal evidence or assume an unlinked page is private.
- Add chart styles when first chart is implemented; maintain a pre-launch test checklist.

No stylesheet changes are made by this document. Update the version when standards change.

## Version history

- v1.0 · 1 December 2026: Initial design system and implementation audit.
- v1.1 · 4 December 2026: Added the shared terracotta accent token and usage guidelines, retained the diagram-specific palette, and documented the need to reconcile earlier implementation observations during refactoring.

