import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from validate_pyqs import validate_questions


VALID_QUESTION = {
    "id": "group-1-12-2023-paper-2-q1",
    "notification_number": "12/2023",
    "exam_year": 2025,
    "paper_id": "paper-2-history-culture-geography",
    "question_number": 1,
    "question_text": "Format-validation fixture only.",
    "marks": 10,
    "directive": "Discuss",
    "syllabus_tags": ["Andhra history"],
    "source_url": "https://psc.ap.gov.in/Documents/example.pdf",
    "source_checked_on": "2026-08-17",
    "transcription_status": "verified",
    "answer_status": "not_started",
}


class ValidatePyqsTests(unittest.TestCase):
    def test_accepts_complete_question(self):
        self.assertEqual(validate_questions([VALID_QUESTION]), [])

    def test_rejects_missing_source_and_blank_text(self):
        invalid_question = {**VALID_QUESTION, "question_text": "", "source_url": ""}
        errors = validate_questions([invalid_question])
        self.assertTrue(any("question_text" in error for error in errors))
        self.assertTrue(any("source_url" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
