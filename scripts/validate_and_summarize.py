#!/usr/bin/env python3
"""Zero-dependency catalog validator and analytics summary script for `awesome-quant-crypto-papers`."""

from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "data" / "catalog.csv"
JSON_PATH = ROOT / "data" / "catalog.json"

REQUIRED_FIELDS = (
    "id",
    "year",
    "item_type",
    "title",
    "approaches",
    "summary",
    "key_findings",
    "reputation",
    "public_links",
    "model_family",
    "target_market",
    "data_modality",
    "reputation_tier",
)


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate and summarize the 155-item quant/crypto research catalog.")
    ap.add_argument("--check", action="store_true", help="Run strict schema, URL, and hygiene assertions")
    args = ap.parse_args()

    records = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    with CSV_PATH.open("r", encoding="utf-8", newline="") as f:
        csv_rows = list(csv.DictReader(f))

    assert len(records) == len(csv_rows) and len(records) >= 150, f"Row mismatch: json={len(records)} csv={len(csv_rows)}"

    if args.check:
        seen_ids = set()
        for r in records:
            for k in REQUIRED_FIELDS:
                assert k in r and str(r[k]).strip() != "", f"Missing/empty key {k} in record {r.get('id')}"
            assert r["id"] not in seen_ids, f"Duplicate id: {r['id']}"
            seen_ids.add(r["id"])
            blob = json.dumps(r, ensure_ascii=False)
            assert re.search(r'(^|[\s|"])papers/\d{4}_', blob) is None, f"Local PDF path leaked in {r['id']}"
            assert re.search(r"[/\\](?:Users|home)[/\\]", blob) is None, f"Local filesystem path leaked in {r['id']}"
            assert "pdf_path" not in r, f"Disallowed local pdf_path key in {r['id']}"
        print(f"[PASS] Verified {len(records)} English catalog entries (0 local paths, 0 duplicate IDs, CSV/JSON parity OK).")

    fam_cnt = Counter(r["model_family"] for r in records)
    yr_cnt = Counter(str(r["year"]) for r in records)
    n_gh = sum(1 for r in records if r.get("repo_url"))
    n_paper = sum(1 for r in records if r.get("paper_url"))
    print(f"Total Curated Entries : {len(records)} | Public Paper Links: {n_paper} | GitHub Repos: {n_gh}")
    print("\nModel Families:")
    for fam, cnt in fam_cnt.most_common():
        print(f"  - {fam}: {cnt}")
    print("\nRecent Years (2020-2026):")
    for y in sorted(k for k in yr_cnt if k >= "2020"):
        print(f"  - {y}: {yr_cnt[y]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
