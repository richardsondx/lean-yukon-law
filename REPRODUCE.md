# Reproduce the current Yukon law build

## Toolchain

- Lean 4.23.0
- Lake 5.0.0
- Core Lean only; no Mathlib
- Python 3 standard library and Poppler (`pdftotext`, `pdftoppm`) for PDF extraction

## Source

The source is the current Yukon Legislation website at https://laws.yukon.ca/. The current reuse terms and exact date read are in [LICENSE-NOTE.md](LICENSE-NOTE.md). The source pages may return an HTTP 403 browser-check page to plain `curl`; retrieve pages and PDFs with a browser-style fetch and record their exact source URLs. Do not use a third-party legal database as the source.

Raw source files are kept locally under `src-data/raw/` and are not committed. The final fetcher will cache every official index page and linked PDF, and write a manifest with the URL, retrieval date, source currency date, byte length, and SHA-256 digest. The full index and source fetcher are still being implemented; this document will be completed before the first corpus release.

## Extract the sample PDF

The current first-stage extractor keeps page coordinates and splits the two language columns. It does not infer sections or references.

```sh
python3 tools/extract_pdf.py \
  src-data/raw/acts/2018-0009_2.pdf \
  --output src-data/extracted/2018-0009.json

# Render a page to inspect the extraction against the original layout.
pdftoppm -f 3 -l 3 -png -r 100 \
  src-data/raw/acts/2018-0009_2.pdf /tmp/yukon-page
```

## Build Lean

```sh
lake build
```

The instrument model, generator, generated `Gen/` shards, sequential shard checker, and result files are not complete yet. They will be documented here before the corpus release. Raw PDFs and extracted source caches must remain outside the Git repository.
