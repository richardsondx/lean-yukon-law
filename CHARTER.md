# Steward charter: Lean Yukon Law

## Approved scope

Build the structure and reference-proof layers for Yukon Acts and regulations from the official Yukon Legislation source. Model English and French independently, with instrument, section, subdivision, part, and schedule structure. Section identity includes its part or schedule context because numbering restarts. Check position-based cross-references in Lean shards under `Gen/`. Publish fault lists for dangling references, duplicate section designations in the same part/schedule context, and named chapters absent from the index. Report English/French structural differences as their own fault class. No rules layer.

## Source and publication gate

Official source: Government of Yukon, Legislative Counsel Office / King's Printer, [Yukon Legislation](https://laws.yukon.ca/). The current copyright notice permits reproduction of Yukon enactments and consolidations without charge or permission if accuracy is diligently maintained and the result is not represented as an official version. Exact wording, date read, and source URL are recorded in `LICENSE-NOTE.md`. This repository is not an official version.

## Completion criteria

Completion requires official index and document crawling with raw-source cache, PDF extraction before Lean generation, explicit assumptions in `MODEL.md`, hand-authored golden cases by an author separate from the generator, a separate raw-source model audit, an independent verifier, and an independent judge. Lean is pinned to 4.23.0 / Lake 5.0.0, core only, with no Mathlib, `sorry`, or `native_decide`. Heavy builds and shards run sequentially.

The run is complete only when every in-scope instrument and available language is represented, generated counts and fault lists are committed, all shards pass, golden corpus and model audit pass, verifier and judge verdicts are recorded, and CI is green on the pushed HEAD.

## Run record

- Claim: https://github.com/richardsondx/lean-canadian-law/issues/248
- Public repository: https://github.com/richardsondx/lean-yukon-law
- Source licence gate: passed; see `LICENSE-NOTE.md`.
- Initial public scaffold is on `main`; the user directed the run to use the connected GitHub integration after SSH authentication failed.
- Initial CI failed because `lake-manifest.json` was missing; the manifest was added and the second GitHub Actions run passed.
- Four cached sample PDFs now have position-preserving extraction JSON. The raw-source review found that a fixed midpoint misclassified part of a French title; a per-page whitespace boundary now fixes that reviewed page, but has not been validated corpus-wide. The golden cases cover a bilingual instrument, body/schedule numbering restart, an inline historical note, a table, and Yukon shaded not-in-force text; related-provisions and a separately headed amendments-not-in-force block remain unobserved.
- `lake build LeanYukonLaw` passes for the core library. There are zero generated corpus shards. The source cache and inventory are samples only; verifier and judge verdicts are INCOMPLETE. See `results/status.json`, `results/verifier.json`, and `results/judge.json`.
