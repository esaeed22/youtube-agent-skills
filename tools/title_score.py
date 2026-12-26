#!/usr/bin/env python3
"""A dependency-free heuristic for reviewing YouTube titles."""

import argparse
import json
import re
import sys


def title_score(title: str) -> dict:
    text = title.strip()
    words = re.findall(r"\b[\w'-]+\b", text)
    length = len(text)
    upper_ratio = sum(char.isupper() for char in text) / max(length, 1)
    issues = []
    positives = []

    if not text:
        return {
            "score": 0,
            "length": 0,
            "word_count": 0,
            "issues": ["Title is empty"],
            "positives": [],
        }

    score = 70
    if 40 <= length <= 70:
        score += 10
        positives.append("Length is likely readable in common surfaces")
    elif length < 25:
        score -= 10
        issues.append("Title may be too short to communicate the value")
    elif length > 70:
        score -= 15
        issues.append("Title may be truncated")

    if 6 <= len(words) <= 14:
        score += 5
        positives.append("Word count is concise")
    elif len(words) < 4:
        score -= 10
        issues.append("Use enough words to clarify the topic")

    if upper_ratio > 0.35:
        score -= 10
        issues.append("Avoid excessive capitalization")

    if re.search(r"\b(how to|how I|why|best|complete|step by step)\b", text, re.I):
        score += 5
        positives.append("Includes a recognizable intent or benefit pattern")

    if re.search(r"[!?]{2,}|[A-Z]{5,}", text):
        score -= 10
        issues.append("Avoid clickbait punctuation or unearned emphasis")

    if re.search(r"(100% guaranteed|never fail|mind blowing|shocking)", text, re.I):
        score -= 15
        issues.append("Use specific evidence instead of broad hype")

    score = max(0, min(100, score))
    return {
        "score": score,
        "length": length,
        "word_count": len(words),
        "issues": issues,
        "positives": positives,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Score a YouTube title with local heuristics")
    parser.add_argument("title", nargs="+")
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args()
    title = " ".join(args.title)
    result = title_score(title)
    if args.as_json:
        print(json.dumps(result, indent=2))
    else:
        print(f"Score: {result['score']}/100")
        print(f"Length: {result['length']} characters")
        print(f"Words: {result['word_count']}")
        for positive in result["positives"]:
            print(f"+ {positive}")
        for issue in result["issues"]:
            print(f"- {issue}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
