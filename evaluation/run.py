"""Run only against a fresh, disposable local database."""
import argparse
import json
import time
import re
from pathlib import Path
from urllib.request import Request, urlopen

def post(base, path, payload=None):
    data = json.dumps(payload).encode() if payload is not None else b""
    req = Request(base + path, data=data, headers={"Content-Type": "application/json"}, method="POST")
    with urlopen(req, timeout=300) as response:
        return json.load(response)

def language_hint(text):
    # Diagnostic only: short answers and mixed languages may be indeterminate.
    words = set(re.findall(r"[^\W\d_]+", text.lower()))
    pt = len(words & {"o", "a", "os", "as", "de", "do", "da", "dias", "úteis", "segunda", "sexta", "até", "para", "qual", "quando", "é", "funciona", "prazo", "entrega", "suporte"})
    en = len(words & {"the", "is", "are", "of", "to", "from", "within", "days", "business", "can", "in", "on", "where", "what", "how", "support", "settings"})
    return "pt" if pt > en and pt >= 2 else "en" if en > pt and en >= 2 else "unknown"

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
        question_language = language_hint(question)
        answer_language = language_hint(answer)
        language_match = (question_language == answer_language) if source and "unknown" not in (question_language, answer_language) else None
        rows.append({"question": question, "retrieved": retrieved, "passed": passed, "answer": answer, "latency_ms": latency_ms, "question_language_hint": question_language, "answer_language_hint": answer_language, "language_match_hint": language_match, "abstained": not result["sources"], "retrieval_scores": [{"title": h["title"], "score": h["score"]} for h in hits], "cited_sources": [h["title"] for h in result["sources"]]})
    relevant = [r for r in rows if r["retrieved"] is not None]
    report = {"recall_at_5": sum(r["retrieved"] for r in relevant)/len(relevant), "heuristic_pass_rate": sum(r["passed"] for r in rows)/len(rows), "mean_answer_latency_ms": round(sum(r["latency_ms"] for r in rows)/len(rows)), "cases": rows}
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if all(r["passed"] for r in rows) else 1

if __name__ == "__main__":
    raise SystemExit(main())
