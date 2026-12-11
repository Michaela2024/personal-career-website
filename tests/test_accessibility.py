import pytest
from pathlib import Path
from playwright.sync_api import sync_playwright

AXE_PATH = (
    Path(__file__).resolve().parent.parent
    / "node_modules"
    / "axe-core"
    / "axe.min.js"
)

@pytest.fixture
def accessibility_page():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()

        yield page

        browser.close()

def audit_accessibility(page):
    page.add_script_tag(path=str(AXE_PATH))

    results = page.evaluate("""
        async () => await axe.run({
            runOnly: {
                type: "tag",
                values: [
                    "wcag2a",
                    "wcag2aa",
                    "wcag21a",
                    "wcag21aa",
                    "wcag22aa"
                ]
            }
        })
    """)

    violations = results["violations"]

    for violation in violations:
        print(violation["id"], violation["impact"])

        for node in violation["nodes"]:
            print("target:", node["target"])
            print("html:", node["html"])
            print("Reason:", node.get("failureSummary"))

    incomplete = results["incomplete"]
    print("Incomplete checks:", len(incomplete))

    for item in incomplete:
        print(item["id"], item["description"])

        for node in item["nodes"]:
            print("target:", node["target"])
            print("html:", node["html"])

    assert len(violations) == 0, (
        f"Detected {len(violations)} accessibility violations"
    )


@pytest.mark.parametrize("page_name", [
    "index.html",
    "about.html",
    "capabilities.html",
    "work.html",
    "ai-projects.html",
    "writing.html"
])
@pytest.mark.parametrize("width,height", [
    (1280, 720),
    (390, 844)
])
def test_page_accessibility(accessibility_page, page_name, width, height):

    accessibility_page.set_viewport_size({
        "width": width,
        "height": height
    })

    response = accessibility_page.goto(
        f"http://localhost:8000/{page_name}"
    )

    assert response.status == 200, f"Failed to load {page_name}"

    print("URL:", accessibility_page.url)
    print("Title:", accessibility_page.title())
    print(f"Viewport: {width} x {height}")

    audit_accessibility(accessibility_page)

    results = accessibility_page.evaluate("""
        async () => await axe.run({
            runOnly: {
                type: "tag",
                values: [
                    "wcag2a",
                    "wcag2aa",
                    "wcag21a",
                    "wcag21aa",
                    "wcag22aa"
                ]
            }
        })
    """)

    violations = results["violations"]

    for violation in violations:
        print(violation["id"], violation["impact"])

        for node in violation["nodes"]:
            print("target:", node["target"])
            print("html:", node["html"])
            print("Reason:", node["failureSummary"])

    incomplete = results["incomplete"]

    print("Incomplete checks:", len(incomplete))

    for item in incomplete:
        print(item["id"], item["impact"])
        print("Description:", item["description"])

        for node in item["nodes"]:
            print("target:", node["target"])
            print("html:", node["html"])

    assert len(violations) == 0, (
        f"Detected {len(violations)} accessibility violations"
    )


def test_mobile_menu_accessibility(accessibility_page):
    accessibility_page.set_viewport_size({
        "width": 390,
        "height": 844
    })

    accessibility_page.goto("http://localhost:8000/index.html")

    accessibility_page.locator(".menu-toggle").click()

    audit_accessibility(accessibility_page)


@pytest.mark.parametrize("card_index", [0, 1, 2, 3, 4, 5])
def test_flipped_card_accessibility(accessibility_page, card_index):
    accessibility_page.goto(
        "http://localhost:8000/capabilities.html"
    )

    card = accessibility_page.locator(
        ".capability-card"
    ).nth(card_index)

    card.locator(".card-flip").click()
    card.locator(".card-back").wait_for(state="visible")

    audit_accessibility(accessibility_page)

def test_technical_skills_accessibility(accessibility_page):
    accessibility_page.goto(
        "http://localhost:8000/capabilities.html"
    )

    accessibility_page.locator(
        "#technical-skills summary"
    ).click()

    audit_accessibility(accessibility_page)

def test_gallery_accessibility(accessibility_page):
    accessibility_page.goto("http://localhost:8000/work.html")

    accessibility_page.locator(
        ".story-gallery summary"
    ).click()

    audit_accessibility(accessibility_page)

def test_newsletter_accessibility(accessibility_page):
    accessibility_page.goto(
        "http://localhost:8000/writing.html"
    )

    load_more = accessibility_page.locator("#load-more-editions")

    while load_more.is_visible():
        load_more.click()

    audit_accessibility(accessibility_page)


@pytest.mark.parametrize("width, height", [
    (1280, 720),
    (390, 844)
])
def test_selected_work_expanded_accessibility(
    accessibility_page, width, height
):
    accessibility_page.set_viewport_size({
        "width": width,
        "height": height
    })

    response = accessibility_page.goto(
        "http://localhost:8000/work.html"
    )

    assert response.status == 200

    sections = accessibility_page.locator("details")

    assert sections.count() == 5

    # Expand all narratives and the screenshot gallery
    for section in sections.all():
        if not section.evaluate("element => element.open"):
            section.locator("summary").click()

    # Verify all sections are expanded
    for section in sections.all():
        assert section.evaluate("element => element.open")

    audit_accessibility(accessibility_page)


@pytest.mark.parametrize("key", ["Enter", "Space"])
def test_career_highlights_keyboard_accessibility(
    accessibility_page, key
):
    accessibility_page.goto(
        "http://localhost:8000/work.html"
    )

    narratives = accessibility_page.locator(
        ".career-highlight .story-details"
    )

    assert narratives.count() == 4

    for narrative in narratives.all():
        summary = narrative.locator("summary")

        # Verify initial collapsed state
        assert not narrative.evaluate("element => element.open")

        # Move keyboard focus to the summary
        summary.focus()

        assert summary.evaluate(
            "element => document.activeElement === element"
        )

        # Expand using the keyboard
        summary.press(key)

        assert narrative.evaluate("element => element.open")

        # Verify focus is retained
        assert summary.evaluate(
            "element => document.activeElement === element"
        )

        # Collapse using the keyboard
        summary.press(key)

        assert not narrative.evaluate("element => element.open")
