# Language idioms and correctness

Use only applicable entries. These are original engineering audit prompts informed by linked maintainer/standards guidance, not quotations or universal requirements. Resolve the exact source section and supported version before asserting applicability. Unless a binding standard, safety invariant or project rule requires it, treat the technique as guidance; evidence and verification are project-specific.

## LANG-01 — Use clear idiomatic iteration and suitable standard collections
- **Applicability:** Python; match supported version.
- **Evidence signal:** Repeated lookups, manual collection loops or opaque comprehensions.
- **Technique:** Use clear idiomatic iteration and suitable standard collections.
- **Exceptions / trade-offs:** Preserve order, evaluation count, custom mapping behavior and readability.
- **Verification:** Representative input/output and edge tests.
- **Source:** <https://docs.python.org/3/tutorial/> · <https://peps.python.org/pep-0008/>

## LANG-02 — Catch actionable exception types
- **Applicability:** Python; resource and exception handling.
- **Evidence signal:** Broad except hides failure; cleanup skipped on exception.
- **Technique:** Catch actionable exception types; preserve causes; use context-managed resources when appropriate.
- **Exceptions / trade-offs:** Improved exceptional cleanup is a behavior change if previously different; separate it.
- **Verification:** Success, exception, cleanup and propagation tests.
- **Source:** <https://docs.python.org/3/tutorial/errors.html>

## LANG-03 — Give concurrent tasks explicit lifetime and propagate cancellation
- **Applicability:** Python async; TaskGroup available from 3.11.
- **Evidence signal:** Unowned tasks or swallowed cancellation; blocking operations on event loop.
- **Technique:** Give concurrent tasks explicit lifetime and propagate cancellation; choose compatible APIs.
- **Exceptions / trade-offs:** Task groups change failure and cancellation semantics; do not substitute blindly.
- **Verification:** Cancellation, timeout, concurrent failure and cleanup tests.
- **Source:** <https://docs.python.org/3/library/asyncio-task.html>

## LANG-04 — Use narrowing, discriminated unions and explicit boundary types where suitable
- **Applicability:** TypeScript; match compiler and tsconfig.
- **Evidence signal:** Unnecessary any or assertions bypass checked types.
- **Technique:** Use narrowing, discriminated unions and explicit boundary types where suitable.
- **Exceptions / trade-offs:** External JSON still needs runtime validation; stricter types may be a migration.
- **Verification:** Typecheck, invalid data and existing caller tests.
- **Source:** <https://www.typescriptlang.org/docs/handbook/2/narrowing.html>

## LANG-05 — Use try-with-resources for owned AutoCloseable resources where compatible
- **Applicability:** Java; try-with-resources since Java 7.
- **Evidence signal:** Close calls can be skipped or mask failures.
- **Technique:** Use try-with-resources for owned AutoCloseable resources where compatible.
- **Exceptions / trade-offs:** Preserve suppressed exceptions and ownership; changed failure semantics separate.
- **Verification:** Compile with target JDK; test close and exception paths.
- **Source:** <https://docs.oracle.com/javase/tutorial/essential/exceptions/tryResourceClose.html>

## LANG-06 — Use project conventions and supported idioms
- **Applicability:** C#/.NET; match language version.
- **Evidence signal:** Unclear names, unnecessary complexity, inconsistent nullable handling.
- **Technique:** Use project conventions and supported idioms; communicate null contracts.
- **Exceptions / trade-offs:** Microsoft sample conventions are guidance, not mandatory project style.
- **Verification:** Build, nullable/analyzer checks and behavioral tests.
- **Source:** <https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/coding-style/coding-conventions>

## LANG-07 — Use idiomatic control flow, explicit error handling and standard formatting
- **Applicability:** Go; match go.mod/toolchain.
- **Evidence signal:** Ignored actionable errors or unnecessarily elaborate constructs.
- **Technique:** Use idiomatic control flow, explicit error handling and standard formatting.
- **Exceptions / trade-offs:** Effective Go is older guidance; supplement with version-specific docs.
- **Verification:** go test and configured vet/lint; error paths.
- **Source:** <https://go.dev/doc/effective_go>

## LANG-08 — Represent recoverable errors explicitly and propagate or handle at the right boundary
- **Applicability:** Rust; match edition and MSRV.
- **Evidence signal:** Unconditional unwrap/panic on recoverable external failure.
- **Technique:** Represent recoverable errors explicitly and propagate or handle at the right boundary.
- **Exceptions / trade-offs:** A proven invariant can justify panic; changing panic semantics is not pure refactor.
- **Verification:** cargo check/test under MSRV; failure path.
- **Source:** <https://doc.rust-lang.org/book/ch09-00-error-handling.html>
