#!/usr/bin/env python3
"""Independent consistency checks for the source manifest and hand-authored gold."""
from __future__ import annotations

import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> int:
    sources_path = ROOT / "src-data" / "sources.json"
    golden_path = ROOT / "golden" / "yukon-source-golden.json"
    sources = json.loads(sources_path.read_text(encoding="utf-8"))
    golden = json.loads(golden_path.read_text(encoding="utf-8"))
    if sources.get("format") != "yukon-source-cache-v1":
        fail("unexpected source manifest format")
    if golden.get("format") != "hand-authored-source-golden-v1":
        fail("unexpected golden format")
    ids: set[str] = set()
    verified_files = 0
    missing_files = []
    for source in sources.get("files", []):
        if source["id"] in ids:
            fail(f"duplicate source id: {source['id']}")
        ids.add(source["id"])
        path = ROOT / source["local_path"]
        if not source.get("cached", False) or not path.is_file():
            missing_files.append(source["local_path"])
            continue
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest != source["sha256"]:
            fail(f"SHA-256 mismatch: {source['local_path']}")
        verified_files += 1
    case_ids: set[str] = set()
    for case in golden.get("cases", []):
        if case["id"] in case_ids:
            fail(f"duplicate golden case id: {case['id']}")
        case_ids.add(case["id"])
        if case.get("source") not in {source["id"] for source in golden["sources"]}:
            fail(f"golden case refers to an unknown source: {case['id']}")
        if "expected" not in case or not ("pdf_page" in case or "source_location" in case):
            fail(f"golden case lacks expected data or source anchor: {case['id']}")
    verdict = "PASS" if sources.get("inventory_complete") and not missing_files else "INCOMPLETE"
    report = {
        "verdict": verdict,
        "cached_source_digests_verified": verified_files,
        "golden_records_shape_checked": len(case_ids),
        "missing_sources": missing_files,
        "inventory_complete": bool(sources.get("inventory_complete")),
        "generated_lean_records_checked": 0,
        "limitations": [
            "This verifier does not certify source-corpus completeness or PDF interpretation.",
            "No generated instrument structure or Lean reference shards are present.",
        ],
        "updated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }
    out = ROOT / "results" / "verifier.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"{verdict}: {verified_files} cached-source digests and {len(case_ids)} golden-record shapes checked")
    if missing_files:
        print("Missing raw sources: " + ", ".join(missing_files))
    print("LIMIT: no generated instrument structure or Lean reference shards are available to verify")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
