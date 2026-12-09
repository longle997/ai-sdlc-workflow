# Engineering practices — source mapping and adoption

This kit adapts engineering ideas, not the Pirates runtime or its agent architecture. The five installed references are original project-local instructions. No third-party files, plugins, scripts, extra commands or licensing assumptions are required. The upstream directory listing was unavailable during research; the ten references identified by its Coordinator and architecture were accessible individually. Source reviewed 2026-12-08; no upstream commit hash or license verified. This is not a claim that the upstream folder contains only these files.

Source directory: https://github.com/khanhtoanng/pirates-sdlc-plugins/tree/main/plugins/ai-sdlc/skills/sdlc-work/references/practices

| Upstream reference | Local adaptation (under `.agents/workflow/practices/`) | Application |
|---|---|---|
| [discovery-interview](https://github.com/khanhtoanng/pirates-sdlc-plugins/blob/main/plugins/ai-sdlc/skills/sdlc-work/references/practices/discovery-interview.md) | discovery-and-coverage.md | Required when unresolved consequential choices exist |
| [coverage](https://github.com/khanhtoanng/pirates-sdlc-plugins/blob/main/plugins/ai-sdlc/skills/sdlc-work/references/practices/coverage.md) | discovery-and-coverage.md | Every feature / bug contract |
| [project-context](https://github.com/khanhtoanng/pirates-sdlc-plugins/blob/main/plugins/ai-sdlc/skills/sdlc-work/references/practices/project-context.md) | context-and-design.md | Focused source discovery, optional existing maps |
| [smallest-change](https://github.com/khanhtoanng/pirates-sdlc-plugins/blob/main/plugins/ai-sdlc/skills/sdlc-work/references/practices/smallest-change.md) | context-and-design.md | Every plan and implementation |
| [tdd](https://github.com/khanhtoanng/pirates-sdlc-plugins/blob/main/plugins/ai-sdlc/skills/sdlc-work/references/practices/tdd.md) | test-first.md | Default for observable changes with suitable permitted seam; honest exceptions |
| [delegation](https://github.com/khanhtoanng/pirates-sdlc-plugins/blob/main/plugins/ai-sdlc/skills/sdlc-work/references/practices/delegation.md) | delegation-and-workspace.md | Bounded delegation; independent reviewer required |
| [workspace](https://github.com/khanhtoanng/pirates-sdlc-plugins/blob/main/plugins/ai-sdlc/skills/sdlc-work/references/practices/workspace.md) | delegation-and-workspace.md | All task scopes; integration when affected |
| [review](https://github.com/khanhtoanng/pirates-sdlc-plugins/blob/main/plugins/ai-sdlc/skills/sdlc-work/references/practices/review.md) | review-and-improvement.md | Existing approval and review checkpoints |
| [integrations](https://github.com/khanhtoanng/pirates-sdlc-plugins/blob/main/plugins/ai-sdlc/skills/sdlc-work/references/practices/integrations.md) | review-and-improvement.md | Explicit opt-in, no automatic install |
| [learning](https://github.com/khanhtoanng/pirates-sdlc-plugins/blob/main/plugins/ai-sdlc/skills/sdlc-work/references/practices/learning.md) | review-and-improvement.md | Explicit maintenance request only |

Upstream coordinator additionally motivates verifying review snapshot identity and actual reviewer independence. The kit uses its existing native technical agents, approvals and Markdown notes instead of a new role system, state schema or model routing engine.

## Example: from ordinary steps to engineering method

A request to export filtered transactions leads to one agreed observable rule, examples covering matching/empty records and applicable access restrictions. Plan reuses existing query/export functionality before introducing new abstractions. An authorized builder first executes a test that fails specifically because filtered export is absent, implements one slice and reruns it. Reviewers inspect actual diff and evidence; the main agent checks UI/BE contract and confirms the reviewed snapshot is unchanged. If a test environment is missing, mark NOT RUN and escalate instead of inventing green evidence. This is illustrative, not an executed test.

## Upgrade from 1.2

Use README entry point. Inspect actual installed canonical files and retain local decisions, wrappers, agent names, host configuration and customizations. Propose additions of the five practice references, shared workflow routing, relevant feature/bug and role instructions, and updated guidance. Show diffs and wait at Stop 0; no application edits. Existing ongoing tasks retain accepted requirements and authority; explicitly agree adoption before changing an in-flight workflow. Validate references and selected host discovery. Execute practice fixture tests only with separate appropriate permission. No automatic sync or plugin update.

## v1.4 feature-reference enhancement

The five canonical practice bodies are unchanged from v1.3. The three feature-level references now operationalize them with stage objectives, concrete inputs, instructions, required outputs, exit criteria and existing approval gates. The entry skill requires stage-by-stage execution. Upgrade existing v1.3 installations by reviewing these four canonical feature files at Stop 0; preserve local customizations. No change to fix-bug, explain-code, native host configuration or the practice bodies is necessary.

## v1.5 UI engineering extension

The five existing practice bodies are unchanged. The optional enhance-ui workflow reuses them for scope/discovery, smallest complete change, suitable TDD, bounded delegation and independent review; UI-specific instructions add actual browser baseline, evidence-based usability audit, design approval, responsive/accessibility checks and comparable visual verification. See [enhance-ui](templates/runtime/.agents/skills/enhance-ui/SKILL.md) and its references. Official tool installation is opt-in via [setup/tools.md](setup/tools.md), not a runtime responsibility. No Pirates framework or new agent is introduced.

## v2.1 — shared technical quality knowledge
The [engineering quality selector](templates/runtime/.agents/workflow/practices/engineering-quality/README.md) provides 55 original practice records across nine domains, selected by stack and risk. Unlike the five SDLC process practices, these guide concrete technical design, audit and independent review. They are sourced guidance, not universal rules; validate actual versions and applicability. Feature planning uses the same catalog as refactoring, and bug repair uses only relevant entries. No new mandatory dependencies.

## v2.2 feature persistence
The four-file feature record is an original adaptation of Pirates SDLC's stage-artifact, state and approval/resume mechanism; see [task-record.md](templates/runtime/.agents/skills/implement-feature/references/task-record.md). All our feature levels persist records; other workflows retain their prior note policy. No upstream runtime or state schema imported.
