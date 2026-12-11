#!/usr/bin/env python3
"""Record the charter judge's completion verdict from explicit gates."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GATES = {
    "claim_opened": True,
    "licence_gate_passed": True,
    "public_repo_created": True,
    "sample_pdf_extraction_completed": True,
    "core_lean_library_builds": True,
    "source_inventory_complete": False,
    "all_source_pdfs_cached": False,
    "golden_corpus_passed": False,
    "model_audit_passed": False,
    "structure_reference_generator_complete": False,
    "independent_verifier_passed": False,
    "all_lean_shards_build": False,
    "github_ci_green_on_final_head": False,
}


def main() -> int:
    verdict = "PASS" if all(GATES.values()) else "INCOMPLETE"
    report = {
        "verdict": verdict,
        "gates": GATES,
        "reason": "The charter requires a complete source corpus, generated structure/reference shards, separate audit and verifier passes, and green CI on final HEAD.",
        "updated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }
    out = ROOT / "results" / "judge.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"{verdict}: {sum(GATES.values())}/{len(GATES)} completion gates passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
