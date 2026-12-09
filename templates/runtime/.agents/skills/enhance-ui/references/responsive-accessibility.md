# Responsive and accessibility engineering — U2, U4 and U5

## Scope

Use the project's agreed accessibility target (recommend WCAG 2.2 AA for web) and supported device/browser matrix. This is a scoped engineering review, not an accessibility certification. Evaluate applicable criteria with actual DOM/visual/interaction evidence. Run only safe approved checks; avoid new dependencies during runtime.

## Responsive behavior

- Check actual CSS viewport dimensions and reflow at supported widths (suggest 390, 768, 1440 CSS px, plus 320 CSS px width where relevant). Resize through breakpoints, inspect content after reflow, and test orientations/zoom where required. Check document scrollWidth vs clientWidth, clipped controls, fixed headers/footers, sticky overlays, dialog viewport fit and intentional nested scroll containers. Data tables may legitimately need two-dimensional scrolling; ensure other content reflows and table access remains usable. Do not hide horizontal overflow to mask clipping.
- Check long labels, localized text, large data, empty/loading/error states, images, responsive typography, safe padding and readable density. Confirm navigation and primary actions remain available. Touch emulation is limited; explicitly distinguish actual physical device testing.
- Measure interactive hit regions, not just icon dimensions. WCAG 2.2 AA 2.5.8 generally requires 24x24 CSS px or applicable spacing/other exceptions. A 44x44 CSS px practical touch-target goal aligns with enhanced AAA 2.5.5 (with exceptions); do not mislabel it AA. Use agreed project target and separate destructive actions to reduce accidental taps. Check real target size, spacing, pointer/keyboard behavior.

## Accessibility

- Semantic structure: use meaningful landmarks, heading hierarchy, buttons vs links, labels and accessible names, table headers and form instructions. Inspect accessibility tree/DOM, verify icon-only actions have a meaningful name. Avoid adding ARIA where native semantics suffice.
- Keyboard: navigate using Tab/Shift+Tab, activate controls, Escape for relevant dialogs, check logical order, visible unobscured focus, modal focus management and return focus. Check no keyboard trap. Verify relevant screen-reader announcements/accessible name when tools allow; do not claim screen-reader test if not run.
- Contrast: measure actual foreground/background for normal text (AA generally 4.5:1; large text 3:1), relevant non-text UI indicators (generally 3:1), and states; respect criteria exceptions. Do not infer contrast ratio from color impression. Avoid using color alone for meaning; use labels or icons. Consider gradients/transparency/state backgrounds. Record method and measurement.
- Forms and feedback: error messages identify field and remedy, programmatic association, required state, status feedback and validation. Check zoom/text scaling and reduced motion if relevant. Don't rely solely on placeholder text or toast that disappears before users can read.
- Run existing configured accessibility automation if available (e.g. axe); report actual violations and scope. Automated checks cannot replace keyboard, visual and user-flow checks. If no runner, use approved manual browser checks, report gaps. No new install without setup approval.

## Evidence matrix

| AC / criterion | Viewport / state | Check method | Baseline | After | Result / exception |
|---|---|---|---|---|---|
| AC-01 / reflow | actual | measured scroll dimensions + screenshot | actual | actual | PASS / FAIL / NOT RUN / N/A / UNVERIFIED |

Record any WCAG exception with its rationale, not a generic exemption. Mark nonapplicable checks explicitly. If a required check unavailable, block readiness or record explicit policy-compatible exception without converting it to PASS. No claims of blanket compliance.

Sources: https://www.w3.org/TR/WCAG22/ ; https://www.w3.org/WAI/WCAG22/Understanding/reflow ; https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum ; https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced ; https://playwright.dev/docs/accessibility-testing .
