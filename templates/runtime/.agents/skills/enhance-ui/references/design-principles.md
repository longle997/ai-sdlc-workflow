# U2 — evidence-based UI/UX audit and design principles

## Objective

Identify problems that affect the requested user's ability to complete a task. Evaluate rendered baseline first, then inspect source to explain causes. Do not redesign by taste alone. Read discovery-and-coverage and context-and-design practices. Separate observed problem, suspected code cause, recommendation and aesthetic preference. A design preference is not a defect unless agreed as a goal.

## Audit procedure

1. Reconstruct the actual user flow: entry, key action, feedback, completion, recovery. Note unnecessary steps, ambiguous labels, accidental destructive actions and unclear results. Use evidence from the specific screen and state, not broad claims.
2. Evaluate hierarchy: can user identify page purpose, primary action, critical data and next step? Group related information; avoid competing primary CTAs. Check density, scan order, alignment, readable typography, semantic headings, contrast and spacing. Use meaningful color, not color alone. Preserve useful content; don't hide essential controls for visual simplicity.
3. Evaluate consistency: find existing components, variants, tokens, patterns, breakpoints and interaction conventions. Prefer reuse to new libraries, one-off styles, duplicate components or speculative abstractions. Look for actual repeated problems before proposing global token changes; shared component edits require broader regression scope.
4. Apply usability heuristics: clear system status, familiar language, user control/undo or confirmation, consistent behavior, prevention of mistakes, recognition over recall, efficient common tasks, minimal irrelevant content, understandable recovery and accessible help when needed. Not every heuristic applies to every screen. Use evidence rather than inventing scores.
5. Evaluate responsiveness/accessibility using [responsive-accessibility.md](responsive-accessibility.md). Consider keyboard/screen-reader semantics, focus, touch targets, reflow and long text. Distinguish genuine usability risk from aesthetic preference.
6. Check relevant loading/empty/error/success and pending/disabled states; no silent failure, accidental duplicate submissions or stale data. Evaluate perceived responsiveness, layout shifts and slow/failed requests only with actual observations. Do not claim performance metric improvements from appearance alone.
7. Locate relevant component/CSS/token/source paths and line ranges. Trace shared consumers and state/contract dependencies; distinguish confirmed source cause from hypothesis. No source edits. Identify smallest complete change and alternatives when consequential.

## Findings template

| ID | Severity | Evidence / route / state | Observed issue and user impact | Source cause / confidence | Recommendation | Scope |
|---|---|---|---|---|---|---|
| UI-01 | high/medium/low | B-01 + actual measurement | observed, not guessed | file:line or unknown | proposed change | paths/journeys |

Severity: critical = task blocked, data loss or serious accessibility/safety issue; high = significant barrier or recurrent task failure; medium = meaningful friction with workaround; low = polish/consistency; preference = subjective direction requiring agreement. Justify severity and avoid inflating. Prioritize user impact, frequency, risk and cost; if frequency unknown state assumption. Separate actual current defects from new requested improvements. Mark NOT OBSERVED / UNVERIFIED for unavailable evidence. Do not claim full WCAG conformance from sampling.

## Design principles for recommendations

- Preserve branding, established UX conventions and existing business behavior; use current design tokens/components unless approved change.
- Prefer clear primary action, meaningful grouping, progressive disclosure for secondary details, consistent spacing/type scale and accessible semantics. Avoid decorative gradients/cards/animations solely because trendy; use motion sparingly and respect reduced motion.
- Optimize responsive behavior and task completion, not merely desktop screenshot appearance. Consider localization, long content, theme and error states.
- Make changes reversible and bounded. If a layout or component pattern already works elsewhere, reuse it. If material alternative exists, describe trade-off in actual user terms.

## Exit criteria

Prioritized, source-linked findings with actual browser evidence, user impact, proposed direction and uncertainty. No code edits. If only subjective preference exists, present as optional choice, not observed defect. If baseline incomplete, label partial and do not fabricate missing findings.

Reference: Nielsen Norman Group usability heuristics, https://www.nngroup.com/articles/ten-usability-heuristics/ ; W3C WCAG 2.2, https://www.w3.org/TR/WCAG22/ . Apply project standards first where stricter.
