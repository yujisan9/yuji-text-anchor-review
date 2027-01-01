# Text Anchor Review — Yuji Library Project

**Lightweight. Exact. Designed to complement, not replace.**

Text Anchor Review is a small, dependency-free Python library for strictly
checking a previously issued text reference against an original and a target
snapshot. It is a verification component, not a search engine or a fact checker.

Use fuzzy search, retrieval-augmented generation (RAG), a citation verifier, or
any other discovery system to propose candidates. Then use a separate exact
check before confirming a local character position.

- Exact half-open character ranges and context, no fuzzy promotion.
- Source identity and local body digests bound to an issuance record.
- Unique-context relocation across edited snapshots; ambiguous results stay
  unconfirmed.
- Offline runtime, no model calls, no API keys, zero third-party runtime
  dependencies.

## Install

Python 3.12 or 3.13 is required. This is an alpha release.
Use a supplied wheel or source archive in an isolated environment. The
distribution name is `yuji-text-anchor-review`; the import name is
`text_anchor_review`. Download the wheel or source archive from the project release. This README does not imply availability on PyPI.

```sh
python -m pip install --no-deps ./yuji_text_anchor_review-0.1.0a3-py3-none-any.whl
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

## Measured strengths, with caveats

The precursor with identical runtime source had a 10,029-byte wheel and no
runtime dependencies. Documentation and license changes alter distribution size;
the final wheel must be measured separately.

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

A rerun with the included synthetic benchmark during release preparation produced library/stdlib query medians of 14.94/191.99 ms (12.85x) on Python 3.12.16 and 15.33/152.06 ms (9.92x) on Python 3.13.5; prebuilt snapshots, five alternating batches of three queries each. The performance claim is limited to this dense full-output scenario.

A synthetic reproduction script is included in
`benchmarks/compare_full.py`. Run it locally after installation. It reports
its own timing, same-contract checks, Python version and size; the measured
results will vary. The detailed private research corpus is not distributed.

## License and feedback

Licensed under [PolyForm Noncommercial 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0). See LICENSE and NOTICE for the terms and notice requirements. Free for permitted noncommercial uses; general commercial use requires separate permission. This is source-available software, not an OSI-approved open-source license. See the full license for covered organizations, permitted uses, redistribution, modification and limitations. No third-party endorsement or affiliation is implied.

Project direction and release: Yuji Library Project, developed and validated with AI assistance.

For public bug reports, include a minimal synthetic example, Python version,
expected and actual state, and whether the result is reproducible. Never
include private source documents, credentials or personal data.
