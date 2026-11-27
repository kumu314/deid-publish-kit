# Contributing

This kit's own rule applies to its own development: **prove the gate goes red before trusting its green.**

## What a change needs

1. **A red first.** Every gate rule and every check lands with a negative control — a fixture that must go red (see `fixtures/sample-dirty.md` and `fixtures/rows-bad.json` for the shape). A check that cannot fail is a tautology.
2. **A read-back.** Anything that "succeeds" must verify by reading state back (parse the output, query the store), not by trusting return values.
3. **`node selfcheck.js` green** — it is the negative-control total check; a change that breaks a negative control breaks the build.
4. **No real names, no real lists.** Fixtures are fabricated; word lists stay in gitignored private files. The rules are public, the name list never is.

## Scope

Publish-side tooling only: de-identification gate, derivation, number re-computation, render read-back. Memory protocols and write-side designs live elsewhere — proposals pulling this repo into that space will be declined (see "Boundaries" in the README).

## Open an issue first

For anything beyond a typo, open an issue with the failure mode it addresses. The cheapest high-value contribution is a well-documented incident shape.
