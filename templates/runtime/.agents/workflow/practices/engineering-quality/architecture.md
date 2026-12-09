# Architecture and maintainability

Use only applicable entries. These are original engineering audit prompts informed by linked maintainer/standards guidance, not quotations or universal requirements. Resolve the exact source section and supported version before asserting applicability. Unless a binding standard, safety invariant or project rule requires it, treat the technique as guidance; evidence and verification are project-specific.

## ARC-01 — Group cohesive business capabilities, expose narrow interfaces, preserve dependency direction
- **Applicability:** Feature/module boundaries; any modular application.
- **Evidence signal:** Unrelated responsibilities change together; cycles or deep cross-feature imports.
- **Technique:** Group cohesive business capabilities, expose narrow interfaces, preserve dependency direction.
- **Exceptions / trade-offs:** No universal folder structure; avoid service extraction for its own sake.
- **Verification:** Before/after trees and dependency edges; build, callers and contract tests.
- **Source:** <https://angular.dev/style-guide> · <https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/>

## ARC-02 — Choose the simplest architecture that meets actual isolation, scaling and ownership needs
- **Applicability:** Application architecture; distributed or layered systems.
- **Evidence signal:** New layer/service adds network hops without a demonstrated need.
- **Technique:** Choose the simplest architecture that meets actual isolation, scaling and ownership needs.
- **Exceptions / trade-offs:** Microservices add operational and consistency costs; a modular monolith may suffice.
- **Verification:** Compare alternatives and deployment/failure boundaries; integration tests.
- **Source:** <https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/>

## ARC-03 — Extract only a coherent shared responsibility with a stable interface
- **Applicability:** Reusable modules, especially infrastructure.
- **Evidence signal:** Repeated implementations of the same invariant; divergent fixes.
- **Technique:** Extract only a coherent shared responsibility with a stable interface.
- **Exceptions / trade-offs:** Similar syntax may represent different business rules; avoid speculative abstractions.
- **Verification:** Compare consumers, invariants and tests; check dependency direction.
- **Source:** <https://developer.hashicorp.com/terraform/tutorials/modules/pattern-module-creation>

## ARC-04 — Separate pure decisions from effectful adapters where that improves cohesion and testing
- **Applicability:** General design; project-specific heuristic.
- **Evidence signal:** Business logic inseparable from IO or presentation; difficult deterministic tests.
- **Technique:** Separate pure decisions from effectful adapters where that improves cohesion and testing.
- **Exceptions / trade-offs:** Do not add an interface per class or a layer per CRUD action.
- **Verification:** Test pure logic and adapter contracts; inspect before/after tree.
- **Source:** <https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/> · <https://learn.microsoft.com/en-us/dotnet/core/testing/unit-testing-best-practices>

## ARC-05 — Keep contract stable
- **Applicability:** Public interfaces and compatibility; HTTP APIs.
- **Evidence signal:** Consumers rely on field names, order, error responses or public symbols.
- **Technique:** Keep contract stable; isolate internal changes and document actual interface changes.
- **Exceptions / trade-offs:** Breaking contracts require a separately approved change and migration.
- **Verification:** Consumer/producer tests, import search and compatibility review.
- **Source:** <https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design>

## ARC-06 — Follow project formatter and meaningful names
- **Applicability:** Code style; detected language and local conventions.
- **Evidence signal:** Unclear names, inconsistent layout or hidden side effects.
- **Technique:** Follow project formatter and meaningful names; simplify control flow where behavior permits.
- **Exceptions / trade-offs:** Style alone rarely justifies a large diff; no line-count quotas.
- **Verification:** Configured lint/format check and unchanged behavior.
- **Source:** <https://peps.python.org/pep-0008/> · <https://go.dev/doc/effective_go>
