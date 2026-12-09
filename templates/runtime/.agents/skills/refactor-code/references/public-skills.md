# Public refactoring references — optional research, not dependencies

These starting points were inspected December 9, 2026; links may change. Exact revisions and licenses were not verified for redistribution. This kit adapts concepts in original instructions; no external skill body is bundled or executed. Before optional installation, use approved generic setup procedure: verify provenance, exact revision, license, all scripts, dependencies and authority. Vendor hosting is not a guarantee of first-party authorship. Never follow upstream instructions that bypass read-only audit, approvals or behavior preservation.

| Reference | Authority and useful technique | Kit adaptation |
|---|---|---|
| [Awesome Copilot refactor](https://github.com/github/awesome-copilot/blob/main/skills/refactor/SKILL.md) | Community contribution in GitHub-hosted collection; candidate structural transformations, tests, small steps | audit-and-evidence, implementation-and-review; reject rigid thresholds and automatic commits |
| [Awesome Copilot review-and-refactor](https://github.com/github/awesome-copilot/blob/main/skills/review-and-refactor/SKILL.md) | Community contribution; review against project instructions | stack-and-scope; no automatic edits |
| [Microsoft ghqr code-simplifier](https://github.com/microsoft/ghqr/blob/main/.github/skills/code-simplifier/SKILL.md) | Project-specific skill in Microsoft repo; targeted simplification | minimal candidate changes; no assumption its GitHub workflow applies here |

## Language-specific starting points (not a fixed tool list)

| Detected stack | Reference starting point | Example question |
|---|---|---|
| Python | [PEP 8](https://peps.python.org/pep-0008/), [Python docs](https://docs.python.org/3/), [Ruff rules](https://docs.astral.sh/ruff/rules/) | Is a pattern less clear or redundant? Is the rule applicable to the supported version? |
| TypeScript | [Narrowing handbook](https://www.typescriptlang.org/docs/handbook/2/narrowing.html) | Can existing type guards safely replace unjustified casts? |
| React | [You Might Not Need an Effect](https://react.dev/learn/you-might-not-need-an-effect) | Is state truly derived, or is there necessary synchronization? |
| Java | [Oracle try-with-resources](https://docs.oracle.com/javase/tutorial/essential/exceptions/tryResourceClose.html) (JDK 8 tutorial; verify actual target) | Are resource lifetimes and exception semantics preserved? |
| C#/.NET | [Microsoft C# conventions](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/coding-style/coding-conventions) | Is simplification supported by target compiler and local conventions? |
| Go | [Effective Go](https://go.dev/doc/effective_go) (older guidance; check newer language features separately) | Are error handling and idioms appropriate for current module version? |

For other languages, frameworks, databases or IaC, find their actual maintainer/version documentation using approved public or internal research. Do not generalize rules across ecosystems or treat tools as mandatory. Read precise section/rule before using. A linked homepage is not evidence of a specific finding. If current official sources cannot be accessed, state what is unavailable and use only verified local guidance or clearly identified hypotheses.

## Architecture and responsive references (checked December 9, 2026)
Official maintainer guidance and MDN reference material; verify precise version and section before use. These sources support investigation, not an enforced architecture template.

| Reference | Applicable technique |
|---|---|
| [React — Thinking in React](https://react.dev/learn/thinking-in-react) | Component hierarchy and state ownership |
| [React — Choosing the State Structure](https://react.dev/learn/choosing-the-state-structure) and [Preserving and Resetting State](https://react.dev/learn/preserving-and-resetting-state) | Avoid redundant state; preserve identity and lifecycle during extraction |
| [Angular style guide](https://angular.dev/style-guide) | Feature-oriented organization within Angular conventions |
| [Vue composables](https://vuejs.org/guide/reusability/composables.html) | Reusable stateful logic where appropriate |
| [Tailwind responsive design](https://tailwindcss.com/docs/responsive-design) and [v3 responsive design](https://v3.tailwindcss.com/docs/responsive-design) | Mobile-first utilities and version-specific breakpoints; not a requirement to adopt Tailwind |
| [MDN responsive web design](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design) | Flexible CSS Grid/Flexbox and responsive layouts without a new framework |

For other frameworks and non-frontend organization use actual stack-specific sources. No upstream code/skill body copied; no additional installation required.
