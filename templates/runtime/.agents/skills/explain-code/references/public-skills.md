# Public skills — provenance and safe reuse

This kit uses independently authored, adapted techniques from the public sources below. These are reference inputs, not installed dependencies or runtime commands. Reviewed 2026-12-09 from public source on the default/main branch (exact upstream commit not established). The four Microsoft Deep Wiki skill headers declare MIT and version 1.0.0; the other skill-specific license terms must be checked at the exact revision before optional redistribution or installation. Do not infer approval from a public GitHub URL or maintainer identity.

| Public source | Technique adapted in this kit | Integration decision |
|---|---|---|
| [Microsoft wiki-qa](https://github.com/microsoft/skills/blob/main/.github/plugins/deep-wiki/skills/wiki-qa/SKILL.md) | Local evidence, citations, focused diagrams | code-investigation, simple, explanation-quality |
| [Microsoft wiki-researcher](https://github.com/microsoft/skills/blob/main/.github/plugins/deep-wiki/skills/wiki-researcher/SKILL.md) | Follow actual implementations, investigate through multiple lenses, qualify gaps | code-investigation, technical; depth scaled to request |
| [Microsoft wiki-page-writer](https://github.com/microsoft/skills/blob/main/.github/plugins/deep-wiki/skills/wiki-page-writer/SKILL.md) | Purpose before details, progressive explanation, diagram and citation checks | technical, diagram-generation; no wiki file creation |
| [Microsoft wiki-onboarding](https://github.com/microsoft/skills/blob/main/.github/plugins/deep-wiki/skills/wiki-onboarding/SKILL.md) | Tailor explanation to audience, build understanding incrementally | simple and technical; no onboarding file bundle |
| [GitHub doc-and-modernize](https://github.com/github/awesome-copilot/blob/main/skills/doc-and-modernize/SKILL.md) | Local snapshot identity and evidence-based architecture analysis | code-investigation, explanation-quality; no modernization plan or execution |
| [Microsoft architecture-diagram](https://github.com/microsoft/github-copilot-modernization/blob/main/plugins/github-copilot-modernization/skills/architecture-diagram/SKILL.md) | Separate overview and detailed relationships, careful diagram syntax | diagram-generation; no assessment directory or modernization workflow |
| [Graphify](https://github.com/Graphify-Labs/graphify) | Targeted graph-assisted code discovery | Reuse existing approved installation/index, read-only local queries only |
| [Mermaid CLI](https://github.com/mermaid-js/mermaid-cli) | Optional local diagram rendering | Separate artifact request; centralized setup if approved |
| [GitHub Excalidraw diagram generator](https://github.com/github/awesome-copilot/blob/main/skills/excalidraw-diagram-generator/SKILL.md) | Diagram type selection and optional editable artifact | Reference only; optional separately approved skill, not default |

## Integration contract

All core adapted methods ship locally as our canonical references; no Deep Wiki plugin, wiki coordinator or separate upstream subagents are required. Do not fetch or activate public skills during daily explain-code. In particular, upstream instructions for wiki output, multi-turn investigations, mandatory diagram/citation counts, modernization, external lookups, .env inspection and artifact writes do not apply. Our scope and read-only boundaries prevail; organizational/host policy remains binding.

If the developer explicitly selects an upstream skill for additional local reuse at setup, follow the centralized tools installation procedure. Require allowlisted owner/repository, exact commit/tag resolved to a commit, reviewed license/notices and dependencies, checksum or content verification, destination and host compatibility. Read it as supporting reference only; no auto-activation or native registration by default, and no imported plugin/agent/config/scripts unless separately approved. Record provenance and reviewed safe subset. Skip or reject any capability incompatible with read-only use; do not modify vendor source to silently remove restrictions. A missing optional upstream skill does not block explain-code, because the adapted practices are already local.

Graphify and optional renderer are executable tools; only use their approved capabilities and respect actual side effects. A tool's name, upstream skill, README or command being available is not proof it was used or that it ran safely. No upload of source or diagrams. Default explanation is delivered in chat, not saved to the project.
