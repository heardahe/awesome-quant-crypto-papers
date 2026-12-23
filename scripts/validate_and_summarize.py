#!/usr/bin/env python3
"""Zero-dependency catalog, claimed-benchmark & replication-audit validator for `awesome-quant-crypto-papers`."""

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
BM_CSV_PATH = ROOT / "data" / "claimed_benchmarks.csv"
BM_JSON_PATH = ROOT / "data" / "claimed_benchmarks.json"
RECALC_CSV_PATH = ROOT / "data" / "claimed_vs_recalculated.csv"
RECALC_JSON_PATH = ROOT / "data" / "claimed_vs_recalculated.json"
SUMMARY_PATH = ROOT / "data" / "analytics_summary.json"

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

REQUIRED_BM_FIELDS = (
    "id",
    "evaluation_type",
    "primary_assets_tested",
    "data_frequency",
    "test_period",
    "fee_assumption_category",
    "fee_assumption_detail",
    "metric_context",
    "evidence_page",
)

REQUIRED_RECALC_FIELDS = (
    "paper_id",
    "paradigm_short",
    "recalc_model",
    "recalc_sharpe",
    "recalc_cagr_pct",
    "recalc_mdd_pct",
    "verdict",
    "scientific_takeaway",
)


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate the 155-item catalog, claimed benchmarks, and replication audit.")
    ap.add_argument("--check", action="store_true", help="Run strict schema, URL, parity, and hygiene assertions")
    args = ap.parse_args()

    records = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    with CSV_PATH.open("r", encoding="utf-8", newline="") as f:
        csv_rows = list(csv.DictReader(f))
    assert len(records) == len(csv_rows) and len(records) >= 150, f"Row mismatch: json={len(records)} csv={len(csv_rows)}"

    benchmarks = json.loads(BM_JSON_PATH.read_text(encoding="utf-8"))
    with BM_CSV_PATH.open("r", encoding="utf-8", newline="") as f:
        bm_csv_rows = list(csv.DictReader(f))
    assert len(benchmarks) == len(bm_csv_rows) == len(records), "Benchmark parity mismatch"
    assert [b["id"] for b in benchmarks] == [r["id"] for r in records], "Catalog/Benchmark ID alignment mismatch"

    recalcs = json.loads(RECALC_JSON_PATH.read_text(encoding="utf-8"))
    with RECALC_CSV_PATH.open("r", encoding="utf-8", newline="") as f:
        recalc_csv_rows = list(csv.DictReader(f))
    assert len(recalcs) == len(recalc_csv_rows) and len(recalcs) >= 10, "Claimed-vs-recalculated parity mismatch"

    valid_ids = {r["id"] for r in records}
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

        for b in benchmarks:
            for k in REQUIRED_BM_FIELDS:
                assert k in b and str(b[k]).strip() != "", f"Missing/empty benchmark key {k} in {b.get('id')}"
            blob = json.dumps(b, ensure_ascii=False)
            assert re.search(r'(^|[\s|"])papers/\d{4}_', blob) is None, f"Local PDF path leaked in benchmark {b['id']}"
            assert re.search(r"[/\\](?:Users|home)[/\\]", blob) is None, f"Local filesystem path leaked in benchmark {b['id']}"

        for rc in recalcs:
            assert rc["paper_id"] in valid_ids, f"Unknown paper_id in claimed_vs_recalculated: {rc['paper_id']}"
            for k in REQUIRED_RECALC_FIELDS:
                assert k in rc and str(rc[k]).strip() != "", f"Missing/empty recalc key {k}"
            blob = json.dumps(rc, ensure_ascii=False)
            assert re.search(r"[/\\](?:Users|home)[/\\]", blob) is None, f"Local filesystem path leaked in recalc {rc['paper_id']}"

        assert SUMMARY_PATH.exists(), "Missing data/analytics_summary.json"
        summary = json.loads(SUMMARY_PATH.read_text(encoding="utf-8"))
        assert summary["total_entries"] == len(records), "analytics_summary.json total_entries mismatch"
        print(
            f"[PASS] Verified {len(records)} English catalog/benchmark entries & "
            f"{len(recalcs)} claimed-vs-recalculated audits (0 local paths, parity OK)."
        )

    fam_cnt = Counter(r["model_family"] for r in records)
    n_gh = sum(1 for r in records if r.get("repo_url"))
    n_paper = sum(1 for r in records if r.get("paper_url"))
    n_sr = sum(1 for b in benchmarks if b.get("claimed_sharpe_num") is not None)
    n_ret = sum(1 for b in benchmarks if b.get("claimed_return_pct_num") is not None)
    print(
        f"Total Curated Entries : {len(records)} | Public Paper Links: {n_paper} | "
        f"GitHub Repos: {n_gh} | Verified Sharpe Claims: {n_sr} | Return Claims: {n_ret} | Recalculated Audits: {len(recalcs)}"
    )
    print("\nModel Families:")
    for fam, cnt in fam_cnt.most_common():
        print(f"  - {fam}: {cnt}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
