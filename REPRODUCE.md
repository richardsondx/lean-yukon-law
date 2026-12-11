# Reproduce the current Yukon law build

## Toolchain

- Lean 4.23.0
- Lake 5.0.0
- Core Lean only; no Mathlib
- Python 3 standard library and Poppler (`pdftotext`, `pdftoppm`) for PDF extraction

## Source

The source is the current Yukon Legislation website at https://laws.yukon.ca/. The current reuse terms and exact date read are in [LICENSE-NOTE.md](LICENSE-NOTE.md). The source pages may return an HTTP 403 browser-check page to plain `curl`; retrieve pages and PDFs with a browser-style fetch and record their exact source URLs. Do not use a third-party legal database as the source. A partial PDF cache manifest is `src-data/sources.json`.

Raw source files are kept locally under `src-data/raw/` and are not committed. The final fetcher must cache every official index page and linked PDF, and write a manifest with the URL, retrieval date, source currency date, byte length, and SHA-256 digest. The current cache is only a sample and is not a complete index or instrument inventory.

## Extract the sample PDF

The current first-stage extractor keeps page coordinates, estimates each page's language boundary from central whitespace, and flags paired rows for visual audit. The boundary is provisional and the tool does not infer sections or references.

```sh
python3 tools/extract_pdf.py \
  src-data/raw/acts/2018-0009_2.pdf \
  --output src-data/extracted/2018-0009.json

# Render a page to inspect the extraction against the original layout.
pdftoppm -f 3 -l 3 -png -r 100 \
  src-data/raw/acts/2018-0009_2.pdf /tmp/yukon-page
```

Four sample PDFs have extraction JSON under `src-data/extracted/`. These are
development samples, not corpus coverage. Raw source PDFs are excluded from
Git; retrieve them from their official URLs and compare their SHA-256 values
before reproducing the extracts.

## Current consistency checks

```sh
python3 tools/verify.py
lake build LeanYukonLaw
```

The verifier checks cached-source digests and the shape of hand-authored gold.
It does not establish corpus completeness, PDF interpretation, or generated
Lean correctness. The structure/reference generator, `Gen/` shards, and
sequential shard checker are not complete. See `results/status.json` and
`tools/model_audit.md` for current verdicts. Raw PDFs and extracted source
caches must remain outside Git.
