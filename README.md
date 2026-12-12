<p align="center">
  <img src="assets/banner.svg" alt="Lean Yukon Law, Le droit du Yukon en Lean" width="880">
</p>

# Lean Yukon Law

[![lean](https://github.com/richardsondx/lean-yukon-law/actions/workflows/lean.yml/badge.svg)](https://github.com/richardsondx/lean-yukon-law/actions/workflows/lean.yml)

Yukon law, written in Lean 4, so a proof checker can check the structure of the law and identify unresolved references. The build has started.

The project is intended to formalize Yukon Acts and regulations in English and French from the official Yukon Legislation indexes and consolidated PDFs. It records sections, subdivisions, parts, schedules, and cross-references, then proves position-based reference checks in Lean. This is a research project, not legal advice or an official version of Yukon law.

## Build status

The public repository, licence note, Lean CI, core structural/reference types, and PDF line extractor are in place. The extractor retains page coordinates and estimates each page's language boundary from its central whitespace gap. A rendered-page audit found a title misclassified by a fixed midpoint; the adaptive boundary fixes that sample, but still needs corpus-wide validation. Full instrument crawling, structure/reference generation, proof shards, golden-corpus completion, and independent model audit remain in progress. No law-coverage totals are published until the golden corpus and model audit pass.

The full inventory has not yet been reconciled. The current run has not determined whether any Act or regulation is available in only one language; the final coverage report will list every such case plainly. The four extracted PDFs are samples only and do not represent corpus coverage.

## How the check will work

1. Cache the official index pages and linked PDFs, with source URL, retrieval date, consolidation date, and SHA-256 digest.
2. Extract the bilingual page layout before inferring structure. The PDF extractor keeps page order and coordinates, provisionally estimates the column boundary per page, and flags paired rows for visual audit.
3. Generate a structural record for each instrument and language. Section identity includes its part or schedule context, because numbering restarts.
4. Generate position-based reference checks and prove their exact fault lists in per-instrument Lean shards under `Gen/`.
5. Publish duplicate designations, named chapters absent from the instrument index, dangling references, table-reference findings, and English/French structural differences as separate result classes.

See [MODEL.md](MODEL.md) for declared assumptions, [CHARTER.md](CHARTER.md) for completion criteria, [LICENSE-NOTE.md](LICENSE-NOTE.md) for current reproduction terms, and [REPRODUCE.md](REPRODUCE.md) for current build steps. The independent source audit is recorded in [tools/model_audit.md](tools/model_audit.md).

## Sources and dates

Source: Government of Yukon, Legislative Counsel Office / King's Printer, [Yukon Legislation](https://laws.yukon.ca/). The Act title index observed for this run is dated December 11, 2026. The site says consolidated regulations are current to September 30, 2026, with newer regulations listed separately. Each instrument's own cover currency date will be recorded; these dates are not interchangeable.

The site identifies its online consolidations as unofficial and notes they may contain corrections to the printed official versions. This repository is not an official version. Consult the printed enactments for authoritative use.

## Branding

- [assets/flag.svg](assets/flag.svg): the flag of Yukon at its 2:1 proportions (source: Wikimedia Commons, File:Flag of Yukon.svg, public domain)
- [assets/banner.svg](assets/banner.svg) and [assets/banner.png](assets/banner.png): the social banner, 1280 by 640, the flag over a clean text wordmark
- [assets/favicon.svg](assets/favicon.svg): the small mark, the flag's geometry

## Limits

The inventory and generated law counts are not ready. The current verifier and judge verdicts are incomplete. PDF line extraction is not proof of completeness: hidden text, scanning, column-boundary errors, layout artifacts, and source-specific headings must pass the independent model audit. No typed rules layer is in scope.
