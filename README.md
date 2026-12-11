# Lean Yukon Law

[![lean](https://github.com/richardsondx/lean-yukon-law/actions/workflows/lean.yml/badge.svg)](https://github.com/richardsondx/lean-yukon-law/actions/workflows/lean.yml)

Yukon law, written in Lean 4, so a proof checker can check the structure of the law and identify unresolved references. The build has started.

The project is intended to formalize Yukon Acts and regulations in English and French from the official Yukon Legislation indexes and consolidated PDFs. It records sections, subdivisions, parts, schedules, and cross-references, then proves position-based reference checks in Lean. This is a research project, not legal advice or an official version of Yukon law.

## Build status

The public repository, licence note, Lean CI, and PDF line extractor are in place. The extractor was exercised on a bilingual Act PDF and checked against a rendered page. Instrument crawling, structural generation, cross-reference proofs, the hand-authored golden corpus, and independent model audit are still in progress. No corpus totals are published until the golden corpus and model audit pass.

The full inventory has not yet been reconciled. The current run has not determined whether any Act or regulation is available in only one language; the final coverage report will list every such case plainly.

## How the check will work

1. Cache the official index pages and linked PDFs, with source URL, retrieval date, consolidation date, and SHA-256 digest.
2. Extract the bilingual page layout before inferring structure. The PDF extractor keeps page order and coordinates and splits the English and French columns.
3. Generate a structural record for each instrument and language. Section identity includes its part or schedule context, because numbering restarts.
4. Generate position-based reference checks and prove their exact fault lists in per-instrument Lean shards under `Gen/`.
5. Publish duplicate designations, named chapters absent from the instrument index, dangling references, table-reference findings, and English/French structural differences as separate result classes.

See [MODEL.md](MODEL.md) for every declared assumption, [CHARTER.md](CHARTER.md) for completion criteria, [LICENSE-NOTE.md](LICENSE-NOTE.md) for current reproduction terms, and [REPRODUCE.md](REPRODUCE.md) for the current build steps.

## Sources and dates

Source: Government of Yukon, Legislative Counsel Office / King's Printer, [Yukon Legislation](https://laws.yukon.ca/). The Act title index observed for this run is dated December 11, 2026. The site says consolidated regulations are current to September 30, 2026, with newer regulations listed separately. Each instrument's own cover currency date will be recorded; these dates are not interchangeable.

The site identifies its online consolidations as unofficial and notes they may contain corrections to the printed official versions. This repository is not an official version. Consult the printed enactments for authoritative use.

## Limits

The inventory and generated counts are not ready. PDF line extraction is not proof of completeness: hidden text, scanning, layout artifacts, and source-specific headings must pass the independent model audit. No typed rules layer is in scope.
