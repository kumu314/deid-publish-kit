# Changelog

All notable changes to this project are documented here.
Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versioning:
[SemVer](https://semver.org/).

## [0.1.0] — 2026-10-21 (packaged and documented 2026-11-28)

First public release: the publish-side tooling behind real incident prose.

### Added

- `leakcheck.js` — form-based de-identification gate: identity words, date
  windows, clock times, line numbers, short hashes, paths, emails, uuids,
  credential shapes, bare IPs.
- `derive.js` + `verify-derivation.js` — master → per-platform variants
  (plain md + paste-ready HTML), with mechanical proof the body slices were
  copied verbatim and no markdown residue is left.
- `verify-durations.js` — recompute every published duration and "day N"
  from raw row times; ships with a one-digit-off negative control
  (`fixtures/rows-bad.json`) that must go red.
- `measure.js` / `html2text.js` — codepoint counts with residual-timestamp
  listing; reader-visible text extraction so the gate judges content not tags.
- `render.js` + `fit.js` + `cover-guard.js` — real headless-Chrome rendering
  with in-page out-of-bounds read-back.
- `selfcheck.js` — negative-control total check (16/16).
- Brand assets: `docs/assets/logo.svg` + rendered `logo-512.png` /
  `social-preview.png`; bilingual README (EN + 中文); CHANGELOG; CONTRIBUTING.
