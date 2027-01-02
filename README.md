# Text Anchor Review — A lightweight exact-matching library that complements approximate search

[English](README.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [MIT release 0.1.0a4](https://github.com/yujisan9/yuji-text-anchor-review/releases/tag/v0.1.0a4) | [Official website](https://yuji-library-project.wry-peach-5899.chatgpt.site) | [PyPI](https://pypi.org/project/yuji-text-anchor-review/)

**Complement approximate search. Verify exactly. Hold when uncertain.**

Find promising candidates with the search or AI tools you already use. Before
confirming or saving them, check their literal text and location against the
retained source, even after a document revision. Keep uncertain candidates
unconfirmed rather than guessing or discarding them.

Text Anchor Review is a lightweight Python library for this final verification
step. Given the original and target snapshots and an independently retained
trusted issuance record, it checks literal text, location, uniqueness and
record consistency under its stated contract.

- **Keep discovery flexible:** use approximate search (for example, RapidFuzz or
  Python's `difflib`), AI extraction (for example, LangExtract), or RAG to find
  candidates. Text Anchor Review does not replace these tools.
- **Confirm or HOLD:** confirm a local position only when the exact conditions
  are met; keep ambiguous, changed or otherwise unverified candidates for
  further judgment. A HOLD is not a verdict on the truth of the information.
- **Small footprint:** the MIT alpha wheel is 11,398 bytes, with zero external (0.1.0a4)
  runtime dependencies and no external AI service or API key required.

Mathematical models and conditional formal verification support selected
confirmation rules and termination properties of the library's internal
matching algorithms. They are not a complete machine-checked proof of the
Python implementation. See the contract and verification limits below, and
choose whether the stated contract fits your application. The examples above
are possible discovery tools, not claims of official integration or endorsement.

This recommended workflow preserves breadth during discovery and applies
strict verification where it matters. It does not imply that exact checks
are always inappropriate earlier in the pipeline. The library does not
validate semantic truth or authenticate sources.

## Hold uncertainty and delegate judgment

HOLD is a legitimate review result, not a failure. Do not turn an unresolved claim into a confirmation. Pass the reason for withholding and any available evidence to the next stage. A person, AI, or another system can judge or obtain additional information and recheck; the calling application controls that process. No downstream action or correct answer is guaranteed. Resource-limit stops may return no partial evidence.

If no exact position is confirmed, preserve the returned state and do not invent an offset. Mismatch, unresolved evidence and resource limits do not establish the truth of a claim.

## What it does well / what it does not do

| Strength | Limitation or outside scope |
| --- | --- |
| Literal character-level equality | Fuzzy search, spelling variations and paraphrases |
| Exact local character positions | Semantic understanding |
| Conditional relocation across edited snapshots | Tracking an anchor whose original exact context has changed |
| Full overlapping occurrence counts | Guessing which ambiguous candidate is intended |
| Source identifiers, snapshot digest and trusted issuance record comparison | Authenticating a source, proving a claim or establishing factual truth |

## How the stages work together

1. **Discovery:** approximate search, AI extraction or RAG finds candidates while prioritizing breadth and flexibility.
2. **After discovery:** the caller verifies the intended selection against the original text and retains a trusted issuance record independently.
3. **Final verification:** before confirmation and saving, Text Anchor Review compares the submitted record and target snapshot under its exact contract.
4. **Confirm or HOLD:** a qualifying result confirms a local position; retain ambiguous, changed, unknown or out-of-budget candidates as unconfirmed for further judgment. A HOLD does not establish that the information is false.

## When to use it

- Deep research and RAG: check local citation positions against retained text.
- Citation/source management: verify source identity fields and local snapshot digests.
- Document revision and data audits: relocate an unchanged, unique context or hold when it cannot be established.

Do not use it as a fuzzy search engine, semantic similarity model, fact checker,
source authentication service, or a universal high-speed substring search.
For a simple one-document match, Python's standard library may be sufficient.

## Install

Python 3.12 or 3.13 is required. This is the 0.1.0a4 alpha release, under the MIT License. No runtime behavior changed from 0.1.0a3.
Use a supplied wheel or source archive in an isolated environment. The
distribution name is `yuji-text-anchor-review`; the import name is
`text_anchor_review`. Download the wheel or complete source distribution from the [0.1.0a4 release](https://github.com/yujisan9/yuji-text-anchor-review/releases/tag/v0.1.0a4). 

```sh
python -m pip install --no-deps ./yuji_text_anchor_review-0.1.0a4-py3-none-any.whl
```

PyPI:

```sh
python -m pip install --pre --no-deps yuji-text-anchor-review
```

## Example: broad discovery, strict confirmation

```python
from dataclasses import replace
from difflib import get_close_matches
from text_anchor_review import Source, Snapshot, Session

source = Source("https://example.invalid/article",
                "https://example.invalid/article", "plain-body-v1")
original = Snapshot.from_text(source, "A small leaf grows.")
trusted = Session(original).issue(8, 12)  # selects "leaf"
# In production, store trusted independently at issuance.
# This copy simulates a separately submitted record.
submitted = replace(trusted)

for text in ("Note: A small leaf grows.",
             "A small leaf grows. A small leaf grows.",
             "A large leaf grows."):
    assert get_close_matches(original.text, [text], n=1, cutoff=0.5)
    target = Snapshot.from_text(source, text)
    result = Session(original, target).locate_issued(
        submitted, trusted, max_text_chars=4096, max_anchor_chars=1024
    )
    print(result["state"], result.get("offset"))
```

Expected output:

```text
CONTEXT_EXACT_RELOCATED 14
CONTEXT_AMBIGUOUS None
CONTEXT_CHANGED_TERM_PRESENT None
```

The caller must establish that the source identity, extracted plain text,
and trusted issuance record are appropriate and independently trustworthy.
Never construct the trusted record from a submitted candidate.
The library does not fetch URLs, authenticate authors, or provide a trust store.

## Contract and limits

`Source` identifies requested URL/identifier, actual URL/identifier and extraction
scope. `Snapshot` contains nonempty immutable plain text and its local SHA-256.
`Session.issue(lo, hi, pad=32)` issues a versioned proof. Ranges are half-open
Python string indices (Unicode code points, not byte or grapheme offsets).

Use `locate_issued(proof, expected, max_text_chars=..., max_anchor_chars=...)`
for the independent issuance comparison and resource limits. The lower-level
`locate(proof)` checks a canonical local proof but does **not** check that
the range/pad was the independently issued selection or impose those limits.

The unchanged same-source body preserves the original selection. Otherwise
the exact original context must be unique in both the original and target
to confirm a position. The selected term must also match exactly.
No normalization, whitespace repair or fuzzy matching is performed.

| Result | Meaning |
| --- | --- |
| SAME_BODY | Same original body and selection |
| CONTEXT_EXACT_SAME_POSITION / CONTEXT_EXACT_RELOCATED | Unique exact context; position confirmed locally |
| TERM_ONLY_HOLD / ORIGIN_CONTEXT_AMBIGUOUS / CONTEXT_AMBIGUOUS | Insufficient or ambiguous context |
| CONTEXT_CHANGED_TERM_PRESENT / TERM_ABSENT_IN_SNAPSHOT | Original exact context not found |
| SOURCE_ID_OR_SCOPE_HOLD / TARGET_UNKNOWN | Source identity or target not verified |
| ISSUED_PROOF_MISMATCH_HOLD / RESOURCE_LIMIT_HOLD | Independent issuance mismatch or limits exceeded |

Outside-contract types/ranges may raise exceptions. Caller-supplied character
limits are not a general CPU-time/RSS cap and do not cover prior acquisition or
snapshot creation. Treat exceptions, nonconfirming states and missing inputs
as not confirmed, not as evidence that a claim is false.

**An exact match is not semantic truth or proof of provenance.** If identical
context was copied elsewhere while the intended referent changed, local exact
relocation can still succeed. No signature verification, source authenticity,
claim support, all-input safety or semantic identity is guaranteed.

## Design philosophy: safety and termination are distinct

Text Anchor Review grew out of research on an independently developed deep
research engine for music playlist discovery. We treat two design questions
separately:

- **Safety (avoiding false confirmation):** what conditions justify confirming
  a result? When those conditions cannot be established, retain it as HOLD.
- **Termination:** when should an exploration end? The parent research engine
  uses two alternative convergence criteria: natural convergence, assessed
  from exploration progress and new discoveries, and mathematical convergence,
  assessed against mathematically defined stopping conditions.

The parent engine's stopping policy is an OR rule: **STOP when either natural
convergence or mathematical convergence is established.** A single round
without new discoveries, an unavailable source, or an individual HOLD is not
by itself evidence of convergence.

In short: **hold when uncertain; stop when convergence is established.**

This is the design background, not a feature claim for this package. Text
Anchor Review provides local exact verification and HOLD outcomes; it does
not decide when a wider research process has converged. Its internal
finite-text matching termination properties are a separate subject of
conditional mathematical verification, described below. Other independent
libraries are being researched and developed.

## Formal verification — what has been established

The exact-verification stage is supported by mathematical models, machine-checked
verification conditions and independent regression tests. This is **partial,
conditional formal verification**, not a machine-checked proof of the entire
Python library. The core implementation in the published MIT 0.1.0a4 release is
byte-identical to the implementation examined in this work.

| Area | Evidence and scope |
| --- | --- |
| Soundness, completeness and uniqueness | Model-level conditions for local exact matching, unique-context relocation and mutually exclusive confirmation/HOLD states, under the stated contract |
| Internal matching termination and occurrence accounting | Arbitrary finite-length KMP local lemmas, prefix/fallback invariants, window partitioning and abstract control checked with Z3; mathematical induction composes the conditions. Conditional complexity bounds; no unconditional linear-time bound for the mixed search |
| Correspondence to Python source | Selected actual AST-derived paths and loop transitions for exact matching, counting and confirmation/HOLD; limited refinement with explicitly assumed primitives and valid initialization |
| Counterexamples and regression | Deliberate source mutations and independently specified outputs tested; 4,227,552 normal regression executions across Python 3.12/3.13 had zero observed mismatches. Finite testing is empirical evidence, not proof of all inputs |

In the initial model checks, 92 of 117 obligations returned UNSAT for the
negated condition, 23 SAT (reachability or counterexample controls), and two
UNKNOWN. In the subsequent general-length work, 54 local obligations returned
UNSAT; four additional abstract control obligations were checked using
constrained Horn clauses. For selected AST-derived output paths, 20 conditions
returned UNSAT, 40 SAT (including reachability and mutations), and one UNKNOWN.
For the source-level search/control refinement, 51 conditions returned UNSAT
(46 non-vacuous, five unreachable paths), and 17 SAT (16 detected mutations and
one missing abstract assumption). These groups are not additive proof counts.
UNSAT means the solver found the negated condition unsatisfiable under its
model and assumptions; SAT and UNKNOWN are not proof successes. Some
assumptions were validated by explicit witnesses. The solver and model remain
part of the trusted basis.

**Limitations:** valid immutable text and correctly initialized Source,
Snapshot and Session; trusted issuance records retained independently;
the assumed semantics of Python built-ins, Unicode, arrays, regular
expressions, hashing and caches; available finite resources. Full
implementation/VM equivalence, general correctness of the AST translation,
independent kernel checking of every proof object, and unconditional
worst-case resource bounds have not been established. This does not prove
SHA-256 collision freedom, source authenticity, semantic identity or truth.
The project does not claim that competing libraries lack formal verification.

## Measured strengths, with caveats

The published MIT alpha 0.1.0a4 wheel is 11,398 bytes (about 11 KB); the complete source distribution is 22,413 bytes. Zero external runtime dependencies; no external AI service or API key. The release is a pre-release; the earlier a3 license remains unchanged.

Earlier same-contract regression work exercised 4,227,552 normal test
executions across CPython 3.12 and 3.13 with zero observed mismatches
(2,113,776 per interpreter; not 4.2 million distinct real documents). The
tests included synthetic inputs, independent references, issuance tampering,
and deliberate counterexamples. Mathematical models and selected
source-level verification obligations were checked with explicit assumptions;
the full Python implementation and primitives have not been universally proven.

A synthetic dense-repeat workload (65,536 repeated characters, 64,513
overlapping target occurrences) with **full occurrence accounting** yielded
16.90 vs 217.69 ms in Python 3.12 and 15.93 vs 165.82 ms in Python 3.13
against a simple standard-library overlapping `str.find` loop and the same
full output. These are earlier measured medians, not guaranteed rates.
When only status and position are needed, a simpler Python implementation
can be faster. Existing search and citation libraries can cover many use cases;
we do not claim novelty, universal speed superiority or market adoption.

The MIT a4 release-preparation rerun produced library/stdlib query medians of 16.42/206.49 ms (12.57x) on Python 3.12.16 and 14.44/147.75 ms (10.23x) on Python 3.13.5; prebuilt snapshots, five alternating batches of three queries each. Clean installation of the externally downloaded release passed 40/40 tests on each interpreter. The performance claim is limited to this dense full-output scenario.

A synthetic reproduction script is included in
`benchmarks/compare_full.py`. Run it locally after installation. It reports
its own timing, same-contract checks, Python version and size; the measured
results will vary. The detailed private research corpus is not distributed.

## Optional: combine with LangExtract (independent example)

[LangExtract](https://github.com/google/langextract) identifies extraction
candidates and aligns them to source text. A token-level exact match is not
necessarily a literal character match. Even with fuzzy and partial matching
disabled, case and whitespace can differ. This is a difference in contracts,
not a defect in LangExtract.

For one document, a range check and direct Python slice comparison are often
all you need. For edited documents and separately retained issuance records,
Text Anchor Review provides an additional packaged exact-verification stage.
A candidate is not a trusted receipt: validate bounds, text and the intended
selection first, then retain the issued record independently. If a literal
occurs multiple times and no authoritative selection is available, keep it
unconfirmed.

The attached source distribution includes examples/langextract_example.py,
an independent example using LangExtract 1.7.3's actual Resolver with fixed
JSON output (no LLM call). Install LangExtract separately with
python -m pip install langextract==1.7.3, install this release's wheel, extract
the source distribution and run python examples/langextract_example.py from
its root. LangExtract is **not** a runtime dependency of this package.
The example produces:

- CONTEXT_EXACT_RELOCATED 14
- CONTEXT_AMBIGUOUS None
- CONTEXT_CHANGED_TERM_PRESENT None

In a controlled Python 3.12.16 test, the separate candidate gate agreed with
an independent slice-based oracle on 212/212 synthetic fixtures **for each of two
resolver policies**. This is gate-decision agreement, not 212 accepted
extractions: 65 unique literal positions were accepted, 139 held, and eight
literal positions were not recovered from the candidate output. In 150
synthetic revision cases, four originals were held before issuance; on the
remaining 146, both this library and a standard-Python full-contract
implementation agreed with the independent oracle (71 confirmations,
75 nonconfirmations). Eight deliberate invalid-range/body mutations were
rejected. The actual public lx.extract API was also exercised with a local
fixed-output model. Real LLM accuracy and independent production adoption are
not established. A simple Python implementation can substitute for this
contract; the advantage here is a small, tested, packaged interface.

This is an unofficial, independently tested example, not an official
integration, partnership or endorsement by Google. LangExtract has its own
[Apache-2.0 license](https://github.com/google/langextract/blob/main/LICENSE);
we do not redistribute its code or change its license.

## License and feedback

Starting with **0.1.0a4**, this project release is licensed under the
[MIT License](https://opensource.org/license/mit) (SPDX: MIT). Commercial
and noncommercial use, modification, redistribution, sublicensing and sale
are permitted under its terms, including retention of the copyright and
permission notices. See LICENSE and NOTICE. This license covers only the
released software and associated documentation; it does not license any
other project or assets. The earlier separately distributed 0.1.0a3
remains available under its original PolyForm Noncommercial 1.0.0 terms;
use 0.1.0a4 for MIT-licensed distribution.

Project direction and release: Yuji Library Project, developed and validated
with AI assistance. No third-party endorsement or affiliation is implied.
For bug reports, include a minimal synthetic example, Python version, expected
and actual state and reproducibility. Never include confidential documents,
credentials or personal information.

**Yuji Library Project**

*Lightweight. Exact. Designed to complement, not replace.*
