# Testing and regression protection

Use only applicable entries. These are original engineering audit prompts informed by linked maintainer/standards guidance, not quotations or universal requirements. Resolve the exact source section and supported version before asserting applicability. Unless a binding standard, safety invariant or project rule requires it, treat the technique as guidance; evidence and verification are project-specific.

## TEST-01 — Test stable behavior with clear setup, action and expected outcome
- **Applicability:** Unit tests; any supported test runner.
- **Evidence signal:** Tests assert private implementation rather than observable result.
- **Technique:** Test stable behavior with clear setup, action and expected outcome.
- **Exceptions / trade-offs:** Do not remove meaningful internal assertions for critical invariants; choose appropriate level.
- **Verification:** Test fails for intended regression; pure refactor stays green.
- **Source:** <https://learn.microsoft.com/en-us/dotnet/core/testing/unit-testing-best-practices>

## TEST-02 — Use meaningful parameterized cases and isolated fixtures
- **Applicability:** Python pytest; analogous features in other runners.
- **Evidence signal:** Duplicated case setup or missing edge combinations.
- **Technique:** Use meaningful parameterized cases and isolated fixtures.
- **Exceptions / trade-offs:** Do not obscure distinct behaviors in giant parameter table.
- **Verification:** Run selected cases and inspect failures.
- **Source:** <https://docs.pytest.org/en/stable/how-to/parametrize.html>

## TEST-03 — Use isolated data and user-visible locators/assertions
- **Applicability:** Browser integration tests.
- **Evidence signal:** Shared state or fixed wait makes tests flaky.
- **Technique:** Use isolated data and user-visible locators/assertions; wait for observable conditions.
- **Exceptions / trade-offs:** External dependencies may need approved fixtures; no false passing retries.
- **Verification:** Repeat targeted journey and inspect actual trace if flaky.
- **Source:** <https://playwright.dev/docs/best-practices>

## TEST-04 — Exercise explicit allowed/denied combinations for applicable roles/resources
- **Applicability:** Authorization and access-control tests.
- **Evidence signal:** Only happy path or administrator covered.
- **Technique:** Exercise explicit allowed/denied combinations for applicable roles/resources.
- **Exceptions / trade-offs:** Avoid exposing real customer data; fixture permissions must be representative.
- **Verification:** Run positive and negative access matrix.
- **Source:** <https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Testing_Automation_Cheat_Sheet.html>

## TEST-05 — Verify actual producer/consumer contract and representative failures
- **Applicability:** Contracts crossing component/root boundaries.
- **Evidence signal:** All isolated unit tests pass while integration unverified.
- **Technique:** Verify actual producer/consumer contract and representative failures.
- **Exceptions / trade-offs:** Not every helper requires E2E test; use risk-based mix.
- **Verification:** Run configured integration/contract checks and note gaps.
- **Source:** <https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-implementation> · <https://playwright.dev/docs/best-practices>
