# Independent model audit: current findings

This audit begins with the cached official PDF and rendered pages; it does not
use generator output. It is deliberately a findings register, not a pass.

## Findings

- A fixed English/French midpoint split misclassified `Loi sur` from the
  French title on page 2 of the Access to Information and Protection of Privacy
  Act. The rendered PDF confirmed that the French title begins left of the
  page midpoint. The extractor now estimates a per-page boundary from the
  central whitespace gap. This corrects the observed page after re-extraction;
  boundary inference still needs validation across other layouts.
- Table-of-contents pages contain numbered entries and must not be treated as
  operative sections. Body start and schedule boundaries need page-aware rules.
- Repeated page headers and footers are present and must not become provisions.
- One PDF has a visibly broken reference-field artifact in its cover matter;
  the extractor must preserve it as a warning and not interpret it as a legal
  reference.
- The Traffic Safety Act sample confirms shaded text marked “not yet in force”
  in both languages. The corpus-wide prevalence and exact block treatment have
  not been audited.
- Related-provisions blocks have not been located in the sampled instruments.
  Their absence from samples does not establish that they are absent from the
  Yukon corpus.

## Verdict

INCOMPLETE. The adaptive column model and source-block classification are not
validated corpus-wide. Do not publish corpus coverage totals or claim a model
audit pass until the remaining index pages and PDFs are reviewed.
