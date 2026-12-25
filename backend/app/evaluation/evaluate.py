import json
import re
import time
from pathlib import Path

from app.services.retriever import retrieve_chunks
from app.services.llm_service import generate_answer

EVALUATION_DIR = Path(__file__).resolve().parent
QUESTIONS_FILE = EVALUATION_DIR / "test_questions.json"
RESULTS_FILE = EVALUATION_DIR / "evaluation_results.json"


def normalize_numbers(text):
    text = text.lower().replace(",", "")
    text = re.sub(r"(\d+)\.0+(?=%)", r"\1", text)
    text = re.sub(r"(\d+\.\d*?[1-9])0+(?=%)", r"\1", text)
    return text


def check_values(answer, expected_values):
    normalized_answer = normalize_numbers(answer)

    return all(
        re.search(
            r"(?<!\d)(?<!\d\.)"
            + re.escape(normalize_numbers(value))
            + r"(?!\d|\.\d)",
            normalized_answer
        ) is not None
        for value in expected_values
    )


def evaluate():
    questions = json.loads(
        QUESTIONS_FILE.read_text(encoding="utf-8")
    )

    results = []
    top_k = 4

    for test in questions:
        print(f"\nTest {test['id']}: {test['question']}")

        start_time = time.perf_counter()

        try:
            chunks = retrieve_chunks(
                test["question"],
                top_k=top_k
            )

            response = generate_answer(
                test["question"],
                chunks
            )

            elapsed = round(
                time.perf_counter() - start_time, 2
            )

            answer = response["answer"]
            supported = response["supported"]
            sources = response["sources"]

            retrieved_documents = [
                chunk["metadata"]["source"]
                for chunk in chunks
            ]

            cited_documents = [
                source["document"]
                for source in sources
            ]

            expected_source = test["expected_source"]

            if test["answerable"]:
                matching_ranks = [
                    rank
                    for rank, document in enumerate(
                        retrieved_documents, start=1
                    )
                    if document == expected_source
                ]

                retrieval_hit = bool(matching_ranks)

                source_precision = (
                    len(matching_ranks) / len(chunks)
                    if chunks else 0.0
                )

                reciprocal_rank = (
                    1 / matching_ranks[0]
                    if matching_ranks else 0.0
                )

                citation_match = (
                    expected_source in cited_documents
                )

                numerical_match = check_values(
                    answer,
                    test["important_values"]
                )

                passed = (
                    supported
                    and retrieval_hit
                    and citation_match
                    and numerical_match
                )

            else:
                retrieval_hit = None
                source_precision = None
                reciprocal_rank = None
                citation_match = None
                numerical_match = None

                passed = (
                    not supported and len(sources) == 0
                )

            result = {
                "id": test["id"],
                "type": test["type"],
                "question": test["question"],
                "expected_answer": test["expected_answer"],
                "actual_answer": answer,
                "expected_source": expected_source,
                "expected_section": test["expected_section"],
                "expected_conditions": test["conditions"],
                "answerable": test["answerable"],
                "supported": supported,
                "retrieved_documents": retrieved_documents,
                "retrieved_chunks": chunks,
                "citations": sources,
                "retrieval_hit": retrieval_hit,
                "source_precision_at_k": source_precision,
                "reciprocal_rank": reciprocal_rank,
                "citation_match": citation_match,
                "numerical_match": numerical_match,
                "response_time_seconds": elapsed,
                "status": "PASS" if passed else "FAIL",
                "manual_review": "PENDING"
            }

            results.append(result)

            print("Answer:", answer)
            print("Status:", result["status"])
            print("Response time:", elapsed, "seconds")

        except Exception as error:
            results.append({
                "id": test["id"],
                "question": test["question"],
                "status": "ERROR",
                "error": type(error).__name__,
                "manual_review": "PENDING"
            })

            print("Error:", type(error).__name__)

    passed_count = sum(
        result["status"] == "PASS"
        for result in results
    )

    failed_count = sum(
        result["status"] == "FAIL"
        for result in results
    )

    error_count = sum(
        result["status"] == "ERROR"
        for result in results
    )

    answerable_results = [
        result for result in results
        if result.get("answerable") is True
    ]

    def average(key):
        values = [
            result[key]
            for result in answerable_results
            if result.get(key) is not None
        ]

        return round(
            sum(values) / len(values), 4
        ) if values else None

    summary = {
        "total_tests": len(questions),
        "passed": passed_count,
        "failed": failed_count,
        "errors": error_count,
        "automated_pass_rate_percent": round(
            passed_count / len(questions) * 100, 2
        ),
        "evaluated_answerable_tests": len(
            answerable_results
        ),
        "source_hit_rate_at_k": average(
            "retrieval_hit"
        ),
        "source_precision_at_k": average(
            "source_precision_at_k"
        ),
        "source_level_mrr": average(
            "reciprocal_rank"
        ),
        "citation_document_match_rate": average(
            "citation_match"
        ),
        "top_k": top_k
    }

    output = {
        "summary": summary,
        "results": results
    }

    RESULTS_FILE.write_text(
        json.dumps(output, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    print("\n========== EVALUATION SUMMARY ==========")
    print(json.dumps(summary, indent=4))
    print("\nResults saved to:", RESULTS_FILE)


if __name__ == "__main__":
    evaluate()