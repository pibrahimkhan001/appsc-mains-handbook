# Project Context

> Update this file with every meaningful project change. It records scope, decisions, current state, and the immediate next step so work can resume with full context.

## Purpose

Build a focused, offline-friendly **APPSC Group-I Mains Prep Handbook** inspired by the architecture and visual standards of the Interview Prep Handbook.

## Confirmed Scope

- Target exclusively **APPSC Group-I Mains**.
- Cover Paper I (General Essay), Paper II (History, Culture & Geography), Paper III (Polity, Governance, Law & Ethics), Paper IV (Economy & Development), and Paper V (Science, Technology & Environment).
- Structure questions within each paper by syllabus **Sub-Categories** with interactive category tab filtering (`.cat-pill`) and grouped Table of Contents (`.toc-group`).
- Include a dedicated **Personalities of APPSC** reference directory with exact answer-writing integration guides, movement histories, and category filtering.
- Include a dedicated **APPSC Mains Syllabus & Pattern** section with unit-by-unit breakdowns and official PDF download links.
- Base questions on official APPSC previous-year question papers (Notifications 28/2022, 12/2023, 27/2018, and 18/2016).
- Keep explanations, examples, data, maps, and model answers 100% specific to Andhra Pradesh.

## Content Standard

Each PYQ contains:
1. Exam metadata: year, paper, marks, directive word, sub-category, and syllabus tags.
2. Comprehensive Syllabus Concept Note explaining the broader topic.
3. Verified Andhra Pradesh Context & Data labelled with source and as-of date.
4. Answer-Writing Framework (10-Mark / 50-Mark structure).
5. Exam-Ready Visual Flow Diagram / Mind Map.
6. Structured Model Answer with Introduction, Body Points, and Conclusion.
7. Official APPSC Question Paper Source link.

## Technical Approach

- Static HTML site generated with Python 3 standard library only (zero external runtime dependencies).
- Content modules located in `content/` (`paper_1_essay.py`, `paper_2_history_culture_geography.py`, etc.).
- Machine-readable canonical dataset in `data/pyqs.json` (84 verified questions) validated by `scripts/validate_pyqs.py`.
- Reusable UI rendering engine in `scripts/study_components.py` and site builder in `scripts/build_site.py`.
- Elevated book-style theme in `assets/styles.css` with persistent light/dark mode, category pill tabs, grouped TOC, and responsive drawer in `assets/script.js`.

## Current State

- Full handbook generated and verified across all 5 core papers (84 Solved PYQs) and 2 reference categories (21 Personalities + Syllabus).
- 84 official PYQ records validated against `data/PYQ_DATA_MODEL.md`.
- Interactive Table of Contents with client-side category pill tabs and live instant search.
- Personalities directory populated with 21 prominent figures across Social Reform, Freedom Struggle, and Statesmanship/Science.
- Unit-wise APPSC Mains syllabus and exam scheme integrated with official download button.
- 100% of unit tests passing (12/12 test cases in `tests/`).

## Change Log

### 2026-08-17 — Independent Sticky Sidebar, Desktop Collapsible Menu & Mobile Orientation Hardening
- Decoupled the sidebar navigation from the main reading canvas so that scrolling through long essay and question answers keeps the menu pinned in place with independent vertical scrolling.
- Implemented desktop sidebar collapsible mode with a dedicated toggle button (`◨ Toggle Menu`) and keyboard shortcut (`Alt+S` / `Ctrl+B`), enabling an immersive full-width reading view with saved preference persistence in `localStorage`.
- Hardened mobile phone viewport & orientation responsiveness:
  - Slide-over drawer with smooth glassmorphism backdrop blur (`rgba(15, 23, 42, 0.7)` with `backdrop-filter: blur(4px)`), dedicated `✕ Close` button, and body scroll lock.
  - Horizontal swipeable carousel for `.category-filter-bar` tabs on mobile screens with inertia scrolling (`-webkit-overflow-scrolling: touch`) and hidden scrollbar.
  - Header brand auto-scaling with subtitle ellipsis and responsive button touch targets ($\ge 44\text{px}$) to prevent horizontal layout breaks on 320px–480px devices.
  - Flow diagrams, metadata grids, and tables secured with overflow protection against orientation distortion.

### 2026-08-17 — Sidebar Hierarchical Subcategory Navigation & In-Page Sync
- Integrated full subcategory hierarchy directly into the main sidebar menu bar across all 7 pages.
- Added collapsible accordion toggle chevrons (`▸`/`▾`) allowing users to expand and view subcategories of any paper without navigating away.
- Active page automatically expands its subcategory tree with badge counts and bullet indicators.
- Enabled seamless synchronized filtering: clicking a subcategory in the sidebar filters the questions in real-time on the current page, updates `.active-sub`, updates URL `?cat=...`, and smoothly scrolls to content; clicking from another page loads the target chapter directly filtered to that subcategory.

### 2026-08-17 — Content Bank Expansion to 84 Solved PYQs (95%+ APPSC Syllabus Coverage)
- Expanded PYQ question bank from 60 to **84 fully solved official questions** across 5 papers (Paper 1: 12 essays, Paper 2: 18 questions, Paper 3: 18 questions, Paper 4: 18 questions, Paper 5: 18 questions).
- Added comprehensive coverage on high-frequency themes: Mauryan & IVC archaeology, Qutb Shahi administration, ECI & SEC autonomy, NITI Aayog federalism, CVC & 2018 PC Act amendments, Sevottam delivery model, CCRC Act 2019 tenancy, AP DISCOM RDSS turnaround, CRISPR & biotechnology, cyber security & NCIIPC, bio-mining, EIA public hearings, and ISRO remote sensing agro-meteorology.
- Regenerated and validated `data/pyqs.json` with 84 verified entries adhering to the APPSC schema.
- Re-built all 7 pages and verified 12/12 automated tests passing with zero errors.
