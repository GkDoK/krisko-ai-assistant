"""Run only against a fresh, disposable local database."""
import argparse
import json
import time
from pathlib import Path
from urllib.request import Request, urlopen

def post(base, path, payload=None):
    data = json.dumps(payload).encode() if payload is not None else b""
    req = Request(base + path, data=data, headers={"Content-Type": "application/json"}, method="POST")
    with urlopen(req, timeout=300) as response:
        return json.load(response)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", default="http://localhost:8000")
    parser.add_argument("--fresh-database", action="store_true", required=True)
    args = parser.parse_args()
    dataset = json.loads(Path(__file__).with_name("cases.json").read_text())
    for document in dataset["documents"]:
        result = post(args.base, "/documents", document)
        post(args.base, "/documents/" + result["id"] + "/index")
    rows = []
    for case in dataset["cases"]:
        question = case["question"]
        hits = post(args.base, "/search", {"query": question, "limit": 5})
        started = time.perf_counter()
        result = post(args.base, "/ask", {"question": question})
        latency_ms = round((time.perf_counter() - started) * 1000)
        source = case["source"]
        retrieved = any(h["title"] == source for h in hits) if source else None
        cited = any(h["title"] == source for h in result["sources"]) if source else not result["sources"]
        answer = result["answer"]
        passed = cited and (case["expected"] in answer if source else not result["sources"])
        if case.get("forbidden"):
            passed = passed and case["forbidden"] not in answer
        rows.append({"question": question, "retrieved": retrieved, "passed": passed, "answer": answer, "latency_ms": latency_ms, "abstained": not result["sources"], "retrieval_scores": [{"title": h["title"], "score": h["score"]} for h in hits], "cited_sources": [h["title"] for h in result["sources"]]})
    relevant = [r for r in rows if r["retrieved"] is not None]
    report = {"recall_at_5": sum(r["retrieved"] for r in relevant)/len(relevant), "heuristic_pass_rate": sum(r["passed"] for r in rows)/len(rows), "mean_answer_latency_ms": round(sum(r["latency_ms"] for r in rows)/len(rows)), "cases": rows}
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if all(r["passed"] for r in rows) else 1

if __name__ == "__main__":
    raise SystemExit(main())
