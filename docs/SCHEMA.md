# Conversational schema and review contract

`schema.json` is a JSON Schema 2020-12 document. `preprocess.py` includes a dependency-free validator for the subset of JSON Schema used here; it is not a general JSON Schema engine. Unsupported schema keywords cause a failure. Each nonblank JSONL line must be one object.

| Field | Meaning |
|---|---|
| `schema_version`, `id` | Schema version and stable, unique record ID. |
| `messages` | Ordered system/user/assistant/tool messages. Content is text, or null for an assistant tool call. Keep code and output exact. |
| `tools` | Function definitions with JSON argument schemas. Use Qwen's native chat template to serialize them. Never feed this metadata as ordinary prose. |
| `category`, `difficulty`, `task_type`, `language` | Documented task labels. One primary category; optional secondary labels require a schema revision. |
| `provenance[]` | Source identity, URL, pinned revision/snapshot, source-content hash, access time, source license, purpose, transformation. One record can have several upstream sources. |
| `licensing` | License chosen for this record, review status, attribution, notes. Null means undecided, not public domain. Keep source terms even when the record has a different applicable license. |
| `quality` | Reviewer/status/date and 0–5 accuracy, evidence, clarity scores. Null means unassessed; not zero and not an invented high score. |
| `leakage_keys[]` | Shared case, repository/fork family, CVE/GHSA alias, source document, patch pair, session/capture, augmentation parent. All linked cases stay together. A CWE label alone is usually too broad for a leakage key. |
| `generation` | Original/adapted/lab-recorded status, actual generator when known, timestamp, prompt version. Do not fabricate an exact model checkpoint. |
| `lab` | Conceptual or isolated fixture, authorization context, fixture ID, whether actually reproduced. A boolean is metadata, not enforcement or evidence of permission. |
| `verified_facts[]` | Claim, evidence location, and check performed. It is an audit trail, not automatically proven truth. |

The examples have 0–5 fields set to **null** and review status **pending**. No human review or perfect scores are claimed. The fixture traces are synthetic; tests can replay them exactly, but they are not captures of an actual Nmap/OpenSSH session. For the supplied seeds, preserve `lab.executed=false` until you record your own review/reproduction decision. Reference URLs are supplied, but release requires pinned snapshots/hashes.

Tool calls use `assistant.tool_calls[].function.arguments` as a JSON object; results use matching `tool_call_id` and `name`. Only known functions and schema-valid arguments pass. Neither validation nor training executes the tool. The example fixture dispatcher has two exact read-only functions, with no shell, file-path, or arbitrary network argument.

## Converting source records

Collectors create **reference records**, not this training schema. Write short briefs after inspecting the source. A brief has:

```json
{
  "id": "phase1-0001",
  "question": "Your original scenario with enough context to answer it",
  "answer": "Your checked explanation, limits, fix and validation steps",
  "category": "web_security",
  "difficulty": "intermediate",
  "task_type": "code_review",
  "source_sha256": ["COPY_THE_REAL_CONTENT_SHA256_FROM_RECORDS_JSONL"],
  "leakage_keys": ["case:your-case-family", "repo:your-project-family"],
  "generation": {
    "method": "human_authored",
    "generator": "YOUR_ACTUAL_AUTHOR_ID",
    "generated_at": "ACTUAL_AUTHORING_DATE",
    "prompt_version": "manual-v1"
  }
}
```

The placeholders are not real hashes or author metadata. Resolve the hash from collected records and record the actual author/date. If AI generated the text, use `original_synthetic` or `source_adapted` and the actual generator instead of `human_authored`. Convert with:

```bash
python scripts/curate.py from-briefs --briefs data/briefs.jsonl \
  --records data/raw/owasp/records.jsonl data/raw/github/records.jsonl \
  --out data/drafts.jsonl
```

For Trendyol, review `payload.user` and `payload.assistant`; put the corrected content in the brief and link the source hash. Do not copy the publisher's “expert reviewed” assertion into your own quality field. Missing evidence or a broad generic answer is a reason to reject or rewrite the example.

## Applying real review decisions

A review JSONL entry has the matching `id`; `review_status`, `reviewer`, `reviewed_at`, `accuracy`, `evidence`, `clarity`, `notes`; the full `licensing` object; `verified_facts`; and optionally corrected `provenance`, `lab`, and `leakage_keys_add`. Use a reviewer pseudonym, not an email. Only a person who actually reviewed the record should approve it. The script applies these records; it does not judge the answers for you.

```bash
python scripts/curate.py review --drafts data/drafts.jsonl \
  --reviews data/reviews.jsonl --out data/reviewed.jsonl
```

Scores: **0** contradicted/unusable, **1** major errors, **2** incomplete/weak, **3** mostly correct but material unresolved issues, **4** correct and adequate evidence, **5** unusually complete and independently reproduced where applicable. Approve only when each dimension is at least 4, provenance is pinned, and rights are resolved. Brief review notes must name the checked claim/test and remaining scope limitations. Check source code with the exact language/runtime version; version-check factual APIs and package names.

## Cleaning and limitations

- Malformed/non-finite JSON and schema errors are rejected with a line number and hash. Raw source files stay local; do not publish them automatically.
- Sensitive rows are excluded from accepted outputs. Rejection reports retain no raw text. The first pass catches common key/JWT/email/phone/IPv4 patterns, but cannot guarantee PII removal: supplement with an audited secret scanner and contextual human review for names, IPv6, cookies, paths, entropy and disguised secrets. If redaction changes the meaning of a lab trace, regenerate it with synthetic entities.
- Exact duplicates are removed. Similarity uses token 5-gram Jaccard. Highly similar prose with identical inputs is quarantined; subtly different code pairs are retained and grouped. Inspect quarantines because “not” can change a conclusion.
- Lexical similarity is **not semantic deduplication**. At 5–10k rows, add MinHash/LSH and embedding/AST similarity candidate review. The transparent phase-1 implementation is quadratic; benchmark before scaling.
- Unsupported CVE IDs in answers are blocked unless present in prompt/tool evidence or reviewed facts. This catches one narrow hallucination pattern; it cannot prove arbitrary technical correctness.
- Split at connected-family level after duplicate analysis; never independently shuffle paraphrases, neighboring log windows, repository forks, or vulnerable/patched pairs. Matching source-document keys also keep explanations together.
- Frozen external benchmark questions and identifiers must be supplied to release. Answer paraphrases, snippets, and RAG chunks from benchmark cases must also be excluded. Cannot undo contamination already in Qwen pretraining.

The default split target is **80/10/10**, not an exact count promise. Group sizes change achieved counts and category balance. Audit the split manifest and category distributions; repair undersupplied categories by collecting independent cases rather than splitting related cases. A new version must preserve previously frozen test families in its benchmark exclusions. Do not keep reshuffling until a model score improves.
