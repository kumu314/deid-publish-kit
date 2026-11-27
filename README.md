<div align="center">
  <img src="docs/assets/logo.svg" width="140" alt="deid-publish-kit logo">

  <h1>deid-publish-kit</h1>

  <p><strong>Publish real incident prose without leaking it.</strong><br>
  A form-based de-identification gate, platform variants derived from one master,
  and mechanical number re-computation — zero dependencies, Node 18+ stdlib only.</p>

  <p><em>Rules are public; the name list never is.</em></p>

  <p>
    <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="license"></a>
    <img src="https://img.shields.io/badge/dependencies-zero-success.svg" alt="zero dependencies">
    <img src="https://img.shields.io/badge/node-%E2%89%A518-green.svg" alt="node ≥18">
    <img src="https://img.shields.io/badge/selfcheck-16%2F16-success.svg" alt="selfcheck 16/16">
  </p>

  <p>
    <a href="#why">Why</a> ·
    <a href="#30-second-start">Start</a> ·
    <a href="#the-scripts">Scripts</a> ·
    <a href="#the-family">Family</a> ·
    <a href="./README.zh-CN.md">中文说明</a>
  </p>
</div>

## Why

You have a postmortem worth publishing — with the receipts: append-only logs, exact timestamps, the whole trail. Publishing it raw leaks the trail; publishing it gutted leaks nothing but credibility. This kit does the narrow thing in between: **derive publishable platform variants from one master, and mechanically prove they are clean before anything ships.**

Four disciplines, each paid for by a real incident. Each below is demonstrated with a **fabricated** example shaped like the real one:

1. **Append-only logs make "how late" computable.** Two entries — the overturned claim and the correction — subtract into a number: `11.21d`, not an adjective. The hard part is that the computation must never appear in the prose: a line number in the text leads readers straight back to the original moment. Differences are produced by script and pasted (`verify-durations.js`).
2. **Numbers are recomputed, never remembered.** Nobody re-checks last week's number while editing; a `63.17d` becomes `63.16d` and no eye catches it. Every published figure carries a rerunnable computation — and a negative control: `fixtures/rows-bad.json` differs from the good sample by one digit, and the gate must go red for it.
3. **Trust status fields, not "evidence-shaped" fields.** "Confirmation endpoint was called" ≠ "they read it" — a reader can read, reply, and act without ever calling it. Judgments may use only directly observable fields; any conclusion built on read-timestamps gets one falsification attempt before it ships.
4. **A mechanism starts aging the moment it is written down.** So nothing here trusts a return value: derivation reads back verbatim equality, rendering reads back in-page measurements, storage reads back from the database. Return-value-said-so is not a thing-happened.

## 30-second start

```bash
git clone https://github.com/kumu314/deid-publish-kit && cd deid-publish-kit

# 1) build your own word lists (identity / machine / project names, one per line)
cp wordlist.example.txt wordlist.txt
cp dates.example.txt dates.txt

# 2) the gate: prove it goes red before trusting its green
node leakcheck.js fixtures/sample-dirty.md --wordlist wordlist.example.txt --dates dates.example.txt
node leakcheck.js fixtures/sample-clean.md --wordlist wordlist.example.txt --dates dates.example.txt

# 3) number re-computation (fabricated row data)
node verify-durations.js --fixture fixtures/rows.json
node verify-durations.js --fixture fixtures/rows-bad.json   # negative control, must exit 1

# 4) full self-check
node selfcheck.js
```

The word-list files are blocked by `.gitignore`: **the rules can be public, the list cannot** — a published word list is the targeting map for the next de-identification attack.

## The scripts

| File | What it does | When it must run |
| --- | --- | --- |
| `leakcheck.js` | Shape gate: identity words, date windows, clock times, line numbers, short hashes, paths, emails, uuids, credential shapes, bare IPs | after every edit of publishable text |
| `measure.js` | Codepoint/line/byte counts; lists residual ISO timestamps as "day N since chain start" | every draft, every edit |
| `derive.js` | Master → per-platform variants (plain md + paste-ready HTML); body slices copied verbatim | after any master change |
| `verify-derivation.js` | Proves variants were not hand-edited (tail verbatim equality + 40-char sliding window, on stripped-of-style body); catches unresolved markdown | after derivation |
| `verify-durations.js` | Recomputes every relative duration and "day N" from raw row times, compares strings verbatim | before publishing, and after any duration edit |
| `html2text.js` | Reader-visible text out of HTML — the gate judges content, not tags | before gating HTML output |
| `render.js` + `fit.js` + `cover-guard.js` | Real headless Chrome screenshot; reads back out-of-bounds markers measured *inside the page* | after rendering, before writing copy |
| `selfcheck.js` | Negative-control total check for all of the above | before committing |

## Known false positives (and what the gate cannot see)

1. **`https://` tails look like drive letters.** `[A-Za-z]:[\\/]` matches `...s:/` — any linked draft stays red. Add `--allow-link`: only the URL span is masked out of the drive-letter rule; identity words hidden inside URLs still go red. `path_rule_masked_in_urls` in the output counts what was masked — explainable, checkable, not a silently relaxed rule.
2. **CSS colors look like short hashes.** `#f6f6f6` matches `#[0-9a-f]{3,}`. The fix is not a weaker rule — run `html2text.js` first, then the gate: judge content, not style.
3. **Short names bite everything.** A 2–3 letter identity name in the word list hits ordinary words. Default is substring matching (prefer over-matching; names inside paths must be caught); switch that list to `--word-boundary` when the noise drowns the signal.

And two things **no gate can see** — these are human work:
- **Encoding dishonesty.** Bar charts with percentage heights: the label row squashes the bars, `80` and `37` render nearly identical. Geometry read-back proves "no overflow", not "the proportions tell the truth" — so bar heights are pixels, with the conversion printed in the caption.
- **Count-basis drift.** "Codepoints / bytes / Word count" differ by tens on the same sentence; whichever the platform actually limits, verify per platform (next section) before writing it.

## Platform limits (publishing basis, marked by verification status)

| Platform | Basis | Status |
| --- | --- | --- |
| WeChat 公众号 | title 64 chars: CJK counts 1, alnum 0.5; digest 120 chars | verified against official docs |
| WeChat 公众号 | after mass-send, one edit allowed, ≤ 20 CJK chars per edit | verified against official docs |
| 小红书 (RED) | title 20 chars, body 1000 | official page exists; other posts claim 5000 — take the smaller |
| 知乎 (Zhihu) | question title ≈ 50 chars | **unverified** — count it yourself before publishing |

`measure.js` reports **codepoints** (CJK 1, emoji 1) — different from "alnum counts 0.5"; mixed-script drafts need the platform rule folded in again.

## Release order (the order itself is a guard)

```bash
node derive.js --config derive.json
node verify-derivation.js --master <master> --from-section "<slice marker>" \
     --zhihu <plain-md> --wechat <paste-html>
node html2text.js <paste-html>
node measure.js <drafts>
node leakcheck.js <drafts> <paste-html .VISIBLE-TEXT.txt> --wordlist wordlist.txt --dates dates.txt --allow-link
node verify-durations.js --fixture exports/rows.json
node render.js --spec fit.json && node fit.js --spec fit.json
```

After the last step, **a human still looks at the image once**: `fit.js` guarantees no overflow, not that the encoding tells the truth.

## This repo's own gate readings

Before publishing this tool, all 27 files were scanned with a **real word list** (not published; dozens of identity names + one date window):

| Rule | Hits | Verdict |
| --- | --- | --- |
| identity names `name:*` | **0** | pass |
| date windows `date:*` | **0** | pass |
| `hashtoken` | 5 | CSS color literals (`#f6f6f6` etc.) and README quoting — not reader-visible prose |
| `path` | 5 | rule literals in the tool's own source, a sample Chrome install path, strings planted by `selfcheck.js` |
| other 6 rules | 1 each | all inside `fixtures/sample-dirty.md` — the by-design negative control |

Two bases worth stating, because they are exactly where such tools fool themselves:

- That scan ran with `--word-boundary`: the real list contains a two-letter identity name that substring-matches `permit`, `pipeline`, `PingFang` (10 hits). **Those hits are the word-list basis's cost, not the draft's problem** — but dropping the boundary requires confirming all 10 are substring collateral first.
- It also ran with `--allow-link`, which masks the drive-letter shape only inside URLs; `file://` tails still go red — that is the rule's whole reason to exist.

## The family

| Repo | Layer |
| --- | --- |
| **[ProofDeck](https://github.com/kumu314/proofdeck)** | Runtime acceptance gates — every task must *prove* done |
| **[Agent-Evals](https://github.com/kumu314/Agent-Evals)** | Offline regression evidence — capabilities scored deterministically |
| **[Fleet-Discipline](https://github.com/kumu314/Fleet-Discipline)** | The discipline skills the agents themselves carry |
| **deid-publish-kit** (this repo) | The publishing gate — what lets incident prose leave the building |

All four come from the same personal multi-agent fleet: the gate at runtime, the regression suite offline, the skills in the agent's head, and the redaction gate at the exit.

## Boundaries

- This repo is **publish-side tooling**: de-identification gate, derivation, number re-computation, render read-back.
- It does not do memory protocols, write-side reference implementations, or any storage engine — different project, no point colliding.
- Contains no real word lists or data. Everything under `fixtures/` is fabricated.
- If you fork this into a public project of your own, keep "whose name is on which list" in a private file — that is the entire reason `.gitignore` exists.

## Contributing & License

[CONTRIBUTING.md](./CONTRIBUTING.md) — the kit's own rule applies to proposals: **prove the gate goes red before trusting its green.** MIT — see [LICENSE](./LICENSE).
