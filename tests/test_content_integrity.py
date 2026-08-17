import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "content"))

import paper_1_essay
import paper_2_history_culture_geography
import paper_3_polity_governance_ethics
import paper_4_economy_development
import paper_5_science_technology_environment
import appsc_personalities
from site_data import load_chapters


class ContentIntegrityTests(unittest.TestCase):
    def test_all_paper_question_counts(self):
        papers = [
            (paper_1_essay.ANSWERS, 12, "Paper 1 Essay"),
            (paper_2_history_culture_geography.ANSWERS, 18, "Paper 2 History"),
            (paper_3_polity_governance_ethics.ANSWERS, 18, "Paper 3 Polity"),
            (paper_4_economy_development.ANSWERS, 18, "Paper 4 Economy"),
            (paper_5_science_technology_environment.ANSWERS, 18, "Paper 5 Science"),
        ]
        total = 0
        for answers_dict, expected_count, name in papers:
            self.assertEqual(len(answers_dict), expected_count, f"{name} should have {expected_count} questions")
            total += len(answers_dict)
            
            # Verify 5-pillar completeness for every single question
            for q_num, q in answers_dict.items():
                self.assertTrue(q.get("question_text"), f"{name} Q{q_num} missing question_text")
                self.assertTrue(q.get("category"), f"{name} Q{q_num} missing category")
                self.assertTrue(q.get("concept_note"), f"{name} Q{q_num} missing concept_note")
                self.assertTrue(q.get("ap_context"), f"{name} Q{q_num} missing ap_context")
                self.assertTrue(q.get("framework"), f"{name} Q{q_num} missing framework")
                self.assertTrue(q.get("flow_diagram"), f"{name} Q{q_num} missing flow_diagram")
                self.assertTrue(q.get("model_answer"), f"{name} Q{q_num} missing model_answer")
                self.assertTrue(q.get("source_url", "").startswith("https://psc.ap.gov.in/"), f"{name} Q{q_num} invalid source_url")

        self.assertEqual(total, 84, "Total question bank must equal 84 verified questions")

    def test_personalities_count_and_structure(self):
        personalities = appsc_personalities.PERSONALITIES
        self.assertEqual(len(personalities), 21, "Must have exactly 21 personality profiles")
        
        categories = set()
        for p in personalities:
            self.assertTrue(p.get("id"), "Personality must have an id")
            self.assertTrue(p.get("name"), "Personality must have a name")
            self.assertTrue(p.get("category"), "Personality must have a category")
            self.assertTrue(p.get("contributions"), "Personality must have contributions")
            self.assertTrue(p.get("exam_application"), "Personality must have exam_application")
            categories.add(p.get("category"))
            
        self.assertEqual(len(categories), 3, "Must have 3 distinct personality categories")

    def test_pyqs_json_exact_sync(self):
        pyqs_file = ROOT / "data" / "pyqs.json"
        data = json.loads(pyqs_file.read_text(encoding="utf-8"))
        questions = data.get("questions", [])
        self.assertEqual(len(questions), 84, "data/pyqs.json must contain 84 questions")
        
        # Verify unique IDs
        ids = [q["id"] for q in questions]
        self.assertEqual(len(ids), len(set(ids)), "All question IDs in pyqs.json must be unique")


if __name__ == "__main__":
    unittest.main()
