# Frontend, accessibility and responsive design

Use only applicable entries. These are original engineering audit prompts informed by linked maintainer/standards guidance, not quotations or universal requirements. Resolve the exact source section and supported version before asserting applicability. Unless a binding standard, safety invariant or project rule requires it, treat the technique as guidance; evidence and verification are project-specific.

## FE-01 — Decompose by responsibility, reuse meaningful UI primitives and compose at page level
- **Applicability:** React or component UI; match framework.
- **Evidence signal:** Page combines independent rendering, state and effect responsibilities.
- **Technique:** Decompose by responsibility, reuse meaningful UI primitives and compose at page level.
- **Exceptions / trade-offs:** Do not extract every element; preserve component identity and state.
- **Verification:** Component tree, event and state tests, comparable browser captures.
- **Source:** <https://react.dev/learn/thinking-in-react>

## FE-02 — Keep state at appropriate owner
- **Applicability:** React state.
- **Evidence signal:** Duplicated or contradictory state and derivable values synchronized by effect.
- **Technique:** Keep state at appropriate owner; compute derived values during rendering when pure.
- **Exceptions / trade-offs:** Effects synchronize external systems; preserve timing where observable.
- **Verification:** State transitions, rerender and user-flow tests.
- **Source:** <https://react.dev/learn/choosing-the-state-structure> · <https://react.dev/learn/you-might-not-need-an-effect>

## FE-03 — Use Angular feature organization or Vue composables for cohesive reusable behavior
- **Applicability:** Angular or Vue; framework-specific.
- **Evidence signal:** Mixed unrelated feature files or repeated stateful logic.
- **Technique:** Use Angular feature organization or Vue composables for cohesive reusable behavior.
- **Exceptions / trade-offs:** Do not apply React hooks to other frameworks; preserve lifecycle.
- **Verification:** Imports, lifecycle tests and rendered interaction.
- **Source:** <https://angular.dev/style-guide> · <https://vuejs.org/guide/reusability/composables.html>

## FE-04 — Use existing design system and mobile-first responsive primitives
- **Applicability:** Web layout; Tailwind only if present/approved.
- **Evidence signal:** Fixed widths, duplicated media queries, overflow or inconsistent breakpoints.
- **Technique:** Use existing design system and mobile-first responsive primitives; Tailwind variants when chosen.
- **Exceptions / trade-offs:** Native CSS Grid/Flexbox valid; framework adoption separate; verify project breakpoints.
- **Verification:** Real browser at narrow/wide and breakpoint edges; overflow and interaction checks.
- **Source:** <https://tailwindcss.com/docs/responsive-design>

## FE-05 — Use semantic controls, meaningful names, accessible focus and contrast
- **Applicability:** Web UI; applicable WCAG version/level.
- **Evidence signal:** Inaccessible names, missing keyboard/focus support, weak contrast or poor reflow.
- **Technique:** Use semantic controls, meaningful names, accessible focus and contrast; evaluate relevant criteria.
- **Exceptions / trade-offs:** Automated tests do not establish full conformance; honor criterion exceptions.
- **Verification:** Keyboard, focus, screen-reader where available, contrast/reflow evidence.
- **Source:** <https://www.w3.org/WAI/WCAG22/quickref/>

## FE-06 — Measure bottleneck
- **Applicability:** Vue and frontend performance; measurement available.
- **Evidence signal:** Large initial payload or expensive repeated renders.
- **Technique:** Measure bottleneck; consider lazy loading or avoiding unnecessary component abstraction.
- **Exceptions / trade-offs:** Do not memoize or split blindly; loading/error behavior may change.
- **Verification:** Comparable bundle/trace and interaction tests; report unmeasured claims.
- **Source:** <https://vuejs.org/guide/best-practices/performance>

## FE-07 — Test visible behavior with stable user-facing locators and appropriate waiting
- **Applicability:** Browser-tested UI.
- **Evidence signal:** Assertions tied to brittle DOM structure or fixed sleeps.
- **Technique:** Test visible behavior with stable user-facing locators and appropriate waiting.
- **Exceptions / trade-offs:** Use explicit test IDs when meaningful; keep tests isolated.
- **Verification:** Existing user journey and relevant failure/loading states.
- **Source:** <https://playwright.dev/docs/best-practices>
