from html import escape
from pathlib import Path

from site_data import ROOT, chapter_path, load_chapter_content, load_chapters, navigation_html
from study_components import (
    render_personalities_page,
    render_personality_card,
    render_question_card,
    render_syllabus_page,
    render_toc,
)


def page_shell(title, body, current_id=None, relative_prefix=""):
    nav = navigation_html(current_id, relative_prefix)
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="APPSC Group-I Mains preparation handbook: Subject-wise previous years questions, detailed concept notes, Andhra Pradesh context, visual diagrams, and exam-ready model answers.">
  <title>{escape(title)} · APPSC Group-I Mains Prep Handbook</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap">
  <link rel="stylesheet" href="{relative_prefix}assets/styles.css">
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Crect width='100' height='100' rx='20' fill='%231a56a6'/%3E%3Ctext x='50' y='68' text-anchor='middle' fill='white' font-family='sans-serif' font-weight='bold' font-size='44'%3EAP%3C/text%3E%3C/svg%3E">
  <script src="{relative_prefix}assets/script.js" defer></script>
</head>
<body>
  <header class="site-header">
    <div class="site-header__inner">
      <div class="header-left">
        <button class="menu-toggle" type="button" aria-label="Toggle navigation menu" id="menuToggle">☰ <span class="menu-toggle__label">Menu</span></button>
        <button class="sidebar-desktop-toggle" type="button" aria-label="Toggle sidebar menu" id="sidebarDesktopToggle" title="Collapse/Expand Menu">
          <span class="desktop-toggle-icon">◨</span>
          <span class="desktop-toggle-label">Toggle Menu</span>
        </button>
        <a class="brand" href="{relative_prefix}index.html">
          <span class="brand__mark">AP</span>
          <span class="brand__text">
            <span class="brand__title">APPSC Mains Prep Handbook</span>
            <span class="brand__subtitle">Group-I Master Guide · PYQs · AP Context · Model Answers</span>
          </span>
        </a>
      </div>
      <div class="header-right">
        <nav class="header-nav">
          <a href="{relative_prefix}index.html#papers">Papers</a>
          <a href="{relative_prefix}chapters/appsc-personalities.html">Personalities</a>
          <a href="{relative_prefix}chapters/appsc-syllabus.html">Syllabus</a>
        </nav>
        <button class="theme-toggle" type="button" aria-label="Switch color theme" id="headerThemeToggle">
          <span class="theme-icon">☾</span> <span class="theme-label">Dark</span>
        </button>
      </div>
    </div>
  </header>
  <div class="layout" id="siteLayout">
    <aside class="sidebar" id="siteSidebar" aria-label="Sidebar navigation">
      <div class="sidebar__header-row">
        <div class="sidebar__header">Navigation</div>
        <button class="sidebar-close-btn" type="button" aria-label="Close sidebar menu" id="sidebarCloseBtn">✕ Close</button>
      </div>
      <div class="sidebar__quicklinks">
        <a href="{relative_prefix}index.html" class="quicklink{' active' if current_id is None else ''}">🏠 Home Overview</a>
      </div>
      {nav}
    </aside>
    <main class="main" id="main">{body}</main>
  </div>
  <footer class="footer">
    <div class="footer__inner">
      <p><strong>APPSC Group-I Mains Prep Handbook</strong> — Built for focused, syllabus-aligned civil services preparation in Andhra Pradesh.</p>
      <p class="footer__sub">All PYQs transcribed from official APPSC Question Papers (Notifications 28/2022 and 12/2023). State data referenced from official Socio-Economic Surveys.</p>
    </div>
  </footer>
</body>
</html>'''


def build_index(chapters):
    cards = []
    for chapter in chapters:
        paper_badge = chapter["paper"]
        topics_badges = "".join(f'<span class="card-tag">{escape(t)}</span>' for t in chapter["topics"][:3])
        cards.append(
            f'''<a class="card" href="{chapter_path(chapter)}">
              <div class="card__header">
                <span class="card__paper">{escape(paper_badge)}</span>
              </div>
              <h2 class="card__title">{escape(chapter["title"])}</h2>
              <p class="card__desc">{escape(chapter["description"])}</p>
              <div class="card__tags">{topics_badges}</div>
            </a>'''
        )
    cards_html = "".join(cards)
    
    body = f'''<div class="hero">
      <p class="eyebrow">Andhra Pradesh Public Service Commission · Group-I Mains</p>
      <h1 class="hero__title">Master APPSC Mains with Precision, Structure, and AP Context.</h1>
      <p class="lede">A comprehensive study handbook engineered around official Previous Years Questions (PYQs), in-depth syllabus concept notes, verified Andhra Pradesh data, exam-ready flow diagrams, and scoring model answers.</p>
      
      <div class="stats-grid">
        <div class="stat-card">
          <span class="stat-value">5 Papers</span>
          <span class="stat-label">Full Mains Coverage</span>
        </div>
        <div class="stat-card">
          <span class="stat-value">84 Solved PYQs</span>
          <span class="stat-label">Official Exam Bank</span>
        </div>
        <div class="stat-card">
          <span class="stat-value">21 Personalities</span>
          <span class="stat-label">Exam Integration Profiles</span>
        </div>
        <div class="stat-card">
          <span class="stat-value">100% AP Specific</span>
          <span class="stat-label">Schemes, Data & History</span>
        </div>
      </div>
    </div>

    <div class="content-standard-banner">
      <div class="banner-icon">🎯</div>
      <div class="banner-text">
        <strong>Our 5-Pillar Answer-Writing Methodology:</strong>
        Every PYQ in this handbook provides: <strong>(1)</strong> Question Metadata & Directive, <strong>(2)</strong> Full Concept Note, <strong>(3)</strong> Verified AP Facts & Schemes, <strong>(4)</strong> Reproducible Visual Diagram, and <strong>(5)</strong> Structured Model Answer (Intro, Body, Conclusion).
      </div>
    </div>

    <section id="papers" class="home-section">
      <div class="section-header">
        <h2 class="section-title">Explore Papers &amp; Special Categories</h2>
        <p class="section-subtitle">Select any paper below to access subject-wise PYQs, sub-categories, concept frameworks, and study guides.</p>
      </div>
      <div class="chapter-grid">{cards_html}</div>
    </section>

    <section class="features-section">
      <h2 class="section-title">Key Handbook Highlights</h2>
      <div class="features-grid">
        <div class="feature-card">
          <div class="feature-icon">📚</div>
          <h3>Thematic Sub-Categories</h3>
          <p>Questions are organized into syllabus-based sub-categories with interactive filter tabs for swift navigation.</p>
        </div>
        <div class="feature-card">
          <div class="feature-icon">🏛️</div>
          <h3>Andhra Pradesh Specifics</h3>
          <p>Grounded in the latest AP Socio-Economic Survey, state welfare initiatives (RBKs, Sachivalayams, RTGS), and regional history.</p>
        </div>
        <div class="feature-card">
          <div class="feature-icon">📊</div>
          <h3>Exam-Ready Visuals</h3>
          <p>Clean flowcharts, timelines, and architectural diagrams designed to be easily drawn under timed exam hall conditions.</p>
        </div>
        <div class="feature-card">
          <div class="feature-icon">👤</div>
          <h3>APPSC Personalities Directory</h3>
          <p>Detailed profiles of syllabus-mentioned reformers, leaders, and scientists with specific guides on which Mains papers to cite them in.</p>
        </div>
      </div>
    </section>'''
    
    (ROOT / "index.html").write_text(page_shell("Home", body), encoding="utf-8")


def build_chapter(chapter):
    cid = chapter["id"]
    content_module = load_chapter_content(cid)
    
    # Custom rendering for Personalities
    if cid == "appsc-personalities":
        personalities_list = getattr(content_module, "PERSONALITIES", [])
        tags_html = "".join(f'<span class="tag">{escape(t)}</span>' for t in chapter["topics"])
        
        body = f'''<nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="../index.html">Home</a>
          <span class="breadcrumb__sep">›</span>
          <a href="../index.html#papers">Reference</a>
          <span class="breadcrumb__sep">›</span>
          <span>{escape(chapter["title"])}</span>
        </nav>

        <header class="chapter-header">
          <div class="chapter-label">{escape(chapter["paper"])} · Reference Directory</div>
          <h1 class="chapter-title">{escape(chapter["title"])}</h1>
          <p class="chapter-lede">{escape(chapter["description"])}</p>
          <div class="tag-list">{tags_html}</div>
          <div class="chapter-meta">
            <div class="chapter-meta__item"><span class="chapter-meta__label">Profiles</span><span class="chapter-meta__value">{len(personalities_list)} Personalities</span></div>
            <div class="chapter-meta__item"><span class="chapter-meta__label">Application</span><span class="chapter-meta__value">Papers I, II, III, IV, V</span></div>
            <div class="chapter-meta__item"><span class="chapter-meta__label">Coverage</span><span class="chapter-meta__value">100% Syllabus Aligned</span></div>
          </div>
        </header>

        <div class="callout callout-tip">
          <p><strong>💡 How to use this section in APPSC Mains:</strong><br>
          Citing relevant historical personalities, social reformers, and visionary engineers (along with their quotes and key achievements) elevates the quality of your answers in <em>Paper I (General Essay)</em>, <em>Paper II (History & Culture)</em>, and <em>Paper III (Ethics in Governance)</em>. Use the <strong>"Answer-Writing Application"</strong> box on each profile as a quick revision guide.</p>
        </div>

        {render_personalities_page(personalities_list)}'''

    # Custom rendering for Syllabus
    elif cid == "appsc-syllabus":
        syllabus_data = getattr(content_module, "SYLLABUS_DATA", {})
        body = f'''<nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="../index.html">Home</a>
          <span class="breadcrumb__sep">›</span>
          <a href="../index.html#papers">Reference</a>
          <span class="breadcrumb__sep">›</span>
          <span>{escape(chapter["title"])}</span>
        </nav>

        <header class="chapter-header">
          <div class="chapter-label">{escape(chapter["paper"])} · Official Blueprint</div>
          <h1 class="chapter-title">{escape(chapter["title"])}</h1>
          <p class="chapter-lede">{escape(chapter["description"])}</p>
          <div class="chapter-meta">
            <div class="chapter-meta__item"><span class="chapter-meta__label">Total Papers</span><span class="chapter-meta__value">5 Core + 2 Qualifying</span></div>
            <div class="chapter-meta__item"><span class="chapter-meta__label">Total Merit Marks</span><span class="chapter-meta__value">750 Marks</span></div>
            <div class="chapter-meta__item"><span class="chapter-meta__label">Standard</span><span class="chapter-meta__value">Degree Level</span></div>
          </div>
        </header>

        {render_syllabus_page(syllabus_data)}'''

    # Standard Paper Chapters (Papers I to V)
    else:
        answers_dict = getattr(content_module, "ANSWERS", {}) if content_module else {}
        tags_html = "".join(f'<span class="tag">{escape(t)}</span>' for t in chapter["topics"])
        
        toc_html = render_toc(answers_dict) if answers_dict else ""
        questions_rendered = "".join(render_question_card(num, q_data) for num, q_data in answers_dict.items())
        
        total_marks = sum(q.get("marks", 10) for q in answers_dict.values())
        
        body = f'''<nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="../index.html">Home</a>
          <span class="breadcrumb__sep">›</span>
          <a href="../index.html#papers">Core Papers</a>
          <span class="breadcrumb__sep">›</span>
          <span>{escape(chapter["paper"])} — {escape(chapter["title"])}</span>
        </nav>

        <header class="chapter-header">
          <div class="chapter-label">{escape(chapter["paper"])} · Subject Guide</div>
          <h1 class="chapter-title">{escape(chapter["title"])}</h1>
          <p class="chapter-lede">{escape(chapter["description"])}</p>
          <div class="tag-list">{tags_html}</div>
          <div class="chapter-meta">
            <div class="chapter-meta__item"><span class="chapter-meta__label">Verified PYQs</span><span class="chapter-meta__value">{len(answers_dict)} Questions</span></div>
            <div class="chapter-meta__item"><span class="chapter-meta__label">Total Solved Marks</span><span class="chapter-meta__value">{total_marks} Marks</span></div>
            <div class="chapter-meta__item"><span class="chapter-meta__label">Format</span><span class="chapter-meta__value">Notes + Diagrams + Model Answers</span></div>
          </div>
        </header>

        {toc_html}

        <section class="questions-container" id="questionsContainer">
          {questions_rendered}
        </section>'''

    output = ROOT / chapter_path(chapter)
    output.parent.mkdir(exist_ok=True)
    output.write_text(page_shell(chapter["title"], body, chapter["id"], "../"), encoding="utf-8")


def main():
    chapters = load_chapters()
    build_index(chapters)
    for chapter in chapters:
        build_chapter(chapter)
    print(f"Successfully built {len(chapters)} pages and updated homepage.")


if __name__ == "__main__":
    main()
