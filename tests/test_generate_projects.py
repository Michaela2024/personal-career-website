import json
from pathlib import Path
import pytest

from scripts.generate_projects import (
    render_project,
    replace_project_grid
)

def test_render_project_contains_project_name():
    project = {
        "name": "Test Project",
        "cat": "AI Testing",
        "desc": "A test description",
        "decision": "A test decision",
        "tech": "Python",
        "question": "A test question?",
        "learning": "A test learning",
        "url": "https://github.com/example/project"
    }

    result = render_project(project)

    assert "<h3>Test Project</h3>" in result
    assert "AI Testing" in result
    assert "A test description" in result

def test_render_project_contains_all_sections():
    project = {
        "name": "Test Project",
        "cat": "AI Testing",
        "desc": "A test description",
        "decision": "A test decision",
        "tech": "Python",
        "question": "A test question?",
        "learning": "A test learning",
        "url": "https://github.com/example/project"
    }

    result = render_project(project)

    assert '<article class="ai-project">' in result
    assert '<div class="ai-project-content">' in result
    assert '<div class="ai-project-insight">' in result
    assert '<div class="ai-project-links">' in result

    assert "<strong>Product decision:</strong>" in result
    assert "<strong>Built with:</strong>" in result
    assert "Product question" in result
    assert "Key learning" in result

def test_render_project_escapes_html_characters():
    project = {
        "name": "Research & Development",
        "cat": "AI & Product",
        "desc": "Testing <strong>HTML</strong> injection",
        "decision": "Use safe & simple HTML",
        "tech": "Python & HTML",
        "question": "Can we handle <tags>?",
        "learning": "Escape special characters",
        "url": "https://github.com/example/project"
    }

    result = render_project(project)

    assert "Research &amp; Development" in result
    assert "AI &amp; Product" in result
    assert "&lt;strong&gt;HTML&lt;/strong&gt;" in result
    assert "safe &amp; simple HTML" in result
    assert "Can we handle &lt;tags&gt;?" in result

def test_render_project_includes_video_link():
    project = {
        "name": "Test Project",
        "cat": "AI Testing",
        "desc": "Description",
        "decision": "Decision",
        "tech": "Python",
        "question": "Question?",
        "learning": "Learning",
        "url": "https://github.com/example/project",
        "video": "test-demo.mp4"
    }

    result = render_project(project)

    assert "test-demo.mp4" in result
    assert "Watch recorded demo (new tab)" in result

def test_render_project_without_video():
    project = {
        "name": "Test Project",
        "cat": "AI Testing",
        "desc": "Description",
        "decision": "Decision",
        "tech": "Python",
        "question": "Question?",
        "learning": "Learning",
        "url": "https://github.com/example/project"
    }

    result = render_project(project)

    assert "Watch recorded demo" not in result
    assert "View GitHub project (new tab)" in result

def test_render_project_includes_github_link():
    project = {
        "name": "Test Project",
        "cat": "AI Testing",
        "desc": "Description",
        "decision": "Decision",
        "tech": "Python",
        "question": "Question?",
        "learning": "Learning",
        "url": "https://github.com/example/project"
    }

    result = render_project(project)

    assert 'href="https://github.com/example/project"' in result
    assert "View GitHub project (new tab)" in result
    assert 'target="_blank"' in result
    assert 'rel="noopener"' in result


def test_three_amigos_uses_github_profile_label():
    project = {
        "name": "Three Amigos",
        "cat": "AI Testing",
        "desc": "Description",
        "decision": "Decision",
        "tech": "Python",
        "question": "Question?",
        "learning": "Learning",
        "url": "https://github.com/Michaela2024"
    }

    result = render_project(project)

    assert "GitHub profile (new tab)" in result
    assert "View GitHub project (new tab)" not in result

def test_replace_project_grid():
    html = """
    <main>
        <!-- PROJECTS:START -->
        <article>Old Project</article>
        <!-- PROJECTS:END -->
    </main>
    """

    generated = "<article>New Project</article>"

    result = replace_project_grid(html, generated)

    assert generated in result
    assert "Old Project" not in result
    assert "<main>" in result
    assert "</main>" in result
    assert "<!-- PROJECTS:START -->" in result
    assert "<!-- PROJECTS:END -->" in result


def test_replace_project_grid_rejects_missing_markers():
    html = "<main>No project markers</main>"

    with pytest.raises(ValueError):
        replace_project_grid(html, "<article>Test</article>")


def test_replace_project_grid_rejects_duplicate_markers():
    html = """
    <!-- PROJECTS:START -->
    <!-- PROJECTS:END -->
    <!-- PROJECTS:START -->
    <!-- PROJECTS:END -->
    """

    with pytest.raises(ValueError):
        replace_project_grid(html, "<article>Test</article>")


def test_replace_project_grid_rejects_reversed_markers():
    html = """
    <!-- PROJECTS:END -->
    <!-- PROJECTS:START -->
    """

    with pytest.raises(ValueError):
        replace_project_grid(html, "<article>Test</article>")


def test_replace_project_grid_is_idempotent():
    html = """
    <!-- PROJECTS:START -->
    <!-- PROJECTS:END -->
    """

    generated = "<article>Test Project</article>"

    first_result = replace_project_grid(html, generated)
    second_result = replace_project_grid(first_result, generated)

    assert first_result == second_result
    assert second_result.count(generated) == 1
