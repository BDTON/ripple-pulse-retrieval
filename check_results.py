"""Run python3 check_results.py beside rpr-results.csv. No packages or network needed.
Check arithmetic on BEM's published summary. This does not run any search engine.
Empty cells indicate measures omitted for that test. Each answer setup saw 16
questions twice. Evidence counts and answer counts have different denominators.
"""
import csv
from decimal import Decimal as D
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def reduction(candidate, baseline, key):
    return 100 * (1 - D(candidate[key]) / D(baseline[key]))


def main():
    with Path(__file__).with_name("rpr-results.csv").open(newline="", encoding="utf-8") as data:
        rows = list(csv.DictReader(data))
    by_key = {(row["test"], row["system"]): row for row in rows}
    require(len(by_key) == len(rows) == 5, "Expected five distinct results")
    search, pyserini = [by_key["BrowseComp-Plus ID retrieval", name]
                        for name in ("MITRE + PRISM", "Pyserini BM25")]
    answers = [by_key["Energy answers", name] for name in
               ("MITRE + PRISM", "Tantivy BM25", "Tantivy exact-query")]
    candidate, bm25, exact = answers
    for row in (search, pyserini):
        require(row["attempts"] == row["completed"] == "830", "Check search counts")
        times = [D(row[key]) for key in ("p50_ms", "p95_ms", "p99_ms", "observed_max_ms")]
        require(times == sorted(times) and times[0] > 0, "Check timing order")
        require(row["ndcg_at_10"] == "0.0163" and row["recall_at_10"] == "0.0173",
                "Check relevance scores")
    latency = reduction(search, pyserini, "p95_ms")
    require(round(latency, 1) == D("45.0"), "Check search timing")
    print(f"MITRE + PRISM vs Pyserini BM25, p95 search time fell by {latency:.1f}%")
    for row, correct, found in zip(answers, (12, 8, 10), (24, 12, 24)):
        require(row["attempts"] == row["completed"] == "32", "Check answer counts")
        require(int(row["strict_supported_answers"]) == correct, "Check strict answers")
        require(int(row["evidence_found"]) == found and row["evidence_total"] == "24",
                "Check evidence counts")
        print(f"{row['system']} passed {correct}/32 answers and found {found}/24 evidence items")
    tokens = reduction(candidate, bm25, "input_tokens")
    delta = D(candidate["typical_finish_ms"]) - D(bm25["typical_finish_ms"])
    require(candidate["input_tokens"] == exact["input_tokens"], "Check input size")
    require(round(tokens, 1) == D("53.3") and delta == D("2.67"), "Check token or time difference")
    print(f"MITRE + PRISM vs Tantivy BM25 used {tokens:.1f}% fewer input tokens")
    print(f"Typical answer time was {delta} ms longer for MITRE + PRISM")
    print("Summary arithmetic checked. Independent replication remains open.")


if __name__ == "__main__":
    main()
