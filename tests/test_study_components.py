import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from site_data import navigation_html
from build_site import page_shell
from study_components import (
    render_answer_framework,
    render_metadata,
    render_model_answer,
    render_personality_card,
    render_question_card,
    render_toc,
)


class StudyComponentsTests(unittest.TestCase):
    def test_page_shell_renders_independent_layout_and_toggles(self):
        html = page_shell("Test Title", "<p>Body content</p>", current_id="paper-1-essay", relative_prefix="../")
        self.assertIn('id="siteLayout"', html)
        self.assertIn('id="siteSidebar"', html)
        self.assertIn('id="sidebarDesktopToggle"', html)
        self.assertIn('id="menuToggle"', html)
        self.assertIn('id="sidebarCloseBtn"', html)
        self.assertIn('class="site-header"', html)

    def test_navigation_renders_subcategories_and_toggles(self):
        nav = navigation_html(current_id="paper-2-history-culture-geography", relative_prefix="../")
        self.assertIn("nav-item", nav)
        self.assertIn("nav-sublist", nav)
        self.assertIn("nav-sublink", nav)
        self.assertIn("nav-toggle-btn", nav)
        self.assertIn("Ancient &amp; Medieval Andhra History", nav)
        self.assertIn("Modern Andhra &amp; Freedom Movement", nav)
        self.assertIn("Social Reform &amp; Renaissance", nav)
        self.assertIn("Scheme of Examination", nav)
        # Check active paper has open sublist
        self.assertIn("is-active", nav)
        self.assertIn("is-open", nav)

    def test_metadata_escapes_content_and_displays_tags(self):
        html = render_metadata(2025, "Paper II", 10, "Discuss", ["History < geography"])
        self.assertIn("History &lt; geography", html)
        self.assertIn("study-metadata", html)

    def test_answer_components_include_required_structure(self):
        framework = render_answer_framework(["Introduce", "Conclude"])
        answer = render_model_answer(150, "<p>Answer body</p>")
        self.assertIn("answer-framework", framework)
        self.assertIn("Target: ~150 words", answer)

    def test_question_card_renders_all_study_sections(self):
        q_data = {
            "question_text": "Sample APPSC question?",
            "year": 2023,
            "paper": "Paper II",
            "marks": 10,
            "directive": "Evaluate",
            "syllabus_tags": ["Andhra history"],
            "concept_note": "<p>Concept note</p>",
            "ap_context": "<p>AP Context</p>",
            "framework": ["Point 1", "Point 2"],
            "flow_diagram": {"title": "Flow", "steps": ["Step A", "Step B"]},
            "model_answer": "<p>Model answer</p>",
            "source_url": "https://psc.ap.gov.in/doc.pdf",
            "source_checked_on": "2026-08-17",
        }
        card_html = render_question_card(1, q_data)
        self.assertIn('id="q1"', card_html)
        self.assertIn("Question 1", card_html)
        self.assertIn("Sample APPSC question?", card_html)
        self.assertIn("Syllabus Concept Note", card_html)
        self.assertIn("Andhra Pradesh Context", card_html)
        self.assertIn("Answer-Writing Framework", card_html)
        self.assertIn("Exam-Ready Flow Diagram", card_html)
        self.assertIn("Model Answer", card_html)

    def test_toc_renders_search_and_links(self):
        questions = {
            1: {"question_text": "First question", "marks": 10},
            2: {"question_text": "Second question", "marks": 50},
        }
        toc_html = render_toc(questions)
        self.assertIn('id="toc"', toc_html)
        self.assertIn('id="questionSearch"', toc_html)
        self.assertIn('href="#q1"', toc_html)
        self.assertIn('href="#q2"', toc_html)

    def test_personality_card_renders_profile_and_exam_guide(self):
        p_data = {
            "id": "sample-person",
            "name": "Sample Leader",
            "title": "Father of Renaissance",
            "lifespan": "1850-1920",
            "birthplace": "Rajahmundry",
            "category": "Social Reform",
            "relevant_papers": ["Paper I", "Paper II"],
            "contributions": "<p>Great reformer</p>",
            "exam_application": "<p>Cite in Paper II</p>",
        }
        p_html = render_personality_card(p_data)
        self.assertIn("Sample Leader", p_html)
        self.assertIn("Father of Renaissance", p_html)
        self.assertIn("Key Historical &amp; Cultural Contributions", p_html)


if __name__ == "__main__":
    unittest.main()
