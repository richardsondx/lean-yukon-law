# Yukon PDF extraction and structural model

This register records assumptions made by the source extractor and the planned structure/reference generator. An assumption is not a source fact until an independent golden case or model audit supports it. No corpus totals are published before those checks pass.

## Source and coverage

- S1. The Legislative Counsel Office / King's Printer publishes current consolidated Acts and regulations as bilingual PDFs linked from Yukon Legislation indexes. The inspected sample has English on the left and French on the right in the same PDF. This was verified against the first sample's rendered page and its extracted coordinates.
- S2. The Act title index identifies itself as listing unofficial consolidated Acts in force and the current consolidated regulations made under each Act. It is alphabetized and selected through letter controls. The regulations index is separate. The Table of Public Statutes and Acts by Year are additional official indexes used to reconcile scope and legislative status.
- S3. Yukon Legislation reports that consolidated regulations are current to September 30, 2026, with new regulations listed separately and generally posted within 10 business days. The current Act title index observed for this run is dated December 11, 2026. Each instrument's own cover currency date is retained when present; an index retrieval date is not substituted for it.
- S4. The online consolidations are unofficial and may contain clerical, grammatical, spelling, or typographical corrections not present in the printed official version. The output must say this plainly and must not be represented as official.

## PDF extraction assumptions

- P1. `pdftotext -bbox-layout` supplies page dimensions and word bounding boxes. The extractor estimates a per-page language boundary from the largest whitespace gap near the page centre, then assigns words to English on the left and French on the right. A rendered cover page disproved a fixed midpoint (the French title begins left of centre); the adaptive boundary fixes that observed case. It remains provisional until validated across the full source corpus.
- P2. Words are joined within their source line and language column; lines are sorted by page, vertical coordinate, horizontal coordinate, and original line order. Page number and bounding coordinates remain in the cache so extraction can be inspected against a rendered page.
- P3. The extractor does not run OCR. If either column has no text, or if scanned pages have no text layer, that is a visible source gap and is not counted as an empty instrument.
- P4. The extractor does not infer legal structure. Cover pages, tables of contents, headers, footers, tables, historical text, and notes remain in the line cache until the structural pass classifies them.
- P5. Text extraction can include hidden or overprinted text, broken ligatures, hyphenation, and words in an unexpected order. A line with implausible geometry or a mismatch against the rendered page is an extraction fault for the model audit, not a legal provision to accept automatically.
- P6. The generator must keep the unmodified source PDF and a retrieval manifest locally under `src-data/`; these raw files are excluded from Git. The manifest records the official URL, retrieval date, byte size, and SHA-256 digest. No PDF text or generated count is manually typed into the corpus.

## Instrument and provision structure

- I1. Each instrument is identified by source index kind, source identifier/citation, English title, French title when present, and source PDF URL. A single bilingual PDF yields two language records; separate or missing language publications are recorded as such, never fabricated.
- I2. A section identity is `(instrument, language, context, label)`. `context` includes the containing Part and Schedule, because numbering can restart. The label alone is never a section key.
- I3. Parts and schedules are taken from visible headings in page order. Schedule parts form nested context. A schedule numbered `1` and a body section numbered `1` are distinct identities.
- I4. Subdivisions retain kind and label (`subsection`, paragraph, subparagraph, clause, subclause, definition, or continuation) as printed in that language. A label range or combined label is split into its individual enumerable designations before English/French comparison. For example, `114 to 118` and `114 à 118` map to the same five labels.
- I5. A section label outside an enumerable numeric sequence remains a literal designation. Punctuation and language-specific ordinals are normalized only by explicit rules tested in the golden corpus.
- I6. Tables are a separate structural/reference class. A citation printed in a table is not silently treated as a reference in ordinary section text.

## Reference ownership and checks

- R1. An ordinary provision's reference belongs to the instrument and section where it appears.
- R2. References inside a `Related Provisions` / `Dispositions connexes` block belong to the instrument named by that block, not the host instrument.
- R3. References inside an `Amendments Not in Force` / `Modifications non en vigueur` block belong to the instrument whose future consolidated text the block reproduces, not the host instrument.
- R4. References inside a historical note or historical version block belong to the historical instrument text identified by that block, not the current host section.
- R5. Table references remain a separate class (I6) and are not mixed with body references.
- R6. Each generated internal or external reference stores its target, citing site, and the target's position in the exact index used by its Lean check. Lean verifies the position and the target string; it does not verify that the PDF extractor found every reference.
- R7. A dangling reference is a reference whose target fails the applicable within-instrument section lookup. A named chapter that is absent from the official instrument index is reported as a distinct fault, not merged with an internal dangling reference.
- R8. Duplicate designations are reported only within the same part/schedule context. Identical labels in different contexts are permitted.

## Verification gates

- V1. `golden/` is transcribed by an author other than the generator, from raw official PDFs only. It must cover every source block class, a bilingual instrument, and a restart case, with URL and page anchors.
- V2. A model auditor starts from the raw PDFs and hunts for classes of extraction/model mistakes. It is separate from both generator and verifier.
- V3. The independent verifier checks generated data and Lean proofs without changing the generator's output. The judge records a separate verdict over the charter's completion criteria.
- V4. README coverage numbers come only from generated files and are withheld until V1 and V2 pass.
