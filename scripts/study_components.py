"""Study components and HTML renderers for APPSC Group-I Mains Prep Handbook.
Supports sub-categories, filter tabs, grouped TOC, interactive badges, flowcharts, personalities, and syllabus tables.
"""

from html import escape


def render_metadata(year, paper, marks, directive, tags, category=None):
    tag_html = "".join(f'<span class="tag">{escape(tag)}</span>' for tag in tags)
    marks_display = f"{marks} Marks" if marks else "As printed"
    directive_display = directive if directive else "General"
    cat_item = f'<div class="study-metadata__item"><span class="meta-label">Sub-Category</span><strong class="meta-value meta-value--category">{escape(category)}</strong></div>' if category else ""
    return f'''<div class="study-metadata" aria-label="Question details">
  <div class="study-metadata__item"><span class="meta-label">Exam Year</span><strong class="meta-value">{escape(str(year))}</strong></div>
  <div class="study-metadata__item"><span class="meta-label">Paper</span><strong class="meta-value">{escape(paper)}</strong></div>
  <div class="study-metadata__item"><span class="meta-label">Marks</span><strong class="meta-value">{escape(str(marks_display))}</strong></div>
  <div class="study-metadata__item"><span class="meta-label">Directive</span><strong class="meta-value">{escape(directive_display)}</strong></div>
  {cat_item}
  <div class="study-metadata__tags"><span class="meta-label">Syllabus Tags</span><div class="tag-list">{tag_html}</div></div>
</div>'''


def render_section(title, body, section_type="concept"):
    return f'''<div class="study-section study-section--{escape(section_type)}">
  <h3 class="study-section__title">{escape(title)}</h3>
  <div class="study-section__body">{body}</div>
</div>'''


def render_current_example(as_of, source_label, source_url, body):
    source_link = f'<a href="{escape(source_url)}" target="_blank" rel="noopener noreferrer">{escape(source_label)}</a>' if source_url else escape(source_label)
    return f'''<div class="study-section study-section--ap-context">
  <h3 class="study-section__title">🏛️ Andhra Pradesh Context & Contemporary Data</h3>
  <div class="study-section__body">{body}</div>
  <div class="source-note"><strong>Official Verification:</strong> {source_link} · <strong>As of:</strong> {escape(as_of)}</div>
</div>'''


def render_answer_framework(points):
    items = "".join(f"<li>{escape(point)}</li>" for point in points)
    return f'''<div class="study-section study-section--framework">
  <h3 class="study-section__title">📐 Answer-Writing Framework (10-Mark / 50-Mark Architecture)</h3>
  <ol class="answer-framework">{items}</ol>
</div>'''


def render_flow_diagram(title, steps):
    nodes = "".join(
        f'<div class="flow-diagram__node"><span class="flow-step-num">{index}</span><span class="flow-step-text">{escape(step)}</span></div>'
        for index, step in enumerate(steps, start=1)
    )
    return f'''<figure class="flow-diagram">
  <figcaption class="flow-diagram__caption">📊 Exam-Ready Flow Diagram: {escape(title)}</figcaption>
  <div class="flow-diagram__steps">{nodes}</div>
</figure>'''


def render_model_answer(word_limit, body):
    return f'''<div class="study-section study-section--model-answer">
  <div class="model-answer__header">
    <h3 class="study-section__title">📝 Model Answer (Exam Standard)</h3>
    <span class="word-limit-badge">Target: ~{escape(str(word_limit))} words</span>
  </div>
  <div class="model-answer__content prose-answer">{body}</div>
</div>'''


def render_sources(sources):
    items = "".join(
        f'<li><a href="{escape(url)}" target="_blank" rel="noopener noreferrer">{escape(label)}</a></li>' for label, url in sources
    )
    return f'''<div class="study-section study-section--sources">
  <h3 class="study-section__title">🔗 Primary Question Paper Sources</h3>
  <ul class="source-list">{items}</ul>
</div>'''


def render_question_card(q_num, q_data):
    q_id = f"q{q_num}"
    q_text = q_data.get("question_text", "")
    year = q_data.get("year", 2023)
    paper = q_data.get("paper", "")
    category = q_data.get("category", "General Core")
    marks = q_data.get("marks", 10)
    directive = q_data.get("directive", "Discuss")
    tags = q_data.get("syllabus_tags", [])
    source_url = q_data.get("source_url", "")
    source_checked = q_data.get("source_checked_on", "2026-08-17")
    
    concept_html = render_section("📚 Syllabus Concept Note & Background", q_data.get("concept_note", ""), "concept")
    ap_context_html = render_current_example(source_checked, "Official APPSC / AP State Portal", source_url, q_data.get("ap_context", ""))
    framework_html = render_answer_framework(q_data.get("framework", []))
    
    diagram_data = q_data.get("flow_diagram")
    diagram_html = render_flow_diagram(diagram_data["title"], diagram_data["steps"]) if diagram_data else ""
    
    word_limit = "800–1000" if marks >= 50 else ("200–250" if marks >= 15 else "150–200")
    model_answer_html = render_model_answer(word_limit, q_data.get("model_answer", ""))
    
    sources_list = [("Official APPSC Question Paper PDF", source_url)] if source_url else []
    sources_html = render_sources(sources_list) if sources_list else ""
    
    return f'''<article class="qa" id="{q_id}" data-category="{escape(category)}">
  <header class="qa__header">
    <div class="qa__badge-row">
      <span class="qa__number">Question {q_num}</span>
      <span class="qa__category-pill">{escape(category)}</span>
      <span class="qa__marks-badge">{marks} Marks</span>
    </div>
    <h2 class="qa__question">{escape(q_text)}</h2>
  </header>
  
  {render_metadata(year, paper, marks, directive, tags, category)}
  
  <div class="qa__body">
    {concept_html}
    {ap_context_html}
    {framework_html}
    {diagram_html}
    {model_answer_html}
    {sources_html}
  </div>
</article>'''


def render_toc(questions):
    # Collect categories and counts
    categories = {}
    for num, q in questions.items():
        cat = q.get("category", "General Core")
        if cat not in categories:
            categories[cat] = []
        categories[cat].append((num, q))
    
    # Render Category Filter Pills
    filter_pills = [f'<button class="cat-pill is-active" data-cat="all" type="button">All Questions ({len(questions)})</button>']
    for cat_name, items in categories.items():
        filter_pills.append(f'<button class="cat-pill" data-cat="{escape(cat_name)}" type="button">{escape(cat_name)} ({len(items)})</button>')
    pills_html = f'<div class="category-filter-bar" id="categoryFilterBar">{"".join(filter_pills)}</div>'

    # Render Grouped TOC
    groups_html = []
    for cat_name, items in categories.items():
        li_items = []
        for num, q in items:
            q_text = q.get("question_text", "")
            short_text = q_text if len(q_text) <= 95 else q_text[:92] + "..."
            marks = q.get("marks", 10)
            li_items.append(
                f'<li data-category="{escape(cat_name)}"><a href="#q{num}"><span class="toc__num">Q{num}.</span><span class="toc__text">{escape(short_text)}</span><span class="toc__badge">{marks}M</span></a></li>'
            )
        group_body = "".join(li_items)
        groups_html.append(f'''<div class="toc-group" data-category="{escape(cat_name)}">
          <h4 class="toc-group__title">📂 {escape(cat_name)} <span class="toc-group__count">({len(items)})</span></h4>
          <ul class="toc__list">{group_body}</ul>
        </div>''')

    groups_rendered = "".join(groups_html)

    return f'''<nav class="toc" id="toc" aria-label="Table of contents">
  <div class="toc__header">
    <div class="toc__title">📋 Table of Contents & Sub-Categories</div>
    <span class="toc__count">{len(questions)} Questions across {len(categories)} Thematic Units</span>
  </div>
  
  {pills_html}

  <div class="search-filter-box">
    <input type="search" id="questionSearch" class="search-input" placeholder="🔍 Instant search by keyword, concept, or scheme..." aria-label="Search questions">
  </div>
  
  <div id="tocGroupsContainer">{groups_rendered}</div>
</nav>'''


def render_personality_card(p):
    papers_badges = "".join(f'<span class="badge-paper">{escape(paper)}</span>' for paper in p["relevant_papers"])
    category = p.get("category", "General")
    return f'''<article class="personality-card" id="{p['id']}" data-category="{escape(category)}">
  <header class="personality-header">
    <div class="personality-title-row">
      <h2 class="personality-name">{escape(p['name'])}</h2>
      <span class="personality-category">{escape(category)}</span>
    </div>
    <div class="personality-honorific"><em>{escape(p['title'])}</em></div>
    <div class="personality-meta">
      <span><strong>Lifespan:</strong> {escape(p['lifespan'])}</span>
      <span><strong>Native Region:</strong> {escape(p['birthplace'])}</span>
    </div>
    <div class="personality-papers">
      <span class="papers-label">Relevant Mains Papers:</span> {papers_badges}
    </div>
  </header>
  
  <div class="personality-body">
    <div class="personality-contributions">
      <h3 class="sub-heading">🌟 Key Historical &amp; Cultural Contributions</h3>
      {p['contributions']}
    </div>
    <div class="personality-exam-guide">
      {p['exam_application']}
    </div>
  </div>
</article>'''


def render_personalities_page(personalities_list):
    # Collect categories and counts
    categories = {}
    for p in personalities_list:
        cat = p.get("category", "General")
        if cat not in categories:
            categories[cat] = []
        categories[cat].append(p)
    
    # Render Category Filter Pills
    filter_pills = [f'<button class="cat-pill is-active" data-cat="all" type="button">All Personalities ({len(personalities_list)})</button>']
    for cat_name, items in categories.items():
        filter_pills.append(f'<button class="cat-pill" data-cat="{escape(cat_name)}" type="button">{escape(cat_name)} ({len(items)})</button>')
    pills_html = f'<div class="category-filter-bar" id="categoryFilterBar">{"".join(filter_pills)}</div>'

    cards_html = "".join(render_personality_card(p) for p in personalities_list)

    return f'''<div class="personalities-page-container">
  <div class="personalities-hero">
    <p class="chapter-intro">A dedicated reference directory of syllabus-mentioned historical leaders, social reformers, statesmen, writers, and engineers of Andhra Pradesh with direct answer-writing application guides.</p>
  </div>
  
  {pills_html}

  <div class="search-filter-box">
    <input type="search" id="questionSearch" class="search-input" placeholder="🔍 Search personalities by name, title, or contribution..." aria-label="Search personalities">
  </div>

  <div class="personalities-grid" id="personalitiesGrid">
    {cards_html}
  </div>
</div>'''


def render_syllabus_page(syllabus_data):
    scheme_rows = "".join(
        f'''<tr>
          <td><strong>{escape(item['paper'])}</strong></td>
          <td>{escape(item['subject'])}</td>
          <td>{escape(item['duration'])}</td>
          <td><strong>{escape(str(item['marks']))}</strong></td>
          <td><span class="badge-type {'badge-type--merit' if 'Merit' in item['type'] else 'badge-type--qualifying'}">{escape(item['type'])}</span></td>
        </tr>'''
        for item in syllabus_data["scheme"]
    )
    
    paper_sections = []
    for paper in syllabus_data["papers"]:
        units_html = []
        for unit in paper["units"]:
            topics_html = "".join(f'<li>{escape(topic)}</li>' for topic in unit["topics"])
            units_html.append(f'''<div class="syllabus-unit">
              <h4>{escape(unit['title'])}</h4>
              <ul class="syllabus-topics">{topics_html}</ul>
            </div>''')
        units_rendered = "".join(units_html)
        
        paper_sections.append(f'''<section class="syllabus-paper-card" id="{paper['id']}">
          <div class="syllabus-paper-header">
            <h3>{escape(paper['name'])}</h3>
            <span class="syllabus-marks">{paper['marks']} Marks</span>
          </div>
          <p class="syllabus-desc">{escape(paper['description'])}</p>
          <div class="syllabus-units-container">{units_rendered}</div>
        </section>''')
    
    papers_rendered = "".join(paper_sections)
    
    return f'''<div class="syllabus-container">
  <div class="syllabus-download-banner">
    <div class="download-banner__text">
      <h2>Official APPSC Group-I Syllabus (Updated)</h2>
      <p>Direct download of the official syllabus notification and examination guidelines issued by the Andhra Pradesh Public Service Commission.</p>
    </div>
    <a href="https://portal-psc.ap.gov.in/HomePages/GroupISyllubus" target="_blank" rel="noopener noreferrer" class="btn btn-download">
      📥 Download Official Syllabus (APPSC Portal)
    </a>
  </div>

  <section class="syllabus-scheme-section" id="scheme">
    <h2>🎯 Scheme of Examination & Mark Distribution</h2>
    <div class="table-responsive">
      <table class="scheme-table">
        <thead>
          <tr>
            <th>Paper</th>
            <th>Subject</th>
            <th>Duration</th>
            <th>Marks</th>
            <th>Evaluation Type</th>
          </tr>
        </thead>
        <tbody>{scheme_rows}</tbody>
      </table>
    </div>
  </section>

  <section class="syllabus-detailed-section">
    <h2>📖 Detailed Unit-Wise Syllabus (Papers I to V)</h2>
    {papers_rendered}
  </section>
</div>'''
