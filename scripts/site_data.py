from html import escape
import importlib.util
import json
from pathlib import Path
import urllib.parse

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "chapters.json"
PYQS_PATH = ROOT / "data" / "pyqs.json"
CONTENT_DIR = ROOT / "content"


def load_chapters():
    return json.loads(DATA_PATH.read_text(encoding="utf-8"))["chapters"]


def load_pyqs():
    return json.loads(PYQS_PATH.read_text(encoding="utf-8")).get("questions", [])


def chapter_path(chapter):
    return f"chapters/{chapter['id']}.html"


def load_chapter_content(chapter_id):
    module_name = chapter_id.replace("-", "_")
    module_file = CONTENT_DIR / f"{module_name}.py"
    if not module_file.exists():
        return None
    spec = importlib.util.spec_from_file_location(module_name, module_file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def get_chapter_subcategories(chapter_id):
    mod = load_chapter_content(chapter_id)
    if not mod:
        return []
    if hasattr(mod, "ANSWERS"):
        counts = {}
        for num, q in mod.ANSWERS.items():
            cat = q.get("category", "General Core")
            counts[cat] = counts.get(cat, 0) + 1
        return [{"name": cat, "count": f"{cnt} Qs" if cnt > 1 else f"{cnt} Q", "query": cat} for cat, cnt in counts.items()]
    elif hasattr(mod, "PERSONALITIES"):
        counts = {}
        for p in mod.PERSONALITIES:
            cat = p.get("category", "General")
            counts[cat] = counts.get(cat, 0) + 1
        return [{"name": cat, "count": f"{cnt} Profiles", "query": cat} for cat, cnt in counts.items()]
    elif hasattr(mod, "SYLLABUS_DATA"):
        return [
            {"name": "Scheme of Examination", "count": "Scheme", "anchor": "scheme"},
            {"name": "Paper I — General Essay", "count": "3 Units", "anchor": "paper-1"},
            {"name": "Paper II — History & Geography", "count": "3 Units", "anchor": "paper-2"},
            {"name": "Paper III — Polity & Ethics", "count": "3 Units", "anchor": "paper-3"},
            {"name": "Paper IV — Economy & AP", "count": "3 Units", "anchor": "paper-4"},
            {"name": "Paper V — Science & Tech", "count": "3 Units", "anchor": "paper-5"},
        ]
    return []


def navigation_html(current_id=None, relative_prefix=""):
    chapters = load_chapters()
    core_papers = [c for c in chapters if c["paper"].startswith("Paper")]
    reference_chapters = [c for c in chapters if not c["paper"].startswith("Paper")]
    
    def render_nav_item(chapter):
        is_current = chapter["id"] == current_id
        active_cls = ' active' if is_current else ''
        aria_cur = ' aria-current="page"' if is_current else ''
        subcategories = get_chapter_subcategories(chapter["id"])
        
        sub_items = []
        for sub in subcategories:
            if "query" in sub:
                encoded_cat = urllib.parse.quote_plus(sub["query"])
                href = f"{relative_prefix}{chapter_path(chapter)}?cat={encoded_cat}"
                data_attr = f' data-cat="{escape(sub["query"])}"'
            elif "anchor" in sub:
                href = f"{relative_prefix}{chapter_path(chapter)}#{sub['anchor']}"
                data_attr = f' data-anchor="{escape(sub["anchor"])}"'
            else:
                href = f"{relative_prefix}{chapter_path(chapter)}"
                data_attr = ""
            
            sub_items.append(
                f'        <li class="nav-subitem">'
                f'<a class="nav-sublink" href="{href}"{data_attr}>'
                f'<span class="nav-sublink__dot"></span>'
                f'<span class="nav-sublink__title">{escape(sub["name"])}</span>'
                f'<span class="nav-sublink__count">{escape(str(sub["count"]))}</span>'
                f'</a></li>'
            )
        
        sublist_html = ""
        toggle_btn = ""
        if sub_items:
            open_cls = " is-open" if is_current else ""
            toggle_aria = ' aria-expanded="true"' if is_current else ' aria-expanded="false"'
            icon_char = "▾" if is_current else "▸"
            toggle_btn = f'<button class="nav-toggle-btn" type="button" aria-label="Toggle {escape(chapter["title"])} subcategories"{toggle_aria}><span class="toggle-icon">{icon_char}</span></button>'
            sublist_html = f'\n      <ul class="nav-sublist{open_cls}">\n' + "\n".join(sub_items) + '\n      </ul>'
            
        return (
            f'    <li class="nav-item{" has-children" if sub_items else ""}{" is-active" if is_current else ""}">'
            f'<div class="nav-item__header">'
            f'<a class="nav-link{active_cls}" href="{relative_prefix}{chapter_path(chapter)}"{aria_cur}>'
            f'<span class="nav-link__paper">{chapter["paper"]}</span>'
            f'<span class="nav-link__title">{chapter["title"]}</span>'
            f'</a>'
            f'{toggle_btn}'
            f'</div>'
            f'{sublist_html}'
            f'</li>'
        )

    html = []
    
    html.append('<div class="nav-group">')
    html.append('  <div class="nav-group__title">Core Exam Papers</div>')
    html.append('  <ul class="nav-group__list">')
    for chapter in core_papers:
        html.append(render_nav_item(chapter))
    html.append('  </ul>')
    html.append('</div>')
    
    html.append('<div class="nav-group">')
    html.append('  <div class="nav-group__title">Reference &amp; Syllabus</div>')
    html.append('  <ul class="nav-group__list">')
    for chapter in reference_chapters:
        html.append(render_nav_item(chapter))
    html.append('  </ul>')
    html.append('</div>')
    
    return "\n".join(html)

