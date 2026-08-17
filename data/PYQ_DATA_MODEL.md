# PYQ Data Model

`pyqs.json` is the single source of truth for APPSC Group-I Mains questions. Generated pages must never contain a question that is not represented here.

## Required Fields

| Field | Rule |
| --- | --- |
| `id` | Unique lower-case ID, for example `group-1-12-2023-paper-2-q1`. |
| `notification_number` | APPSC notification number, for example `12/2023`. |
| `exam_year` | Four-digit examination year. |
| `paper_id` | One of `paper-1-essay`, `paper-2-history-culture-geography`, `paper-3-polity-governance-ethics`, `paper-4-economy-development`, or `paper-5-science-technology-environment`. |
| `question_number` | Positive integer printed on the official question paper. |
| `question_text` | Exact official wording after transcription and manual comparison. |
| `marks` | Positive integer when printed on the official paper; otherwise `null` until verified. |
| `directive` | Exam command word such as `Discuss`, `Examine`, or `Analyse`; use `null` only when the wording has not yet been verified. |
| `syllabus_tags` | One or more handbook taxonomy tags. |
| `source_url` | Direct official APPSC PDF URL. |
| `source_checked_on` | ISO date of the manual source check. |
| `transcription_status` | `verified` only after a human has compared the question with the official PDF. |
| `answer_status` | `not_started`, `draft`, `review`, or `published`. |

## Example Record

```json
{
  "id": "group-1-12-2023-paper-2-q1",
  "notification_number": "12/2023",
  "exam_year": 2025,
  "paper_id": "paper-2-history-culture-geography",
  "question_number": 1,
  "question_text": "Exact official question wording goes here.",
  "marks": null,
  "directive": null,
  "syllabus_tags": ["Andhra history"],
  "source_url": "https://psc.ap.gov.in/Documents/GroupI_QuesPapersMains_122023/PaperII_History_Cultural_Geography_India_Andhra%20Pradesh_122023_06052025.pdf",
  "source_checked_on": "2026-08-17",
  "transcription_status": "verified",
  "answer_status": "not_started"
}
```

The example is a format illustration only. It is not included in `pyqs.json` and must not be published until the wording is verified against the source PDF.
