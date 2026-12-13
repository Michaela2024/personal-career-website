import json
from pathlib import Path
from html import escape
from urllib.parse import quote


# Locate the project root
ROOT = Path(__file__).resolve().parent.parent

DATA_FILE = ROOT / "data" / "projects.json"
HTML_FILE = ROOT / "ai-projects.html"
DEMO_BASE = "https://michaela2024.github.io/ai-product-portfolio/"


def render_project(project):
    """Generate the HTML for one AI portfolio project."""
    category = escape(project["cat"])
    name = escape(project["name"])
    description = escape(project["desc"])
    decision = escape(project["decision"])
    technology = escape(project["tech"])
    question = escape(project["question"])
    learning = escape(project["learning"])
    github_url = escape(project["url"], quote=True)

    links = []

    if project.get("video"):
        video = quote(project["video"], safe="")
        links.append(
            f'<a href="{DEMO_BASE}{video}" '
            'target="_blank" rel="noopener">'
            'Watch recorded demo (new tab)</a>'
        )

    github_label = (
        "GitHub profile"
        if project["name"] == "Three Amigos"
        else "View GitHub project"
    )

    links.append(
        f'<a href="{github_url}" target="_blank" rel="noopener">'
        f'{github_label} (new tab)</a>'
    )

    return f"""
    <article class="ai-project">
        <div class="ai-project-content">
            <p class="ai-eyebrow">{category}</p>
            <h3>{name}</h3>
            <p>{description}</p>
            <p><strong>Product decision:</strong> {decision}</p>
            <p class="ai-tech"><strong>Built with:</strong> {technology}</p>
        </div>

        <div class="ai-project-insight">
            <p class="ai-eyebrow">Product question</p>
            <p class="ai-question">{question}</p>
            <p class="ai-eyebrow">Key learning</p>
            <p>{learning}</p>
        </div>

        <div class="ai-project-links">
            {"".join(links)}
        </div>
    </article>
    """


def replace_project_grid(html, generated_html):
    """Replace the content between the project-grid markers."""
    start_marker = "<!-- PROJECTS:START -->"
    end_marker = "<!-- PROJECTS:END -->"

    if html.count(start_marker) != 1 or html.count(end_marker) != 1:
        raise ValueError("Project HTML markers are missing or duplicated.")

    start = html.index(start_marker) + len(start_marker)
    end = html.index(end_marker)

    if start > end:
        raise ValueError("Project HTML markers are in the wrong order.")

    return (
        html[:start]
        + "\n"
        + generated_html
        + "\n"
        + html[end:]
    )


def main():
    """Read project data, generate cards and update the portfolio page."""
    with DATA_FILE.open(encoding="utf-8") as file:
        projects = json.load(file)

    html = HTML_FILE.read_text(encoding="utf-8")
    print("HTML loaded:", len(html), "characters")

    cards = [render_project(project) for project in projects]
    print("Number of cards:", len(cards))

    generated_html = "\n".join(cards)
    print("Generated HTML:", len(generated_html), "characters")

    updated_html = replace_project_grid(html, generated_html)

    HTML_FILE.write_text(updated_html, encoding="utf-8")
    print(f"Successfully generated {len(projects)} project cards.")


if __name__ == "__main__":
    main()
