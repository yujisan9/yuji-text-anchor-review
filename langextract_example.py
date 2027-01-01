"""Reproducible offline connection example, not an official integration."""
from dataclasses import replace
from langextract import resolver
from langextract.core import data
from langextract.core.format_handler import FormatHandler
from text_anchor_review import Source, Snapshot, Session

def candidates(text, output_json):
    r = resolver.Resolver(format_handler=FormatHandler(format_type="json", use_fences=False))
    parsed = r.resolve(output_json, suppress_parse_errors=False)
    aligned = list(r.align(parsed, text, token_offset=0, char_offset=0,
                           enable_fuzzy_alignment=False, accept_match_lesser=False))
    return data.AnnotatedDocument(text=text, extractions=aligned)

def exact_unique_range(text, doc, extraction):
    # An extraction is only a proposal. Independently verify its literal range.
    if doc.text != text or extraction.char_interval is None:
        return None
    w = extraction.extraction_text
    lo, hi = extraction.char_interval.start_pos, extraction.char_interval.end_pos
    if not w or type(lo) is not int or type(hi) is not int or not 0 <= lo < hi <= len(text):
        return None
    if text[lo:hi] != w or text.find(w) != lo or text.find(w, lo + 1) >= 0:
        return None
    return lo, hi

source = Source("https://example.invalid/article", "https://example.invalid/article", "plain-v1")
old_text = "A small leaf grows."
payload = '{"extractions":[{"entity":"leaf"}]}'  # fixed model output, no API call
doc = candidates(old_text, payload)
verified = exact_unique_range(old_text, doc, doc.extractions[0])
assert verified == (8, 12)

# The caller has independently established the source and selected exact range.
old = Snapshot.from_text(source, old_text)
trusted = Session(old).issue(*verified)
# In real use persist trusted in an independent store at issuance.
submitted = replace(trusted)  # illustrative separately supplied copy
for target_text in ("Note: A small leaf grows.",
                    "A small leaf grows. A small leaf grows.",
                    "A large leaf grows."):
    target = Snapshot.from_text(source, target_text)
    r = Session(old, target).locate_issued(
        submitted, trusted, max_text_chars=4096, max_anchor_chars=1024)
    print(r["state"], r.get("offset"))
# CONTEXT_EXACT_RELOCATED 14
# CONTEXT_AMBIGUOUS None
# CONTEXT_CHANGED_TERM_PRESENT None
