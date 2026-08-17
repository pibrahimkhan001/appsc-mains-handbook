import json
import re
import sys
from datetime import date
from pathlib import Path

from site_data import ROOT

DATA_PATH = ROOT / "data" / "pyqs.json"
PAPER_IDS = {
    "paper-1-essay",
    "paper-2-history-culture-geography",
    "paper-3-polity-governance-ethics",
    "paper-4-economy-development",
    "paper-5-science-technology-environment",
}
ANSWER_STATUSES = {"not_started", "draft", "review", "published"}
ID_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def validate_question(question):
    errors = []
    required_fields = {
        "id", "notification_number", "exam_year", "paper_id", "question_number",
        "question_text", "marks", "directive", "syllabus_tags", "source_url",
        "source_checked_on", "transcription_status", "answer_status",
    }
    missing_fields = required_fields - question.keys()
    if missing_fields:
        errors.append(f"missing fields: {', '.join(sorted(missing_fields))}")
        return errors
    if not ID_PATTERN.fullmatch(question["id"]):
        errors.append("id must use lower-case hyphenated text")
    if question["paper_id"] not in PAPER_IDS:
        errors.append("paper_id is not recognised")
    if not isinstance(question["question_number"], int) or question["question_number"] < 1:
        errors.append("question_number must be a positive integer")
    if not question["question_text"].strip():
        errors.append("question_text cannot be blank")
    if question["marks"] is not None and (not isinstance(question["marks"], int) or question["marks"] < 1):
        errors.append("marks must be a positive integer or null")
    if not isinstance(question["syllabus_tags"], list) or not question["syllabus_tags"]:
        errors.append("syllabus_tags must contain at least one tag")
    if not question["source_url"].startswith("https://psc.ap.gov.in/"):
        errors.append("source_url must be an official APPSC PDF URL")
    try:
        date.fromisoformat(question["source_checked_on"])
    except (TypeError, ValueError):
        errors.append("source_checked_on must be an ISO date")
    if question["transcription_status"] != "verified":
        errors.append("transcription_status must be verified before storage")
    if question["answer_status"] not in ANSWER_STATUSES:
        errors.append("answer_status is not recognised")
    return errors


def validate_questions(questions):
    errors = []
    seen_ids = set()
    for index, question in enumerate(questions, start=1):
        question_errors = validate_question(question)
        if question.get("id") in seen_ids:
            question_errors.append("id must be unique")
        seen_ids.add(question.get("id"))
        errors.extend(f"Question {index}: {error}" for error in question_errors)
    return errors


def main():
    payload = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    errors = validate_questions(payload.get("questions", []))
    if errors:
        print("PYQ validation failed:")
        print("\n".join(f"- {error}" for error in errors))
        sys.exit(1)
    print(f"PYQ validation passed for {len(payload.get('questions', []))} question(s).")


if __name__ == "__main__":
    main()
